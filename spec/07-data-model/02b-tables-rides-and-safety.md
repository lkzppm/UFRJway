> Spec › [07 — Data Model](../07-data-model.md) › §2 Tables, part 2 of 3

### rides
| column | type | notes |
|---|---|---|
| id | uuid | |
| driver_id, vehicle_id | uuid | |
| direction | direction | |
| hub_id | uuid | campus end |
| zone_id, bairro_id | uuid | other end |
| meeting_point_text | text | optional |
| meeting_point | geography(Point) | optional pin |
| depart_at | timestamptz | instance time |
| window_min | int | default 15 |
| seats_total, seats_left | int | ≤4 |
| women_only | bool | only if driver gender = woman |
| contribution_suggested, contribution_cap, contribution_set | numeric(6,2) | see 05 §3; `contribution_cap` is the share with one passenger (05 §3.0) |
| contribution_due | numeric(6,2), generated | what each passenger owes now: `min(contribution_set, trip_cost / (1 + seats_total − seats_left))`, floored to the cent (05 §3.0, 2026-12-06) |
| cost_breakdown | jsonb | as written by `compute_cost_breakdown`: {distance_km, distance_source, distance_bound_km, consumption, fuel_price, tolls, toll_corridors, fuel_cost, trip_cost, occupants_at_publish (2), seats_total, contribution_cap, contribution_suggested, computed_at} (05 §3.1) |
| route | geography(LineString) | from routing call |
| route_len_m, route_dur_s | int | |
| notes | text | |
| status | ride_status | |
| template_id | uuid → ride_templates | null for one-off |
| completed_at, cancelled_at, cancel_reason | | |
| matched_at | timestamptz | when the ride was matched against saved routes; null = not yet (13 §6.5, 2026-12-02) |
| presence_asked_at | timestamptz | the driver's T−60 reminder was queued (13 §6 `ride_day_presence`, 2026-12-06) |
| meeting_point_lat, meeting_point_lng | double precision | stored, generated from `meeting_point` ("Publicar de novo", 2026-12-02) |

Indexes: `(direction, depart_at)`, `(zone_id, direction, depart_at)`, GIST on `route`, GIST on `meeting_point`.

### ride_templates (recurring)
id, driver_id, vehicle_id, direction, hub_id, zone_id, bairro_id, meeting_point_text/point, weekdays int[] (1=Mon), depart_time time, window_min, seats_total, women_only, contribution_set, notes, valid_from, valid_until (default semester end), active. Cron instantiates rides 7 days ahead, skipping `academic_calendar` holidays/breaks. `cost_breakdown` keeps the template's `distance_km` and `toll_corridors`, reused for every generated ride (05 §3.1). `active = false` once ended by the driver (`end_template`, 13 §6, 2026-12-06).

### ride_requests
id, ride_id, passenger_id, status, message, requested_at, decided_at, confirmed_at (T−60 ping), released_at, paid_marked_at, received_marked_at, unique(ride_id, passenger_id). Added 2026-12-02: `waitlisted_at` (place in the waiting list), `offered_at` (left the list for a released seat), `standing_request_id` → standing_requests on delete set null (the saved route it came from), `auto` bool (made by the matcher, 13 §6.5). `message` must not carry a contact (13 §6.3). A seat is *confirmed* when `seat_confirmed(id)` is true (13 §6.3): accepted, and the platform fee paid or not due. Added 2026-12-03: `driver_no_show_at` (the passenger reported that the driver did not show up) and `driver_no_show_contested_at` (the driver contested it; the text of the contest is in `reports`), both kept as long as the request (13 §6). Added 2026-12-06: `presence_asked_at` (the T−60 "Confirma que você vai?" push was queued; a passenger asked at least 30 min before departure who does not confirm is `released` at T−15 by `ride_day_presence`, 13 §6).

### standing_requests (saved routes and demand)
id, passenger_id, direction, hub_id, zone_id, bairro_id, weekdays int[], time_from, time_to, women_only_pref, active, expires_at. Since 2026-12-02 each row is a **saved route** (13 §6.4, 04 §4.8):

| column | type | notes |
|---|---|---|
| label | text ≤ 40 | the passenger's name for it ("Casa → Fundão"); owner only |
| icon | text, null | key of the icon the passenger picked for the route (13 §6.4, 2026-12-03); null = by direction; owner only; kept and deleted with the row |
| place_label, place_point | text ≤ 120, geography(Point) | the address picked in the search; the pin is stored rounded to 3 decimals (about 110 m); owner only. `place_lat`, `place_lng` are stored generated columns |
| notify | bool, default true | push when a ride that fits is published |
| auto_request | bool, default false | the matcher asks for the seat; the driver still decides |
| max_contribution | numeric(6,2) | ceiling for automatic requests; null = the legal cap only |
| paused | bool, default false | stops pushes, automatic requests and the demand count |
| auto_cancel_count | int, default 0 | cancelled automatic requests; at the limit `auto_request` turns off |
| expiry_warned_at | timestamptz | the `route_expiring` push was sent |

`active = false` means expired; `expires_at` = 60 days after the last save, renewal or request made from the route. Only the owner reads the rows; drivers see counts (`demand_board`).

### route_matches (matcher log, 13 §6.5)
standing_request_id → standing_requests (cascade), ride_id → rides (cascade), notified_at (a `route_match` push was queued), request_id → ride_requests (set null; the automatic request), pk(standing_request_id, ride_id). Makes matching idempotent and limits pushes. No client access; deleted 30 days after the ride.

### conversations / messages
`conversations(id, ride_id unique, closed_at)`; `messages(id, conversation_id, sender_id, body text, created_at, flagged bool)`. Membership = driver + passengers whose seat is confirmed (`seat_confirmed`, 13 §6.3; with the fee off, the accepted passengers), checked in RLS. Retention 90 days after ride.

### ratings
id, ride_id, rater_id, ratee_id, score 1–5, text, created_at, unique(ride_id, rater_id, ratee_id). Visible aggregate only after ≥3. A rating counts for the role the ratee had on that ride (driver when `ratee_id = rides.driver_id`, passenger otherwise); the role is derived, not stored, and `refresh_rating_aggregates(user_id)` recomputes the three aggregates on `profiles` (2026-12-03).

### reports
id, reporter_id, reported_id, ride_id, message_id, category, description, status, handler_id, resolution, created_at, resolved_at.

### blocks
blocker_id, blocked_id, created_at, pk(blocker_id, blocked_id). Search RPCs exclude both directions.

### trusted_contacts
id, user_id, name, phone_e164, auto_share_after_20h bool.

### trip_shares
id, ride_id, user_id, token (public), expires_at (ride end + 6 h).

### ride_locations (live tracking, 2026-12-06)
ride_id (pk → rides, cascade), driver_id (→ profiles, cascade), lat, lng (double precision), heading, speed_mps, accuracy_m (real, null when the device does not report them), recorded_at. **One row per ride: the driver's latest point, overwritten**; no trail. Written only by `share_ride_location` (driver, inside the window: 30 min before `depart_at` while open/full, or in_progress; 4 s throttle); deleted by `stop_ride_location`, by a trigger when the ride becomes completed or cancelled, and by the 15-minute `purge_ride_locations` job after 2 h. In the `supabase_realtime` publication, replica identity full (13 §6.2).
