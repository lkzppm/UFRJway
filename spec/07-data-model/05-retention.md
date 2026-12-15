> Spec › [07 — Data Model](../07-data-model.md) › §5

## 5. Retention summary

| Data | Retention |
|---|---|
| Driver document images | until review decision, max 30 days. A re-submission queues the superseded images at once; `purge_driver_documents` (daily) closes submissions still pending after 30 days (driver asked to send again) and queues uploads no document row points to after 1 day; `purge_storage` deletes the queue hourly (decided 2026-12-06, QA C1/M14). |
| Location points (meeting pins, SOS) | 30 days (SOS event kept in audit without coordinates after 30 days). Meeting pins: `purge_meeting_pins` (daily) nulls `rides.meeting_point` 30 days after the ride was completed or cancelled, and `ride_templates.meeting_point` 30 days after the recurring ride ended or was stopped (2026-12-06, QA M14). |
| Trusted contact (name, phone, auto-share flag) | Until the user changes or deletes it, or deletes the account. Read only by the owner's app, which opens the WhatsApp/SMS message on the owner's phone (spec 05 §5); never sent to a provider. |
| Push tokens (`push_tokens`) | Until sign-out, the notifications switch is turned off, another account registers the same device, Expo reports the device as not registered, or the account is deleted (2026-12-06, QA A3). |
| Push notifications (`notifications_outbox`: title, body with up to 120 characters of a chat message, data) | 7 days after sending; a row never sent, 2 days after it was queued. Expo ticket ids (`push_receipts`), until the receipt is read, at most 2 days (2026-12-06, QA M14/L14). |
| Driver's live position during a carona (`ride_locations`, 2026-12-06) | Latest point only, overwritten on each update, no history. Deleted when the carona is completed or cancelled, when the driver stops sharing, and after 2 h at most (purge every 15 min). |
| Live-map routing throttle (`private.live_route_requests`: user, ride, time of the last request; 2026-12-06) | 1 day (`purge_live_route_requests`, hourly); also deleted with the ride or the account. Not readable by any client role. |
| Car position and heading sent to the routing provider by `live_route` (live map) | Not stored by us. Sent to Google Routes or, in dev/staging, the FOSSGIS Valhalla demo, as two coordinates and a heading with a generic User-Agent: no ride id, no user id (spec 06 §1 Routing). Only while the live map is open. |
| Address searches / device position used to pick a place | Not stored by us; the query text and bias coordinates go to the geocoding provider (Photon/komoot or Google, spec 06). Only the chosen place stays on the device (search prefs) or in the ride (`meeting_point`). |
| Saved routes (`standing_requests`: direction, campus, zone/bairro, days, times, label, icon, and the address label and pin rounded to about 110 m) | While the route exists. The owner deletes it at any time; an expired route is deleted 90 days after expiry; all of them with the account. |
| Matcher log (`route_matches`) | 30 days after the ride |
| Chat messages | 90 days after ride |
| Trip share links (`trip_shares`: token, ride, who shared) | Readable until `expires_at` (ride + duration + 6 h); the row stays with the ride. The web page that opens the link (`/viagem` on the landing site, 2026-12-06) reads the trip in the browser and stores nothing; the token sits in the URL fragment, which browsers never send to a server. |
| Rides, requests, ratings, cost breakdowns | 3 years, then anonymized |
| Reports | 5 years (incident register) |
| Reliability counters (`no_show_count`, `late_cancel_count`, `driver_cancel_count`, `driver_no_show_count`, `auto_release_count`) | Current semester: zeroed when `semester_id` changes (`reset_semester_counters`, 2026-12-06); the requests behind them follow the rides row above |
| Gender changes (`audit_log` action `gender_changed`: whether the person left the women-only option and how many rides and requests it closed, never the gender values; 2026-12-06, spec 13 §6 `set_gender`) | 5 years, with the incident register (abuse of the women-only option) |
| Platform fee charges (`fee_charges`: amount, txid, status, masked payer name) | 5 years (fiscal), then deleted |
| Access logs | 6 months |
| Landing opinion form (`landing_opinions`) | Multiple-choice answers (no name, IP or device id): kept as statistics while the project runs. The free-text comment and the optional contact (e-mail, WhatsApp, consent timestamp) are erased 12 months after the answer was sent (daily job), and the contact earlier when the person asks (`supabase/README.md`). Anti-flood (2026-12-06, QA M12): an HMAC of the sender's IP address with a secret key, never the address itself, kept 24 h in `private.landing_opinion_hits`. |
| Deleted accounts | anonymized at once (name, photo, unit, role, gender, contacts, verification dates; QA M14, 2026-12-06), within 30 days at most; legal-hold exceptions |
| E-mail of a deleted account that was banned or suspended (`blocked_email_hashes`: SHA-256 of the normalized address, reason, end) | Until the suspension ends; for a ban, 5 years after the deletion (the incident-register period). Deleted daily once ended (decided 2026-12-06, QA A5; legítimo interesse, 05 §4) |
| Google sign-in data kept by Supabase Auth (`auth.identities`: Google account id, e-mail, name, photo URL) | While the account exists; deleted with the `auth.users` row. Not copied to `profiles` (2026-12-06) |
