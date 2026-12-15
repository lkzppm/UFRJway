> Spec › [07 — Data Model](../07-data-model.md) › §3

## 3. RLS sketch

- `profiles`: select own full row; select public view (`profiles_public`: id, first_name, initial, photo, role, unit, verification, driver_status, rating, badges, counters) for any authenticated user; update own; admin all.
- `rides`: select where `status in ('open','full')` and not blocked either way and (`women_only = false` or requester gender = woman); driver full access to own; admin all. A requester reads the ride too, except an open or full one across a block; past rides stay in the requester's history (2026-12-06, QA A4).
- `ride_requests`: passenger sees own; driver sees requests on own rides; inserts via RPC `request_seat(ride_id, message)` which checks seats, blocks, women_only, self-request, suspension.
- `messages`: members of the ride's conversation only (driver and seat-confirmed passengers, 13 §6.3); insert only while conversation open and only by an active account; clients read every column but `flagged` and `updated_at`, and write only `conversation_id`, `sender_id`, `body` (2026-12-06, QA A5, M7, L8).
- `ride_locations` (2026-12-06): select for the driver of the ride and passengers whose seat is confirmed (`is_ride_member`, 13 §6.3); no client insert/update/delete (writes through `share_ride_location` / `stop_ride_location`). The share-trip link reads it through `get_trip_share_location(token)` (security definer, anon).
- `standing_requests`: owner only (saved routes hold an address pin and a label). Drivers read aggregated counts through `demand_board` / `demand_count` (security definer, privacy floor `demand_min_count`, 1 in the beta; 13 §6.7). Changed 2026-12-02; before, drivers read every active row.
- `route_matches`: RLS on, no policy; written by the matcher only.
- `driver_documents`: owner insert/select metadata; admin all; images via signed URLs to admins only.
- `reports`: reporter insert/select own; admin all.
- `landing_opinions`: RLS on and no policy; no API role can read or write it. Inserts only through `submit_landing_opinion` (security definer, callable by `anon`). Read in Studio, with the service role, or through `admin_landing_opinions(token)`: the internal admin site's read path (10 §8, `docs/admin-site.md`), which answers only to the token stored in Vault (`admin_site_token`). Since 2026-11-25 it returns the contact columns too (not `contact_consent_at`, not `id`): the page lists who asked to be told about the beta, for the people who send that notice.
- Everything else: owner-only or admin.
