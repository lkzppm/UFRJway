# 08 — Matching

Source: `research/tech-and-transit-data.md` §5; Caronaê design in `research/market-and-competitors.md` §2.4.

## 1. Shape of the problem

One endpoint of every ride is a campus **hub**; the other is a **zone/bairro** (optionally a pin). So this is not general many-to-many ridesharing; it is corridor matching around a small set of hubs. Caronaê's finding: a ride to your zone is usually enough, and the *volta* (leaving campus) is where most matches happen because everyone starts from the same place at similar times.

Two-sided consent always: the passenger requests, the driver accepts. No auto-assignment.

## 2. Levels of match

| Level | Passenger gives | Driver ride has | Match rule |
|---|---|---|---|
| Zone | direction, zone, time | same zone | coarse; always shown |
| Bairro | + bairro | same or adjacent bairro | preferred |
| Pin | + pickup point | route geometry | `ST_DWithin(route, pickup, 800 m)` + monotonic position |

Adjacent bairros: a small hand-curated adjacency table (e.g., Tijuca ↔ Vila Isabel ↔ Maracanã ↔ Grajaú; Botafogo ↔ Flamengo ↔ Humaitá; Icaraí ↔ Centro de Niterói ↔ Santa Rosa).

## 3. Search pipeline (`search_rides`)

1. **Hard filters (indexed)**: `status='open'`, `direction`, `depart_at` within `[wanted − window, wanted + window]` (default ±45 min for search, ride's own `window_min` for the ping logic), `seats_left > 0`, not blocked either direction, `women_only = false OR passenger.gender = 'woman'`, optional `driver verified`, weekday match for templates.
2. **Candidate generation**: same `zone_id` ∪ bairro in adjacency ∪ (if pin given) `ST_DWithin(meeting_point, pin, 4 km)` in MVP (`ST_DWithin(route, pin, 800)` once routes exist). Optional hard filters on the campus end: `p_hub_id` (exact hub) or `p_campus_slug` (any hub of that campus). With no zone/bairro/pin the search browses every ride of the campus end.
3. **Scoring** (lower is better):

```
score = w_time   * |depart_at − wanted| (min)
      + w_geo    * geo_penalty
      + w_rating * (5 − driver_rating_avg or 4.0 if <3 ratings)   # the rating as a driver since 2026-12-03 (04 §5)
      + w_rel    * (driver_cancel_count + no_show_related)
      + w_verif  * (driver verification < document ? 1 : 0)
      − w_hist   * (rode_together_before ? 1 : 0)

geo_penalty: 0 if same bairro; 1 if adjacent; 2 if same zone only;
             MVP pin term (no routes yet): meeting_point ≤ 1.5 km ⇒ same-bairro level, ≤ 4 km ⇒ adjacent level; best of bairro/pin terms wins; +2 when the exact hub matches
             with pin: walk_m/300 (ST_Distance to route) + detour_est/5min
detour_est ≈ 2 * ST_Distance(route, pin)  (metres → minutes at 25 km/h)
Monotonic check with pin: ST_LineLocatePoint(route, pin) must be < 0.98 for to_campus
                          and > 0.02 for from_campus (pickup not past the hub).
Defaults: w_time=1, w_geo=8, w_rating=3, w_rel=4, w_verif=5, w_hist=6
```
4. Return top 20 with score components (for explainability in the UI: "mesmo bairro", "sai 10 min depois").
5. True detour (routing API) only when a driver **accepts** a pin-based request: if detour > driver's max (default 10 min, Bynd's rule), warn the driver before confirming.

## 4. Recurring rides, saved routes and match on publish

