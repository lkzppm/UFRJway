> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §6.5 · decided 2026-12-02; replaces the nightly match of spec 08 §4

### 6.5 Match on publish and automatic requests

When a ride appears, it is matched once against the active saved routes (§6.4). Routes with `notify` get a push; routes with `auto_request` get a seat request made on the passenger's behalf. Two-sided consent stays: the driver accepts or declines every request, automatic or not.

**When matching runs.**
- `rides.matched_at timestamptz` (null = not matched yet).
- `match_ride(p_ride_id uuid) → integer` (internal, security definer): matches one ride, writes `route_matches`, queues pushes, creates automatic requests, sets `matched_at`, returns how many routes it acted on. It does nothing (and leaves `matched_at` null) during quiet hours, `app_config.quiet_hours` (`{"from": "22:00", "to": "07:00"}`, Rio time), or when the ride is not `open` or departs in less than 30 minutes (then it sets `matched_at` and stops).
- `publish_ride` calls it for the new ride; `publish_template` matches each ride its first `instantiate_templates(id)` run created and then sends one `route_match` push per route for all of them (the internal pair `private.match_ride_core(ride)` + `private.flush_route_pushes()`, which `match_ride` and `match_pending_rides` also use). `instantiate_templates()` (the 03:00 cron) does not call it. A matcher error never blocks publishing: it is logged as a warning, the ride keeps `matched_at = null` and `match_pending_rides` retries it.
- Rides that existed when the migration shipped (`20261202000002`) were marked matched, so the first run does not announce old rides.
- `match_pending_rides() → integer` (cron `ufrjway_match_pending_rides`, every 15 minutes): runs `match_ride` for every `open` ride with `matched_at is null` and `depart_at > now() + 30 min`. This catches template instances and rides published at night. In one run it sends at most one `route_match` push per route (a count when several rides fit).

**Fit: `route_fits_ride(route standing_requests, ride rides) → boolean`** (internal, stable). All must hold:
1. Same `direction`.
2. The ride's hub is on the same campus as the route's hub (the exact hub is not required; it adds 2 to the score in `my_route_matches`).
3. The ride's local weekday (America/Sao_Paulo) is in `route.weekdays` and its local time is within `[time_from, time_to]`.
4. Other end: when the route has no `bairro_id`, same `zone_id`. Otherwise the ride's bairro is the route's or adjacent to it (`bairro_adjacency`), or the ride has no bairro and the same zone. In both cases a ride whose `meeting_point` is within 4 km of the route's pin also fits (spec 08 §3, §4).
5. `ride.women_only` requires the passenger's gender `woman`; `route.women_only_pref` requires `ride.women_only` or a driver whose gender is `woman`.
6. Not the passenger's own ride; no block either way.
7. Ride `open` with `seats_left > 0`.
8. The driver's account is active: not banned, suspended or deleted (2026-12-06, QA A5; `search_rides` applies the same rule).

**Notify** (`notify = true`, route active): one `route_matches` row per (route, ride), the primary key making it idempotent. A push `route_match` is queued unless one of these holds: the same template already produced a `route_match` push for this route in the last 14 days (a weekly ride is announced once, not every week); the user already got `route_push_daily_max` (3) `route_match` pushes that local day; the route got an automatic request for this ride (then the push is `route_auto_requested` only).

**Automatic request** (`auto_request = true`, route active). Created by `match_ride` only when every one of these holds, checked in this order:
1. The passenger is onboarded, not suspended, not banned, not deleted (the checks of `require_active_caller`, made for the route owner).
2. `route_fits_ride` and the ride departs at least `LATE_CANCEL_HOURS` (2 h) after now, so there is time to see the request and cancel it free.
3. `max_contribution` is null or `ride.contribution_due ≤ max_contribution` (decided 2026-12-06, QA C2 follow-up; before, `contribution_set`). `contribution_due` is what every card shows when the matcher runs (05 §3.0). It is not computed with one more passenger: that would ask for seats on rides whose card shows more than the ceiling, against the form's promise ("Não pedimos vaga em carona com contribuição maior"). On acceptance the passenger owes that value or less; if another passenger leaves later it can rise again, never above `contribution_set`, as for a manual request.
4. The passenger has no `ride_requests` row on this ride, in any status (a declined or cancelled request is never re-issued by the robot).
5. The passenger has no `pending`, `accepted` or `waitlisted` request on another ride with the same direction departing the same local date. This also gives at most one automatic request per route per day.
6. Fewer than `seats_left` pending automatic requests already exist on this ride (accepted ones already took their seat). When more routes qualify, the oldest routes (`created_at`) go first; the others fall back to the notify rule.

The request is inserted as `request_seat` would (status `pending`, `message` null) with `auto = true` and `standing_request_id = route.id`, renews the route's `expires_at`, queues `route_auto_requested` to the passenger and the usual `request_seat` push to the driver with `data.auto = true`. Automatic requests never join a waiting list (a full ride fails rule 7); a pending automatic request moves to the waiting list like any other when the ride fills (§6.6).

**Cancelling and the reliability counters.**
- Cancelling any request that is `pending` or `waitlisted` never counts, automatic or not (as today for `pending`).
- An automatic request that the driver accepted can be cancelled without counting as a late cancellation within `auto_request_grace_min` (30) minutes after `decided_at`, even inside the 2-hour window. After that the normal rules apply (late cancel under 2 h, falta, T−60 confirmation).
- Every cancellation of an automatic request (pending, waitlisted or within the grace) adds 1 to the route's `auto_cancel_count`. At `auto_request_cancel_limit` (3) the route's `auto_request` is switched off and the passenger gets `route_auto_paused`. `finalize_ride` resets the count to 0 when an automatic request of the route ends the ride `accepted`.
- Faltas (`no_show`) and accepted late cancellations after the grace count exactly as for manual requests.

**`request_seat` changed.** `(p_ride_id uuid, p_message text default null, p_join_waitlist boolean default false, p_route_id uuid default null) → uuid`. Drop the two-argument version so two-argument calls stay unambiguous. `p_route_id`: a route of the caller (`not_member` otherwise); stored in `standing_request_id` with `auto = false`; renews the route. `p_join_waitlist`: §6.6. `p_message`: `assert_no_contact` (§6.3).

**`cancel_request` changed.** Accepts `pending`, `accepted` and `waitlisted`; applies the grace above; increments `auto_cancel_count`; calls `promote_waitlist` (§6.6) after releasing a seat or an offered request.

**`route_matches`** (new table, spec 07 §2): `standing_request_id uuid → standing_requests on delete cascade`, `ride_id uuid → rides on delete cascade`, `notified_at timestamptz` (when a `route_match` push for this ride was queued; null when none was sent, including when an automatic request was made instead), `request_id uuid → ride_requests on delete set null` (the automatic request, when one was made), `created_at`, `updated_at`, primary key `(standing_request_id, ride_id)`. RLS on, no client policy. The daily maximum counts one push per (route, `notified_at`) pair. Rows are deleted 30 days after the ride's `depart_at` by `expire_standing_requests()`.
