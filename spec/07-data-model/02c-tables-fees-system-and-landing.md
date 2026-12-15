> Spec › [07 — Data Model](../07-data-model.md) › §2 Tables, part 3 of 3

### fee_charges (platform fee per confirmed seat — feature-flagged, not in MVP; 05 §6.2)
| column | type | notes |
|---|---|---|
| id | uuid | |
| ride_request_id | uuid unique → ride_requests | one charge per confirmed seat |
| payer_id | uuid → profiles | passenger |
| amount_brl | numeric(6,2) | from `app_config.fee_per_seat_brl` at creation |
| psp_provider | text | efi / mercadopago / asaas … |
| psp_charge_id, pix_txid | text | |
| pix_payload | text | copia-e-cola string |
| status | fee_status | webhook-driven |
| expires_at, paid_at, refunded_at | timestamptz | expiry = min(created + 24 h, ride.depart_at − 60 min) |
| payer_name_masked | text | first name + initial taken from the PSP event, for refunds and support |
| webhook_raw | jsonb | last PSP event, stored **without** the payer block (Pix `pagador`/`devedor`: name, CPF) (2026-11-22, privacy policy §2). Whether the NFS-e needs the payer's CPF is open (Q12, accountant) |

Invariants: never linked to the driver's contribution; excluded from `cost_breakdown` and the comprovante; `waived` when ride `contribution_set = 0` (first version) or `fee_enabled = false`. Retention: 5 years (fiscal).

### support_tips
id, user_id, amount_brl, pix_txid, created_at — voluntary "Apoie o UFRJway" (MVP).

### push_tokens
user_id, expo_token, platform, updated_at.

### academic_calendar
semester_id, starts_on, ends_on, breaks daterange[], holidays date[].

### app_config
key, value jsonb — fuel_price_brl, consumption_km_per_l, tolls by corridor, cap rules, semester_id, `fee_enabled` (bool), `fee_per_seat_brl`, `fee_waive_free_rides` (bool); since 2026-12-02 the saved-route, waiting-list, quiet-hours and demand-floor limits listed in 13 §7.

### transit_* (from 09)
`transit_stops`, `transit_routes`, `transit_stop_times` subset near hubs (monthly GTFS import); `transit_schedules_ufrj` (curated internal/Intercampi lines).

### blocked_email_hashes (2026-12-06, QA A5; spec 13 §1)
`email_hash` text pk (SHA-256 hex of the trimmed, lower-case address without a `+tag`), `reason` (`banned` | `suspended`), `blocked_until`, `created_at`. Written by `delete_my_account` for a banned or suspended account; read by the sign-up gate; RLS on with no policies; purged daily after `blocked_until` (§5).

### audit_log
actor_id, action, target_type, target_id, meta jsonb, created_at. Admin actions and safety events (SOS pressed, share created, whatsapp revealed).

### access_logs
user_id, ip, user_agent, event, created_at — Marco Civil art. 15, 6-month retention, restricted to admins.

### landing_opinions (opinion form of the landing page — 10 §8, decided 2026-11-24)
| column | type | notes |
|---|---|---|
| id | uuid | |
| created_at | timestamptz | |
| form_version | smallint | bumped when a question or its options change |
| role | user_role | required |
| unit | text | optional; a label of the onboarding unit list, ≤ 40 chars |
| origin_zone | text | optional; `zones.slug` when it was sent (not a foreign key) |
| origin_bairro | text | optional free text, ≤ 60 chars |
| commute_modes | text[] | subset of bus, rail, car, carpool, motorcycle, ride_app, bike_walk, other |
| side | text | required: passenger, driver, both, none |
| would_use | smallint | required, 1–5 (5 = com certeza) |
| priorities | text[] | at most 3 of safety, cost, schedule, punctuality, community, meeting_point, women_only, comfort |
| comment | text | optional free text, ≤ 1,000 chars; erased after 12 months |
| source | text | optional `?ref=` tag of the shared link, `[a-z0-9_-]{1,40}` |
| contact_email | text | optional, lowercased, ≤ 254 chars; personal data |
| contact_whatsapp | text | optional, `+55` and 10 or 11 digits; personal data |
| contact_consent_at | timestamptz | set exactly when a contact is stored (check constraint): the moment the person consented |

No user id, name, IP or device id. Anonymous unless the person left a contact to be told when the beta opens. Not linked to any other table. The codes are shared with the page through `packages/shared/src/landingOpinion.ts`.
