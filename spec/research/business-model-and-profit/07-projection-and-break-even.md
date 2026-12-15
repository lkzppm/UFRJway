> Research › [UFRJway Can Profit by Charging Passengers, Not Drivers](../business-model-and-profit.md) › §7. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the full list is [sources.md](sources.md).

## 7. Bottom-up projection: cash break-even is small, profit depends on volume nobody has measured

### 7.1 Inputs

**Infrastructure (placeholder table, to be replaced by the cost-and-capacity study).** These are the ranges in `spec/06-architecture-and-stack.md` §6, unchanged. They include Apple Developer (about US$8/month) and Google Play (US$25 one-time), so the model adds no store fees on top. Conversion at the assumed R$5.00 per US$; between 1k and 10k MAU the model interpolates linearly on the high end (conservative).

| Item (placeholder from spec/06 §6) | Pilot (≤1k MAU) | 10k MAU |
|---|---|---|
| Total infrastructure, USD/month | **≈10-45** | **≈100-350** |
| Same in BRL/month at R$5.00/US$ (assumption) | **≈R$50-225** | **≈R$500-1,750** |
| Used in the model | high end, R$225/month at ≤1k MAU | high end, R$1,750/month at 10k MAU |

> **Superseded (2026-11-19):** the finished cost plan puts the infrastructure floor at US$65.90 ≈ R$388/month (PTAX R$5.8889/US$; Supabase Pro plus staging, Vercel Pro for commercial use, stores, domain), R$677 at 5k MAU and R$1,080 at 15k. `spec/14-business-model.md` §6 recomputes break-even and profit with those figures; the tables below keep the placeholders as written.

**Other costs.** Accountant R$259/month plus certificate amortisation R$25/month (= R$284/month, from §4.4); an **operations reserve of R$1,000/month** for moderation tooling, SMS or e-mail overage, marketing, domain and support (**assumption, unsourced**; shown separately so it can be zeroed). **Not modelled:** pró-labore or team pay, legal retainer beyond the one-off review, insurance, user-acquisition spend, tax on profit distribution, and the cost of the 48-hour report SLA. "Profit" below therefore means **operating contribution before team pay**.

**Unit economics of one paid seat, Simples Annex V first band, Efí 1.19%:** a R$1.00 fee nets **R$0.83**, R$1.50 nets **R$1.25** and R$2.00 nets **R$1.67** after PSP and DAS (R$1.21 at R$1.50 in the second DAS band). Fee sensitivity at the planning and target volumes below: R$1.00, R$1.50, R$2.00 give monthly profit of about R$1,800 / R$3,500 / R$5,200 at 500 MAP and R$16,600 / R$25,600 / R$34,500 at 2,000 MAP. These ignore any fall in paid share from a higher fee, which is not estimable from the notes.

### 7.2 Break-even

Hard costs (infrastructure R$50-225 plus accountant plus certificate = **R$334-509 per month**) are covered by **about 270-410 paid seats per month at R$1.50 (13-20 per teaching day)**, 400-610 at R$1.00 and 200-305 at R$2.00. Adding the R$1,000 operations reserve (**R$1,334-1,509 per month**) lifts break-even to **about 1,070-1,210 seats per month at R$1.50 (roughly 53-60 per teaching day)**, 1,600-1,810 at R$1.00 and 800-910 at R$2.00. That last figure is close to the repo's "≈60 completed rides/day" gate in `spec/05` §6.2, so the existing threshold is reasonable if one ride is about one paid seat, while the hard-cost break-even is reached at roughly a quarter of that volume. In MAP terms at the planning, target and stretch paid-seat intensities (8, 11.2 and 14.4 paid seats per MAP-month), break-even with the reserve needs about **90-160 MAP**, i.e. about Caronaê's measured early volume.

Illustrative profit targets (the team and mentor must choose the number; these are **proposals**), at R$1.50 and net of the reserve: break-even needs about 90-160 MAP; **R$2,000/month** needs about 200-360 MAP (about 2,900 paid seats); **R$5,000/month** needs about 370-660 MAP (about 5,300 seats, 265 per teaching day); **R$10,000/month** needs about 640-1,170 MAP (about 9,300 seats). The wide spread inside each range is the paid-share assumption again.

### 7.3 The 8-week target

The "8-week target" is the launch target in `spec/10` §6 (5,000 verified sign-ups, 400 drivers, 100 rides per weekday eight weeks after launch). Because the fee stays off at launch (§8), this section applies the same eight-week horizon to the period after the fee goes live (**modelling choice**); early adoption and fee friction justify a lower paid share than the mature case (40% / 60% / 80% of 16 gross seat-trips):

