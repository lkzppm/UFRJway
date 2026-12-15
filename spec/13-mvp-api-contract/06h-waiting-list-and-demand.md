> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §6.6–6.7 · decided 2026-12-02 (roadmap B4 and B6)

### 6.6 Waiting list on a full ride

A request on a full ride waits in order. When a seat is released, the first person in the list is offered it: their request goes to the driver, who still accepts or declines.

**States.** One enum value is added: `request_status` += `'waitlisted'` (in its own migration: a new enum value cannot be used in the transaction that adds it). No existing value changes meaning: `pending` is still "the driver can accept now". Columns added to `ride_requests`: `waitlisted_at timestamptz` (the place in the queue) and `offered_at timestamptz` (set when the request left the list for a released seat).

```
request_seat(…, p_join_waitlist => true) on a full ride ──► waitlisted
waitlisted ──(a seat is released, this one is first)──► pending (offered_at set) ──► accepted | declined
pending ──(the ride fills before the driver decides)──► waitlisted (keeps its place)
waitlisted ──► cancelled (passenger leaves the list, never counts) | declined (driver removes it, or the ride starts or completes) | cancelled (driver cancels the ride)
```

**Order.** `waitlisted_at` ascending, then `id`. A request moved back from `pending` gets `waitlisted_at = coalesce(waitlisted_at, requested_at)`, so whoever asked first stays ahead.

| Change | Behaviour |
|---|---|
| `request_seat` | Ride `full` (or `seats_left = 0`): with `p_join_waitlist = false` raises `ride_full` as today; with `true` inserts or re-issues the row as `waitlisted` with `waitlisted_at = now()`. Limits: `waitlist_max_per_ride` (4) waitlisted rows on the ride (`waitlist_full`) and `waitlist_max_per_user` (3) waitlisted rows of the caller on rides not yet departed (`waitlist_limit`). `duplicate_request` now also covers `waitlisted`. No push to the driver. On an `open` ride the flag is ignored and the request is `pending` as today. |
| `decide_request` | Accepts a `pending` or `waitlisted` request. Accepting needs `seats_left > 0` (`ride_full`). When an acceptance brings `seats_left` to 0, every other `pending` request of the ride becomes `waitlisted` (`offered_at = null`) and each passenger gets `waitlist_moved` with the position. Declining an offered request calls `promote_waitlist`. |
| `promote_waitlist(p_ride_id uuid) → integer` | Internal. If the ride is `open` and departs in the future, offers = `seats_left −` (pending requests with `offered_at` set); for that many requests from the head of the list: `status = 'pending'`, `offered_at = now()`, push `waitlist_offered` to the passenger and `request_seat` to the driver with `data.from_waitlist = true`. Returns how many were offered. |
| Trigger `rides_promote_waitlist` | `after update of seats_left on rides` when `new.seats_left > old.seats_left`: `perform promote_waitlist(new.id)`. Covers `cancel_request`, `block_user`, `delete_my_account` and the future fee expiry. |
| `cancel_request` | A `waitlisted` request becomes `cancelled` without any counter and without a push to the driver. Cancelling an offered `pending` request calls `promote_waitlist`. The system message "{nome} saiu da carona." is written only when the cancelled seat was confirmed (§6.3). |
| `decline_pending_requests` (start, completion) | Also closes `waitlisted` requests, with the same `request_declined` push and reason. |
| `driver_cancel_ride`, `block_user`, `delete_my_account` | Treat `waitlisted` like `pending`. `block_user` and `delete_my_account` also call `promote_waitlist` for the rides where they withdrew an offered request (the trigger only sees `seats_left`). |
| `get_waitlist_position(p_request_id uuid) → integer` | Passenger or driver of the request (`not_member` otherwise; needs a session, not an active account). 1-based position while `waitlisted`, null otherwise. Passengers cannot read the other rows, so this is how the app shows "Você é o 2º da lista". |
| `search_rides` | New last parameter `p_include_full boolean default false` (drop and recreate; regrant). With `true` the result also has `full` rides that have not departed (`seats_left = 0`), so the card can offer "Entrar na lista de espera". The row shape (§6.1) does not change. |

The driver sees the list through `ride_requests` (already readable to the driver), ordered by `waitlisted_at`, and can decline any entry. Index: `ride_requests (ride_id, waitlisted_at) where status = 'waitlisted'`.

### 6.7 Demand by corridor

Counts only, never identities. Both RPCs count distinct passengers with an **active** saved route (§6.4), excluding the caller, and return 0 (or omit the row) when a count is below `app_config.demand_min_count`. The floor is 1 in the beta (decided 2026-12-02 by the orchestrator): nearly every corridor has fewer than three people, a hidden board defeats its purpose, the counts carry no identity and zones are large. Raising it to 3 (with one or two people, a bairro and an hour could point to a person) is part of the review after the beta (spec 11 Q23); it is a config change, no code. Both are security definer, callable by any onboarded user (`require_active_caller`). An unknown `p_campus_slug` counts nobody.

| RPC | Signature | Behaviour |
|---|---|---|
| `demand_count` | `(p_direction direction, p_campus_slug text default null, p_hub_id uuid default null, p_zone_id uuid default null, p_bairro_id uuid default null, p_date date default null, p_time_from time default null, p_time_to time default null) → integer` | For the empty search: "{n} pessoas pediram este trajeto neste horário". Same direction; campus of `p_hub_id` or `p_campus_slug` (none = any campus); other end: `p_bairro_id` matches the route's bairro, an adjacent bairro, or a route with no bairro in the same zone; else `p_zone_id` matches the route's zone; the weekday of `p_date` is in the route's weekdays (when given); the route window overlaps `[p_time_from, p_time_to]` (when given). |
| `demand_board` | `(p_direction direction default null, p_campus_slug text default null) → table(direction direction, campus_slug text, campus_name text, zone_id uuid, zone_name text, hour_from integer, people integer)` | For the drivers' board: grouped by direction, campus, zone and one-hour band (`hour_from` 0–23; a route counts in every band its window overlaps). Rows under the floor are left out. Ordered by `people` desc, then `hour_from`. The app joins consecutive bands for display ("17h–19h"). |

The "unmatched searches logged as anonymous counters" of the old spec 08 §5 are not built: only saved routes count, so a number always means people who asked to be told.
