> Spec › [07 — Data Model](../07-data-model.md) › §2 Tables, part 1 of 3

## 2. Tables

### profiles (1:1 with auth.users)
| column | type | notes |
|---|---|---|
| id | uuid pk → auth.users | |
| email_domain | text | derived; e.g. `poli.ufrj.br` |
| first_name, last_name | text | public shows `first_name + initial` |
| photo_path | text | Storage, public bucket; nullable (optional at sign-up, initials avatar as fallback); face visible when set |
| role | user_role | self-declared |
| unit | text | CT, CCMN, CCS, CFCH, CCJE, CLA, FND, Macaé, Caxias… (seed list); ≤ 60 characters (check, 2026-12-06, QA M16). `first_name` ≤ 60 and `last_name` ≤ 80 are checked by the table too |
| gender | gender | optional, default `undisclosed` |
| birth_confirmed_18 | bool | attestation |
| whatsapp_e164 | text | optional, encrypted, revealed only to accepted counterparts when `share_whatsapp` |
| share_whatsapp | bool | default false |
| verification | verification | default `email` |
| email_verified_at, reverify_due_at | timestamptz | annual re-OTP; `email_verified_at` = `auth.users.email_confirmed_at` (null until confirmed, 2026-12-06) |
| driver_status | driver_status | default `none` |
| rating_avg, rating_count | numeric, int | denormalized; both roles together. Kept for builds older than 2026-12-03, not read by new screens |
| driver_rating_avg, driver_rating_count | numeric(3,2), int default 0 | denormalized: ratings received on rides the person drove (2026-12-03, 04 §5) |
| passenger_rating_avg, passenger_rating_count | numeric(3,2), int default 0 | denormalized: ratings received on rides the person rode as a passenger |
| auto_release_count | int default 0 | seats released at T−15 for want of a presence confirmation, per current semester like the counters below (2026-12-06, 13 §6 `ride_day_presence`); from the third, each also adds 1 to `late_cancel_count`. Private (not in `profiles_public`) |
| no_show_count, late_cancel_count, driver_cancel_count, driver_no_show_count | int | per current semester (reset by cron with `semester_id`: `reset_semester_counters`, daily at 03:10 in Rio, zeroes them once when `semester_id` changes; suspensions already running are kept; built 2026-12-06, QA audit M15). `driver_no_show_count` (2026-12-03) counts rides a passenger reported as "o motorista não apareceu", once per ride |
| suspended_until, banned_at | timestamptz | |
| is_admin | bool | RBAC |
| deleted_at | timestamptz | soft delete → anonymize job |

### vehicles
id, driver_id → profiles, model, color, plate (encrypted; masked view), seats_max (≤4 passengers), active. At most one active car per driver (unique partial index, 2026-12-06, QA L10).

### driver_documents
id, driver_id, kind (`cnh`,`crlv`,`selfie`,`certidao_pf`), storage_path (private bucket, deleted after decision), status, reviewer_id, reviewed_at, expires_at, cnh_number_hash, cnh_category, plate, notes. Retention: images 30 days max; metadata kept.

### campuses
id, slug (`fundao`,`praia_vermelha`,`centro`,`caxias`,`macae`), name, active.

### hubs (pickup points on/near campus)
id, campus_id, name, description, location `geography(Point,4326)`, lit bool, photo_path, transit_notes, active, sort_order. Seed from 09. `lat`/`lng` are stored generated columns from `location` so PostgREST returns numbers. `campuses` also carries `location` (+ `location_verified`, generated `lat`/`lng`) to frame the map. Coordinates are seeded from OpenStreetMap (OSM ids recorded in the migration) with `location_verified = false` until captured on site (2026-09-07).

### zones and bairros
`zones(id, slug, name)`: norte, sul, oeste, centro, baixada, niteroi_sg, outros. `bairros(id, zone_id, name, municipality, centroid geography(Point,4326))`. Seed from IBGE/data.rio bairro list (Rio) + main Baixada/Niterói/SG municipalities' bairros.
