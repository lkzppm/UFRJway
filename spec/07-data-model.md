# 07 — Data Model

Postgres + PostGIS on Supabase. All tables have `created_at`, `updated_at`. RLS enabled on every table; access through RPCs where logic is non-trivial. Names in English; user-facing labels come from i18n.

## Sections

| § | Contents | File |
|---|---|---|
| 1 | 1. Enums | [01-enums.md](07-data-model/01-enums.md) |
| 2, part 1 of 3 | 2. Tables: profiles (1:1 with auth.users); vehicles; driver_documents; campuses; hubs (pickup points on/near campus); zones and bairros | [02a-tables-people-and-places.md](07-data-model/02a-tables-people-and-places.md) |
| 2, part 2 of 3 | 2. Tables (continued): rides; ride_templates (recurring); ride_requests; standing_requests (saved routes and demand); route_matches; conversations / messages; ratings; reports; blocks; trusted_contacts; trip_shares | [02b-tables-rides-and-safety.md](07-data-model/02b-tables-rides-and-safety.md) |
| 2, part 3 of 3 | 2. Tables (continued): fee_charges (platform fee per confirmed seat — feature-flagged, not in MVP; 05 §6.2); support_tips; push_tokens; academic_calendar; app_config; transit_* (from 09); audit_log; access_logs; landing_opinions (opinion form of the landing page — 10 §8, decided 2026-11-24) | [02c-tables-fees-system-and-landing.md](07-data-model/02c-tables-fees-system-and-landing.md) |
| 3 | 3. RLS sketch | [03-rls-sketch.md](07-data-model/03-rls-sketch.md) |
| 4 | 4. Key RPCs (security invoker unless noted) | [04-key-rpcs.md](07-data-model/04-key-rpcs.md) |
| 5 | 5. Retention summary | [05-retention.md](07-data-model/05-retention.md) |

Each row is one file in [`07-data-model/`](07-data-model/). Section numbers never change, so a citation such as "spec 07 §N" resolves through this table (subsections such as §N.M are in their section's file). How spec files are split: [README.md](README.md#how-the-files-are-organised).