- `ride_templates` with weekdays + time; cron instantiates concrete `rides` 7 days ahead, skipping breaks/holidays from `academic_calendar` and days where the driver is at `rides_max_per_driver_per_day`. The driver ends one with `end_template` (13 §6, 2026-12-06).
- A passenger can request "todas as ocorrências" of a template for the semester; acceptance creates requests on all future instances; either side can drop individual dates. (Not built; the passenger's side of this is now the automatic request below.)
- **Saved routes** (decided 2026-12-02, roadmap B1). A passenger's `standing_requests` row is a saved route: direction, campus hub, zone/bairro (and the optional address pin and label of the search), weekdays, time window, women-only preference, plus `notify` and `auto_request`. Contract: spec 13 §6.4; flows: spec 04 §4.8.
- **Match on publish** (replaces the nightly match written here before, which was never built). A ride is matched once against the active routes: right away by `publish_ride` and `publish_template`, and by a 15-minute job for template instances and for rides published during quiet hours (22:00–07:00, no pushes at night). Routes with `notify` get "Carona nova: Tijuca"; several rides in one run give one push with a count; a weekly ride is announced once in 14 days; at most 3 such pushes per person per day.
- **Fit rule** (`route_fits_ride`): same direction; same campus as the route's hub; the ride's weekday and local time inside the route's days and window; other end same bairro, an adjacent bairro, the same zone when either side has no bairro, or the ride's meeting point within 4 km of the route's pin; the women-only hard filter of §6, and the route's women-only preference as a filter (a women-only ride or a woman driver); never the passenger's own ride; no block either way; seats left.
- **Automatic request** (`auto_request`): the matcher asks for the seat for the passenger when the ride fits, leaves in 2 h or more, its contribution as shown now (`rides.contribution_due`, 2026-12-06) is under the passenger's ceiling, its driver's account is active, the passenger has no other request that day in that direction and is not suspended; at most as many automatic requests per ride as seats left, oldest routes first. Two-sided consent stays (§1): the driver accepts or declines. Rules for cancelling and the counters: spec 13 §6.5.
- **One tap**: `my_route_matches` lists, per route, the next rides that fit in the coming 7 days, with the same scoring as §3 (`wanted` = the middle of the route's window), so the home shows "próxima carona pra este trajeto" with "Pedir vaga".

## 5. Demand by corridor

- Counts only, never identities (decided 2026-12-02, roadmap B6). Source: the active saved routes; nothing else is logged (the "unmatched searches as anonymous counters" written here before were never built and are dropped).
- Empty search: `demand_count` gives "N pessoas pediram este trajeto neste horário" for the searched direction, campus, bairro (with adjacent ones) or zone, weekday and window, next to "Avise-me".
- Drivers' board: `demand_board` groups by direction, campus, zone and one-hour band ("12 pessoas querem carona Fundão → Baixada entre 17h e 19h" is three consecutive bands joined by the app). Encourages publishing where people already are.
- Privacy floor: a group of fewer than `demand_min_count` people is shown as nothing (0, or no row). The floor is 1 in the beta (2026-12-02): almost every corridor has fewer than three people and the counts carry no identity. Raising it to 3 (with one or two people, a bairro and an hour could point to a person) is reviewed after the beta (spec 11 Q23). Drivers no longer read the raw rows, which now carry an address pin. Contract: spec 13 §6.7.

## 6. Women-only and preferences

- `women_only` is a hard filter, applied in the RLS/select, never soft-scored.
- Passenger preference "prefiro motoristas mulheres" (women only) boosts rather than filters, with an explicit toggle to make it strict; empty state explains scarcity and offers alerts.

## 7. Group/convoy rides (later)

- Gas-station convoys (Niterói) map naturally to a "meeting point" + several drivers with the same template. Represent as multiple rides sharing a `meeting_point_text`; no special "bus" entity (regulatory reasons, 05 §1).

## 8. Data needed for routing

- Route geometry per ride from one routing call hub ↔ (pin or bairro centroid). Cache by (hub_id, bairro_id) for centroid-based rides so most rides need **zero** external calls.
- Corridor tolls table for the calculator: Ponte Rio–Niterói, Linha Amarela (per direction), Via Lagos (n/a), Linha Vermelha free.
