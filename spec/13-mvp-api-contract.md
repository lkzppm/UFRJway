# 13 — MVP API contract (database ⇄ mobile)

Implementation-level contract for the first code MVP. It narrows `07-data-model.md` to what the first build ships and fixes the names the mobile app calls. `07` remains the reference for columns not listed here; when they disagree, this file wins for the MVP and `07` must be updated.

Rules that cannot be waived: `CLAUDE.md` "Non-negotiable product rules". Every table has RLS; every mutation that touches seats, status, counters or notifications is a `security definer` RPC that re-checks ownership; the client never writes those tables directly.

## Sections

| § | Contents | File |
|---|---|---|
| 1–3 | 1. Auth and the institutional gate / 2. Storage buckets / 3. Enums | [01-03-auth-storage-and-enums.md](13-mvp-api-contract/01-03-auth-storage-and-enums.md) |
| 4–5 | 4. Tables in the MVP build / 5. Public read view | [04-05-tables-and-public-view.md](13-mvp-api-contract/04-05-tables-and-public-view.md) |
| 6, RPC table part 1 of 3 | RPC contract: conventions (prefix, errors); `complete_onboarding`, `register_vehicle`, `submit_driver_documents`, `review_driver`, `set_pix_key`, `search_rides`, `publish_ride`, `publish_template`, `instantiate_templates`, `end_template`, `ride_distance_estimate` | [06a-rpcs-onboarding-and-publishing.md](13-mvp-api-contract/06a-rpcs-onboarding-and-publishing.md) |
| 6, RPC table part 2 of 3 | RPC contract (continued): `request_seat`, `decide_request`, `cancel_request`, `confirm_presence`, `driver_cancel_ride`, `start_ride` / `complete_ride`, `mark_no_show`, `report_driver_no_show`, `contest_driver_no_show`, `mark_paid` / `mark_received`, `rate_user`, `get_ride_contacts`, `create_trip_share`, `get_trip_share`, `share_ride_location`, `stop_ride_location`, `get_trip_share_location`, `live_route_target` and the `live_route` Edge Function, `ride_companions`, `sos`, `resolve_place`, `post_standing_request`, `file_report`, `block_user` / `unblock_user`, `upsert_trusted_contact`, `register_push_token`, `record_support_tip`, `delete_my_account` | [06b-rpcs-requests-ride-day-safety-and-account.md](13-mvp-api-contract/06b-rpcs-requests-ride-day-safety-and-account.md) |
| 6, RPC table part 3 of 3 | RPC contract (continued): `submit_landing_opinion`, `admin_landing_opinions`, `purge_landing_opinions` | [06c-rpcs-landing-opinions.md](13-mvp-api-contract/06c-rpcs-landing-opinions.md) |
| 6.1–6.2 | 6. RPC contract (continued): 6.1 `search_ride_row`; 6.2 Direct table access allowed to the client (RLS-guarded) | [06d-search-ride-row-and-direct-table-access.md](13-mvp-api-contract/06d-search-ride-row-and-direct-table-access.md) |
| 6.3 | 6.3 Seat confirmation and the contact gate: `seat_confirmed`, what it gates, the contact filter on pre-confirmation text (2026-12-02) | [06e-seat-confirmation-and-contact-gate.md](13-mvp-api-contract/06e-seat-confirmation-and-contact-gate.md) |
| 6.4 | 6.4 Saved routes (`standing_requests`): states, expiry, limits, `save_route`, `set_route_paused`, `renew_route`, `delete_route`, `my_route_matches` (2026-12-02) | [06f-saved-routes.md](13-mvp-api-contract/06f-saved-routes.md) |
| 6.5 | 6.5 Match on publish and automatic requests: `match_ride`, `match_pending_rides`, `route_fits_ride`, the automatic request rules, `route_matches`, changes to `request_seat` and `cancel_request` (2026-12-02) | [06g-match-on-publish-and-automatic-requests.md](13-mvp-api-contract/06g-match-on-publish-and-automatic-requests.md) |
| 6.6–6.7 | 6.6 Waiting list on a full ride (`waitlisted`, `promote_waitlist`, `get_waitlist_position`, `search_rides(p_include_full)`); 6.7 Demand by corridor (`demand_count`, `demand_board`) (2026-12-02) | [06h-waiting-list-and-demand.md](13-mvp-api-contract/06h-waiting-list-and-demand.md) |
| 6.8 | 6.8 Push notifications queued by the database: every `data.type`, the new texts | [06i-push-notifications.md](13-mvp-api-contract/06i-push-notifications.md) |
| 7–9 | 7. `app_config` keys read by the app / 8. Contribution calculator (shared package ⇄ SQL) / 9. Verification | [07-09-config-calculator-and-verification.md](13-mvp-api-contract/07-09-config-calculator-and-verification.md) |

Each row is one file in [`13-mvp-api-contract/`](13-mvp-api-contract/). Section numbers never change, so a citation such as "spec 13 §N" resolves through this table (subsections such as §N.M are in their section's file). How spec files are split: [README.md](README.md#how-the-files-are-organised).
