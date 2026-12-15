> Spec › [07 — Data Model](../07-data-model.md) › §4

## 4. Key RPCs (security invoker unless noted)

- `search_rides(direction, zone_id, bairro_id, date, time_from, time_to, women_only, verified_only, pickup geography?)` → scored list (08).
- `publish_ride(payload)` / `publish_template(payload)` → validates cap, calls Edge Function `route_ride` asynchronously.
- `request_seat(ride_id, message)`, `decide_request(request_id, accept bool)` (security definer: adjusts `seats_left`, opens conversation, notifies).
- `confirm_presence(request_id)`, `cancel_request(request_id)`, `driver_cancel_ride(ride_id, reason)`, `start_ride`, `complete_ride`.
- `mark_paid(request_id)`, `mark_received(request_id)`.
- `create_fee_charge(request_id)` (security definer, called by `decide_request` when `fee_enabled`), `fee_webhook(payload)` (Edge Function → sets status, confirms seat), `expire_fee_charges()` (cron → releases unpaid seats).
- `rate(ride_id, ratee_id, score, text)`.
- `seat_confirmed(request_id)` (security definer): accepted and (fee off, free ride, or fee paid/waived); every contact and chat reveal goes through it. `contact_in_text(text)` / `assert_no_contact(text)`: the filter on text shown before confirmation (13 §6.3).
- `save_route(payload)`, `set_route_paused`, `renew_route`, `delete_route`, `my_route_matches(per_route)` (13 §6.4); `match_ride(ride_id)` and the `match_pending_rides()` cron (13 §6.5); `promote_waitlist(ride_id)`, `get_waitlist_position(request_id)` (13 §6.6); `demand_count(...)`, `demand_board(...)` (13 §6.7). All security definer (`my_route_matches` too: the fit rule reads other people's gender and blocks; it reads only the caller's routes).
- `create_trip_share(ride_id)`, `sos(ride_id, location)`.
- `share_ride_location(ride_id, lat, lng, heading?, speed?, accuracy?)`, `stop_ride_location(ride_id)` (security definer, driver only), `get_trip_share_location(token)` (security definer, **anon-callable**), `purge_ride_locations()` (cron, every 15 min): live tracking, 13 §6 (2026-12-06). `live_route_target(ride_id)` (security definer, members only, 5 s throttle per user and ride in `private.live_route_requests`) feeds the `live_route` Edge Function; `purge_live_route_requests()` (cron, hourly) keeps those rows 1 day (13 §6.2). `ride_companions(ride_id)` (security definer, members only, 2026-12-08) lists the ids and roles of the other people on the carona for the live panel, minus blocked pairs; it stores nothing.
- `report(...)`, `block(user_id)`.
- `delete_my_account()` → soft delete + anonymization job.
- `submit_landing_opinion(payload)` (security definer, **anon-callable**: the landing page has no session) → validates and stores one answer (a contact only with `contact_consent: true`); global flood guard. `purge_landing_opinions()` (cron) → erases comments and contacts older than 12 months. `admin_landing_opinions(token)` (security definer, callable by `anon` but useless without the Vault token) → every answer for the admin site, with `has_contact` and, since 2026-11-25, `contact_email` and `contact_whatsapp`.
