> Spec › [05 — Legal, Safety and Privacy Requirements](../05-legal-safety-privacy.md) › §3

## 3. Contribution calculator and cap

```
fuel_cost   = distance_km / consumption_km_per_l * fuel_price_brl_per_l   # defaults: 11 km/L, ANP-RJ monthly average (config)
tolls       = sum of tolls on the corridor (Ponte Rio–Niterói, Linha Amarela; Linha Vermelha is free)
trip_cost   = fuel_cost + tolls                          # optional wear allowance flag, default off
occupants   = 1 (driver) + accepted passengers
cap_per_pax = trip_cost / occupants                     # driver always bears own share
suggested   = round_to_0.50( min(cap_per_pax, trip_cost / (1 + seats_offered)) )
```
- Show "custo estimado R$ Y, sugerido R$ X por pessoa". Driver may set 0…cap. If passenger count changes, recompute and show; never let per-passenger amount exceed cap.
- Fuel price is a server config updated monthly from ANP (Jul 2026 RJ ≈ R$6.56/L).
- Store the computation on the ride for the comprovante and the driver's yearly "resumo de rateio" (helps document non-income for tax purposes).

### 3.0 Rule as applied (decided by default on 2026-12-06 following CLAUDE.md rule 1 and this section as written, QA audit C2, Q27; the owner may override)

- **What each passenger owes** = `min(contribution_set, trip_cost / (1 + accepted passengers))`, recomputed whenever the accepted count changes (an accept, a cancellation, a seat withdrawn by a car change). It is `rides.contribution_due`, a generated column (accepted = `seats_total − seats_left`), so no RPC can forget it. The driver never receives more than `trip_cost` in total.
- **The stored cap** (`rides.contribution_cap`) is the share with one passenger, `trip_cost / 2`: the most anyone can ever owe, the bound on what the driver may set at publish (0…cap). It is fixed in code; the former `app_config.cap_rules` key is removed (a value of 1 would have let one passenger pay the whole trip, against "driver always bears own share").
- **Everything that shows or encodes the amount** uses what is owed now: the ride screen, the Pix copia-e-cola, the comprovante ("Ver a conta": people in the car = driver + accepted, at least 2), the search and saved-route cards (`search_rides` and `my_route_matches` return `contribution_due` since 2026-12-06; an older database without it falls back to `contribution_set`) and the payment reminders. The automatic-request ceiling compares the same value (spec 13 §6.5 rule 3). A card can only overstate: adding a passenger never raises the amount.
- **Rounding** (QA M2): the trip cost multiplies before it divides (`distance × price ÷ consumption + tolls`); every per-passenger amount (cap, owed) is **floored** to the cent, so it is never above the exact share; distances are rounded to 0.1 km before any computation. The app (`packages/shared/src/contribution.ts`) and SQL do the same; the shared vectors are in `packages/shared/test/contribution.test.ts`, `supabase/tests/contribution.sql` and `supabase/tests/qa_cost_cap.sql`.

### 3.1 Where each input comes from (decided by default on 2026-12-06 following CLAUDE.md rules 1 and 9, QA audit C4, A9, Q28; the owner may override)

- **Fuel price and consumption:** `app_config` only (`fuel_price_brl_per_l`, `consumption_km_per_l`). Anything the client sends is ignored. No fuel price → nothing is published (no R$ 0 rides by accident).
- **Tolls:** only keys of the official table `app_config.tolls` (09 §5) in `cost_breakdown.toll_corridors`; a repeated key counts once; an unknown key, or any key while the table is flagged `verified: false`, is refused. A numeric `tolls` from the client is ignored. A recurring ride keeps its corridors; a corridor the table drops is left out of the next generated rides.
- **Distance:** the driver's km (0.5–300, rounded to 0.1 km) is bounded by what the server knows, `ride_distance_estimate`:
  1. campus Fundão and a bairro with `bairros.approx_km_to_fundao`: that value (`table`);
  2. otherwise, a meeting pin and a campus point (the hub, else its campus): the straight line × `app_config.distance_detour_factor` (`pin`). The factor is **2.1**, the top of the country circuity averages (1.12–2.10) in Ballou, Rahardja & Sakai (2002), *Transp. Res. Part A* 36(9):843–848, as summarised by Lee & Chae (2023), *ISPRS IJGI* 12(2):57. It is an upper bound, not an estimate; short urban trips can have higher circuity, so the driver may lower the km;
  3. otherwise no bound (`driver`): the km the driver typed stands within 0.5–300.

  The stored distance is `min(typed, bound)`; `cost_breakdown` records `distance_source` and `distance_bound_km` for the comprovante. The Fundão distance is never used for another campus. Case 3 closes when `bairros.centroid` is imported from data.rio (09 §4) or when routing (06) is wired; until then a driver choosing a bairro from the list without a pin, on a bairro without `approx_km_to_fundao`, still sets the km.
