> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §5. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Matching algorithms".

## 5. Ride-matching algorithms

### 5.1 Literature (cited)
- **Agatz et al.-style surveys / "Design and Management of Vehicle Sharing Systems"** (arXiv 1510.01158) — taxonomy: single-driver/single-rider vs multi, static vs dynamic, objective (min system-wide miles, max matches), time-window constraints.
- **"Fast Detour Computation for Ride Sharing"** (Geisberger et al., arXiv 0907.5269): "reasonable fit" matching — minimise `d(s',s)+d(s,t)+d(t,t')-d(s',t')` (extra distance of picking up at s and dropping at t on a route s'→t'); ~5 ms lookups with precomputed shortest-path structures, raising match rate from ~70% to ~90% vs city-list matching. This is the canonical detour formulation.
- **"The ridematching problem with time windows in dynamic ridesharing"** (IEEE, genetic algorithm): riders specify pickup and/or drop-off windows; drivers a max detour; solved as a multi-objective assignment.
- **"A New Model for a Carpool Matching Service"** (PLOS ONE 2015): road-network model, enumeration for small instances, ILP for medium, tabu search/simulated annealing for large (tabu hits optimum in 82% of cases).
- **"Matching algorithm for improving ride-sharing by incorporating route splits and social factors"** (PLOS ONE 2020): allow meeting points off the exact origin, weigh social compatibility.
- **BlaBlaCar engineering** (Medium): keep only matches whose detour (time and distance) is acceptable per the driver's preference; "Boost" creates synthetic rides by adding ≤5-minute detours; ML ranking on top. Article body returned 403 — details **unverified**, from search summaries.
- **GoTogether / "A Machine-Learned Ranking Algorithm for Dynamic and Personalised Car Pooling"** (arXiv 2307.05697): learning-to-rank from each user's acceptance history, non-monetary/social factors.
- **"Maximal Compatibility Matching for Preference-Aware Ride-Hailing"** (arXiv 2505.02599) and **"User preferences in ride-sharing mathematical models"** (Sci. Reports 2024, paywalled here — **unverified**): compatibility scores (gender, age, chattiness) added to a utility that trades comfort vs proximity with a tunable weight.
- **Polar-coordinate / geohash prefilter** (arXiv 1906.03394, 1809.02298): index trips by cells so candidate generation is O(cells), not O(rides).
- **Karos / goFLUX** (commercial): AI meeting-point selection for commuters; Morgan State "Smart Rideshare Matching" report on recurring-commute matching.

### 5.2 Recommended design for UFRJway (campus-centric, mostly recurring rides)
Because ≥1 endpoint is almost always the campus, the problem collapses to 1-D "corridor" matching:
1. **Data model**: `rides(driver_id, direction enum('to_campus','from_campus'), depart_at timestamptz, window_min int, seats int, hub_id, origin geography(Point), route geography(LineString) [from Routes/OSRM], route_len_m, recurring_weekdays int[], prefs jsonb)`; `ride_requests(passenger_id, direction, pickup geography(Point), earliest, latest, hub_id)`.
2. **Prefilter (index-backed, all in PostGIS)**:
   - same `direction`, `|depart_at - wanted| <= window`, weekday match for recurring rides;
   - `ST_DWithin(ride.route, req.pickup, 800)` (metres, geography → uses GIST index; the PostGIS tips page recommends `ST_DWithin` over buffers);
   - optional geohash/H3 cell equality on origin cells for cheap sharding.
3. **Detour scoring**: `frac = ST_LineLocatePoint(route::geometry, pickup::geometry)`; walking distance to the route `ST_Distance(route, pickup)`; monotonicity check (pickup fraction must be < drop-off fraction in travel direction); **estimated detour ≈ 2·ST_Distance + small constant**, or compute the true detour via one routing call for the top-K candidates only (Geisberger's formulation).
4. **Score** = w1·detour_min + w2·|Δt| + w3·(5 − driver_rating) + w4·walk_m + hard filters (gender preference "mulheres apenas" à la Caronaê/BlaBlaCar for Women, verified-student flag, seat availability). Return top 10; let the passenger request, driver accepts (two-sided consent, no auto-assignment).
5. **Recurring rides**: store a template + generate concrete instances 7 days ahead via a cron Edge Function; matches on templates surface "same ride every Tue/Thu".
6. Only call an external routing API when a ride is **created/edited** (1 call) and for the **final detour check on accept** (1 call) — keeps you in Google's/Mapbox's free tiers even at 10k MAU.

---