| 8 weeks after fee-on, run-rate at week 8 (A, R$1.50) | Low | Target | High |
|---|---|---|---|
| MAP (assumption) | 200 | 400 | 800 |
| Paid seats per MAP-month | 6.4 | 9.6 | 12.8 |
| Paid seats per month / per teaching day | 1,280 / 64 | 3,840 / 192 | 10,240 / 512 |
| Fee revenue per month (gross) | R$1,920 | R$5,760 | R$15,360 |
| Net after PSP and DAS | R$1,600 | R$4,800 | R$12,800 |
| Costs per month (infrastructure at 1.5 x MAP MAU, accountant, certificate, R$1,000 reserve) | R$1,509 | R$1,509 | R$1,543 |
| Monthly surplus before team pay | R$91 | R$3,290 | R$11,254 |
| Cumulative gross over the 8 weeks (linear ramp, about 0.9 x run-rate month) | about R$1,700 | about R$5,200 | about R$13,800 |

The low case merely breaks even, which is the honest message: with Caronaê-like adoption the fee pays for itself and nothing more.

### 7.4 Annual projection by scenario at steady state

Case definitions (all **assumption**): *Floor* = 160 MAP, 8 paid seats (the Caronaê-observed benchmark); *Planning* = 500 MAP, 8 paid seats (the notes' low case, recommended as the planning base); *Target* = 2,000 MAP, 11.2 paid seats; *Stretch* = 5,000 MAP, 14.4 paid seats. Seats per month are 1,280, 4,000, 22,400 and 72,000, that is 64, 200, 1,120 and 3,600 per teaching day; the stretch case equals roughly 17-28% of the 13,000-21,000 cars per day in §6 carrying one paying passenger, so it is an upper bound, not a forecast. **Federation** (other Rio universities) adds MAP equal to 25% / 50% / 75% of the UFRJ MAP in the planning / target / stretch cases because those campuses have no hubs, no parking perk and no institutional channel (**assumption**). **Scenario C** adds the institutional layer from §2 as annualised averages: planning R$12,500 (one small employer programme); target R$67,500 (three employers at R$12,500 plus R$30,000 average of paid pilots); stretch R$240,000 (six employers at R$22,500, R$65,000 of pilots, R$40,000 sponsor). These are anchors from published tables, not quotes. **Scenario B** assumes an average fare of R$10, a 20% take rate (Uber keeps about 20% in Brazil per secondary coverage, BlaBlaCar 16-20%), 1.5% of the full fare to the city (status unverified), PSP cost on the full fare, **half the supply of A** because of driver credentialing and the 10-year vehicle rule, and a R$12,000/year compliance placeholder; APP insurance, driver vetting and labour exposure are **not modelled**.

Annual operating profit before team pay (R$), reserve included:

| Case | Paid seats/month | A: fee revenue | **A profit** | A + other Rio universities | **C = A + institutional layer** | C + other universities | **B** |
|---|---|---|---|---|---|---|---|
| Floor (160 MAP) | 1,280 | 23,000 | **about 1,100** | n/a | about 11,600 | n/a | about -19,200 |
| Planning (500 MAP) | 4,000 | 72,000 | **about 41,900** | about 56,900 | about 52,400 | about 67,400 | about 4,000 |
| Target (2,000 MAP) | 22,400 | 403,000 | **about 307,500** | about 464,300 | about 361,800 | about 518,700 | about 157,600 |
| Stretch (5,000 MAP) | 72,000 | 1,296,000 | **about 1,000,700** | about 1,745,100 | about 1,191,500 | about 1,929,900 | about 552,100 |

Three readings of the table follow. First, **at planning volume the platform makes about R$42k a year (about R$3,500 a month)**, a real but modest surplus; institutional lines raise it by about R$10k, so they do not change the picture until volume is proven. Second, **B is not a better business**: net per paid seat before fixed costs is about R$1.36-1.42 against A's R$1.25 because campus fares sit near bus parity (R$5 per leg), while B carries a halved supply and the whole compliance load; at a R$6 fare and 25% take B loses money at planning scale. B only becomes lucrative if priced like ride-hailing (an estimated R$24 or more to Fundão, 20% take), which is a different, regulated product competing head-on with Uber and 99 (an ITDP Brasil study, secondary, reports average fares up over 80% in 2018-2023 while drivers' proportional share fell about 17%). Third, **volume dominates everything**: the spread between planning and target is 7x in profit, and nothing in the notes lets the team say which is closer to the truth. The Simples ceiling of R$4.8M is not reached in any case.

---
