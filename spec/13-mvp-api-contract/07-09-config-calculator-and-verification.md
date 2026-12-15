> Spec › [13 — MVP API contract (database ⇄ mobile)](../13-mvp-api-contract.md) › §7–9

## 7. `app_config` keys read by the app

`fuel_price_brl_per_l` (number), `consumption_km_per_l` (number), `tolls` (`{ "ponte_rio_niteroi": 6.60, "linha_amarela": 4.00, "verified": true }` — category-1 values from official, dated sources (spec 09; shipped by migration `20261113200001`, not by `seed.sql`); a table flagged `verified:false` makes the app offer no toll at all and read the table as empty, and the flag itself is never a toll — decided 2026-11-12), with `fuel_price_brl_per_l` likewise shipped by that migration from the ANP weekly survey (refresh procedure in 09 §5.2), `semester_id` (text; the admin switches it when a semester starts, which restarts the reliability counters: the daily `reset_semester_counters` job zeroes them when `semester_id` differs from the private key `counters_semester_id`, then records it; 2026-12-06, QA audit M15), `semester_ends_on` (date), `fee_enabled` (false), `fee_per_seat_brl`, `fee_waive_free_rides`, `emergency_directory` (array of `{id, label, phone, dial, kind, whatsapp?}`, the shape of `EmergencyContactSchema` in `packages/shared/src/models.ts`, `kind` one of `police, health, fire, women, rights, campus, tipline, station`; source 05 §5; `whatsapp: true` only where a cited source lists the number as WhatsApp, today the CCO line. The seed's earlier `{key, name, number}` shape never passed the app's schema, so the app always showed its bundled copy; migration `20261206500004` and `seed.sql` ship the app's shape and a vitest keeps them equal to the bundled list, QA M10, 2026-12-06), `support_pix_key` (string, empty until the CNPJ exists).

SQL reads these keys through `config_json` / `config_numeric`, which since 2026-12-06 only the security-definer RPCs and the service role can call (QA L6: called directly they ignored `is_public`); the app reads `app_config` through its RLS policy (public keys, or every key for admins).

Added 2026-12-02 (§6.3–6.7), all public, read by SQL and shown by the app as limits:

| Key | Default | Used by |
|---|---|---|
| `routes_max_per_user` | 10 | `save_route`, `renew_route`, `post_standing_request` (`route_limit`) |
| `routes_auto_max_per_user` | 3 | same (`auto_route_limit`) |
| `route_ttl_days` | 60 | route expiry and renewal |
| `route_expiry_warning_days` | 7 | `route_expiring` push |
| `route_push_daily_max` | 3 | `route_match` pushes per user per local day |
| `auto_request_grace_min` | 30 | free cancel of an accepted automatic request |
| `auto_request_cancel_limit` | 3 | cancelled automatic requests before `auto_request` is switched off |
| `quiet_hours` | `{"from": "22:00", "to": "07:00"}` | no matching, no route pushes (Rio time) |
| `waitlist_max_per_ride` | 4 | `waitlist_full` |
| `waitlist_max_per_user` | 3 | `waitlist_limit` |
| `demand_min_count` | 1 | privacy floor of `demand_count` and `demand_board` (1 in the beta, review in spec 11 Q23) |

Added 2026-12-06 (QA audit A7, C4, A9; first guesses like Q23, review with beta data), all public:

| Key | Default | Used by |
|---|---|---|
| `rides_max_per_driver_per_day` | 4 | `publish_ride` (`daily_limit`), counted per Rio-local day over the driver's rides that are not cancelled; `instantiate_templates` skips a day at the limit |
| `templates_max_per_driver` | 6 | `publish_template` (`template_limit`), active templates with dates ahead |
| `distance_detour_factor` | 2.1 | `ride_distance_estimate` and `compute_cost_breakdown`: the pin bound of 05 §3.1 (source in `reference_data_sources`) |

`cap_rules` was removed on 2026-12-06: the stored cap is always the share with one passenger (05 §3.0).

The shared package mirrors these defaults in `ROUTE_LIMITS` and `WAITLIST_LIMITS` (`packages/shared/src/models.ts`) for form validation only; the database values win.

## 8. Contribution calculator (shared package ⇄ SQL)

`packages/shared/src/contribution.ts` and SQL `public.contribution_cap(distance_km, consumption, fuel_price, tolls, occupants)` / `public.contribution_due(set, trip_cost, accepted)` implement the same formula (05 §3, §3.0: multiply before dividing, floor to the cent) and share the same unit-test vectors (`packages/shared/test/contribution.test.ts`, `supabase/tests/contribution.sql`, `supabase/tests/qa_cost_cap.sql`). `publish_ride` / `publish_template` read only `cost_breakdown.distance_km` and `cost_breakdown.toll_corridors`; the server computes the rest (05 §3.1). Distance: the app prefills it from `ride_distance_estimate(p_hub_id, p_bairro_id, p_lat, p_lng) → (km, source)` (`table` = `bairros.approx_km_to_fundao`, Fundão only; `pin` = straight line × `distance_detour_factor`; no row values = unknown, the driver types it) and never sends more than that bound, which the server applies anyway; until routing (06) is wired. `rides.contribution_due` is what each passenger owes now; the app shows and encodes it (Pix) through `amountDue(row)`.

## 9. Verification

`supabase test db` runs the pgTAP suite in `supabase/tests/` (auth gate, calculator vectors, RLS on rides/requests/messages, the landing opinion RPC; since 2026-12-02 also the contact filter vectors, `seat_confirmed` with the fee off and on, chat and contacts closed to an accepted but unconfirmed passenger, `standing_requests` closed to other users, the waiting list order and promotion, the automatic request rules of §6.5 and the demand floor). `pnpm db:smoke` runs `supabase/smoke/local-flow.mjs` against the local stack: it mints JWTs with the local secret and walks sign-up gate → onboarding → vehicle/documents → publish (cap enforced) → search → request → accept → contacts/chat → share link (anon) → lifecycle → rating → report/block → account deletion. Both must pass before a migration is merged.
