> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §6.1–6.2

### 6.1 `search_ride_row`

```
ride_id uuid, direction direction, depart_at timestamptz, window_min int, seats_left int, seats_total int,
women_only bool, contribution_set numeric, contribution_cap numeric, meeting_point_text text,
hub_id uuid, hub_name text, campus_slug text, zone_id uuid, zone_name text, bairro_id uuid, bairro_name text,
template_id uuid, driver_id uuid, driver_first_name text, driver_initial text, driver_photo_path text,
driver_unit text, driver_role user_role, driver_status driver_status, driver_rating_avg numeric,
driver_rating_count int, driver_rides_completed int, vehicle_model text, vehicle_color text,
my_request_status request_status, score numeric, distance_m int, contribution_due numeric
```

`distance_m` (2026-09-06) is the meeting point's distance to the searched pin. `contribution_due` (2026-12-06, QA C2 follow-up) is `rides.contribution_due`, what each passenger owes now (05 §3.0); cards show it, `contribution_set` stays for the driver's value. Both are appended attributes: PostgREST answers by name.

Since 2026-12-03 `driver_rating_avg` / `driver_rating_count` are the driver's rating **as a driver** (`profiles_public.driver_rating_avg`, null under 3 such ratings), in `search_rides` and in `my_route_matches`; the score's rating term uses the same value. Before, they carried the combined rating.

### 6.2 Direct table access allowed to the client (RLS-guarded)

- `select` on `campuses, hubs, zones, bairros, app_config (public keys only), academic_calendar, profiles_public, vehicles_public` (`vehicles_public`: model, colour, seats, never the plate; the ride detail reads it for the "Carro" row, because `rides → vehicles` embeds only for the owner).
- `select` own row on `profiles`; `update` own non-protected columns (`photo_path, share_whatsapp, whatsapp_e164, expo_push_enabled, unit, role`). `gender` left this list on 2026-12-06 (QA audit A1, Q29): it changes only through `set_gender` (§6).
- `select` on `rides` where `status in ('open','full')` and visible per §6 `search_rides` rules, or `driver_id = auth.uid()`, or the caller has a `ride_requests` row on it. Since 2026-12-06 (QA A4) a request does not open an `open` or `full` ride across a block either way; a past ride (`in_progress`, `completed`, `cancelled`) stays readable by whoever requested it, for the history. The open rides of a banned or suspended driver stay readable by id; `search_rides` and `my_route_matches` leave them out (QA A5), `request_seat` refuses them and the matcher skips them (2026-12-06).
- `select` on `ride_requests` where passenger or driver of the ride (since 2026-12-02 with `waitlisted_at`, `offered_at`, `standing_request_id`, `auto`; a passenger's waiting-list position comes from `get_waitlist_position`, §6.6).
- `select` on `vehicles` own; `select` on `driver_documents` own (metadata).
- `select/insert` on `messages` for conversation members (driver and seat-confirmed passengers, §6.3) while `closed_at is null`; a message whose sender is blocked either way by the caller is not returned (restrictive policy, 2026-12-06, QA audit A4; Realtime applies it too); body ≤ 1000 chars; Realtime `postgres_changes` on `messages` filtered by `conversation_id`. Since 2026-12-06 (QA A5, M7, L8): only an active account posts (onboarded, not banned, suspended or deleted; reading stays open to members); clients may select only `id, conversation_id, sender_id, body, is_system, created_at` (never `flagged`, so a reported user cannot tell; `select *` fails, so name the columns) and insert only `conversation_id, sender_id, body` (`created_at`, `flagged`, `id` are set by the server). The app sends with `insert … select(columns)` and shows the row it gets back, without waiting for the Realtime echo, and loads the newest 500 messages.
- `select` on `ride_locations` (2026-12-06) for the driver of the ride and passengers whose seat is confirmed (`is_ride_member`, §6.3); no insert/update/delete (writes through `share_ride_location` / `stop_ride_location`). Realtime `postgres_changes` on `ride_locations` filtered by `ride_id=eq.<id>` (event `*`), as for `messages`; RLS applies. The table has replica identity `full` so that Realtime applies the `ride_id` filter to `DELETE` events too; with RLS on, a `DELETE` (stop, end of the ride, purge) still carries only the primary key in `old`, so the app treats a `DELETE` on its subscription as "no point".
- `select` own `ratings` given (since 2026-12-06 only the rows the caller gave, QA audit L9: a rated person reads the aggregates in `profiles` / `profiles_public`, never who gave which score or comment, spec 04 §5), `reports` filed, `blocks`, `trusted_contacts`, `trip_shares`, `standing_requests` (own rows only since 2026-12-02: drivers read the demand through `demand_board`, §6.7), `push_tokens`. Never `route_matches`.

RLS helper `blocked_between(a, b)` (callable by `authenticated` because policies use it) answers only when the caller is one of the two, an admin, or there is no JWT (cron, service role); any other caller gets `null`, which a `not blocked_between(...)` filter treats as excluded (2026-12-06, QA audit L5: it was an oracle of who blocked whom).
