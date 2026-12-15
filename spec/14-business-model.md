# 14 — Business Model and Profit Plan

**Status: proposal (2026-11-19), pending team + mentor sign-off (Q13) and lawyer/accountant review (Q11, Q12).** Until signed off, `spec/05` §6 and the product rules in `CLAUDE.md` stay in force; §10 lists what changes when this is approved.

Sources: `research/business-model-and-profit.md` (evidence, dated figures, sources) and the private admin site `apps/admin` (`/custos/`: infrastructure cost and capacity; `/`: this plan with its simulators; models in `apps/admin/src/lib/`). Where the two differ on infrastructure, the cost plan wins (the research used the old spec/06 §6 placeholders). This is product research, not legal or tax advice.

## 1. Decision in one paragraph

The mentor (Prof. Xexéo, EEL873) asked for a cost plan with a profit target. UFRJway becomes a **for-profit company whose rides stay capped cost-sharing** (scenario A): the company earns from the matching service, the drivers never earn. Revenue comes from a **flat fee paid by the passenger to UFRJway per confirmed seat (R$1,50, ceiling R$2,00)**, a **per-route monthly pass (R$9,90)** for recurring pairs, and a second layer of **employer programmes, paid institutional pilots, grants and sponsorship**. Drivers pay nothing and keep 100% of the contribution, which still moves passenger→driver by Pix outside the app. Making drivers earn (scenario B, a ride-hailing model) is rejected: at campus price levels it earns about the same per seat (R$1,36–1,42 vs R$1,25 net) while importing municipal licensing, driver credentialing, labour-law exposure and half the driver supply.

"Lucro da plataforma ≠ lucro do motorista" is the sentence to keep in every pitch.

## 2. Invariants (what must hold for a for-profit platform to stay outside "transporte remunerado")

1. The driver's contribution never exceeds the proportional real cost (`spec/05` §3), the driver bears an equal share, money moves Pix to Pix, and the driver is already making the trip.
2. The platform fee is **separate, flat, paid by the passenger**, charged per confirmed seat or per period, and never appears in the driver's comprovante de rateio. Never a percentage of the contribution.
3. **No money reaches a driver beyond the capped contribution.** Employer and sponsor money goes to the platform or lowers the passenger's fee; cash bonuses, fuel vouchers or redeemable points for drivers are remuneration and are forbidden. Universal in-kind perks (carpool parking) are allowed pending Q12.
4. Drivers publish; the platform never dispatches or prices above the cap. Habituality flag (>2 rides/day) and comprovante stay.
5. Wear/depreciation, if ever enabled, is an itemised optional line inside the same cap, default off.
6. Copy never promises income ("ganhe dinheiro dirigindo" is out); driver vocabulary stays contribuição/rateio.

Context that raises the stakes: CTB art. 231 VIII is **gravíssima with vehicle removal** (not média, as `research/legal-safety-payments.md` said), and DETRO-RJ called BlaBlaCar "transporte ilegal" in June 2026 for pre-publishing routes, times and boarding points. Enforcement falls on drivers, mostly on intermunicipal legs.

## 3. Revenue streams

| Rank | Stream | Who pays | Price | When |
|---|---|---|---|---|
| 1 | Flat fee per confirmed seat | Passenger → UFRJway, separate dynamic Pix | **R$1,50** (test R$1,00–2,00; R$2,00 is the ceiling: 16–20% of total spend, BlaBlaCar's band) | Fee-on gate (§8 phase 3) |
| 2 | Per-route monthly pass | Passenger | **R$9,90/month** per recurring route (semester variant ≈R$39,90, to test) | After a pair repeats |
| 3 | Employer programme (Cenpes, CEPEL, Parque Tecnológico companies, Ebserh/HUCFF) | Employer → UFRJway; covers employees' fees | Anchor R$12.500–30.000/year (Parque fee table); no carpool quote exists | 2027/2 |
| 4 | Paid pilots, prizes, grants (PR-6 innovation procurement, Fundo Verde, FAPERJ Centelha, Sebrae) | UFRJ / funders | Dispensa ≤ R$65.492,11 (2026); CPSI ≤ R$1,6M; Centelha ≤ R$128.000 + bolsa | One-off; funds the pilot |
| 5 | Sponsorship | Brands → UFRJway | Modelled at zero until reach is measured | Later |

**Rejected:** driver-side fee or subscription (BlaBlaCar Brasil's 15% / Piloto R$19,99 since 2025 — supply is the scarce side); percentage commission; split payments, wallets or escrow of driver money; ads (≈US$15–120/month at 5k MAU, CDC exposure); selling user data; paywalling any safety feature.

## 4. Pricing and charging rules

- Fee charged only on a confirmed seat; PSP dynamic Pix with txid, expires at 24 h or T−60 min; unpaid → seat released (`spec/05` §6.2 flow).
- **WhatsApp, plate and Pix key are revealed only after the fee is paid** (today: after mutual acceptance). Since 2026-12-02 every reveal and the chat go through one predicate, `seat_confirmed`, which already includes the fee (spec 05 §6.5, spec 13 §6.3).
- Driver cancels → fee refunded; passenger cancels < 24 h before → fee kept (CDC disclosure required, Q12).
- "Grátis" rides: fee waived in the first version (unchanged).
- Launch grace: first two weeks of fee-on, a new passenger's first seat is free (proposal).
- PSP must be **percent-only**: Mercado Pago 0,99% or Efí 1,19% keep ≈99% of a R$1,50 fee; Asaas (R$1,99 flat) and Woovi fixed (R$0,85) destroy it. Pass charged as a one-off monthly dynamic Pix, not Pix Automático (Efí charges R$3,50 per settled Pix Automático).
- Stores: fee and pass described as bookings of real-world rides (Apple 3.1.3(e), Google Play Payments §3 "transportation services"); avoid any subscription that unlocks app features (Apple 3.1.1 → IAP).

## 5. Leakage (the main revenue risk)

Short recurring trips between the same people is the profile on which BlaBlaCar Poland abandoned its passenger fee (2017). Countermeasures in order: (1) price recurring pairs per period (pass), (2) make a third party pay (employer), (3) keep value only the app gives — verified identity, reputation, share-trip/SOS, comprovante, and the **CT parking perk** (lot E2 is reserved for cars with ≥2 occupants in the PR-6 concession terms; verifying it through registered in-app caronas cannot leak), (4) reveal contacts only after payment, (5) keep the fee small. KPI: repeat-pair bookings vs paid fees.

## 6. Unit economics and break-even

Net per paid seat (Efí 1,19% + Simples Annex V first band 15,5%): **R$0,83 at R$1,00 · R$1,25 at R$1,50 · R$1,67 at R$2,00.**

Infrastructure cost comes from the cost plan (`apps/admin`, `/custos/`; prices read 2026-11-19, PTAX R$5,8889/US$): the floor is **US$45,90 ≈ R$270/month** (Supabase Pro + staging Micro, Apple, Play, domain) and stays on the Micro tier up to ≈15k MAU (R$559 at 5k MAU, R$962 at 15k). Landing and plan moved to **Cloudflare Pages Free** on 2026-11-22, which removed the Vercel Pro seat (US$20 ≈ R$118/month) that commercial use would have required (Vercel Hobby is personal/non-commercial only; Cloudflare's self-serve terms carry no such restriction, not verified on the terms page). Infra cost per confirmed seat falls from **R$1,38 at 500 MAU** (close to the fee itself) to R$0,29 at 5k and R$0,16 at 15k: the pilot loses money per seat by construction, scale pays.

| Monthly cost line | Value | Source |
|---|---|---|
| Infrastructure | R$270 floor (≤≈1k MAU), R$559 at 5k MAU, R$962 at 15k | cost plan §5–7 |
| Accountant + digital certificate | R$284 | Agilize Basic R$259 + R$25 amortisation |
| Operations reserve (moderation, e-mail overage, marketing, support) | R$1.000 (assumption; can be zeroed) | — |

Convention: MAU = 1,5 × monthly paying passengers and 8 / 11,2 / 14,4 paid seats per paying passenger (research §7.1), the same as the profit table below and the simulator on the admin site (`/`). (The cost page's own break-even in `/custos/` §9 uses its usage ratios, ≈2,6 MAU per paid seat, so it reads ≈1.440 seats with the reserve; this section is the reference.)
- **Hard-cost break-even (infra + accountant): ≈440 paid seats/month at R$1,50 (≈22 per teaching day).**
- **With the reserve: ≈1.240 seats/month (≈62 per teaching day)**, i.e. ≈85–155 monthly paying passengers — about Caronaê's measured early volume, and above the old "≈60 rides/day" fee-on gate of spec/05 §6.2.

Annual operating profit **before team pay** (R$1,50; volume assumptions in the research §7.4, infra replaced by the cost plan):

| Case | Monthly paying passengers | Paid seats/month | Scenario A | A + institutional layer |
|---|---|---|---|---|
| Floor (Caronaê-like) | 160 | 1.280 | ≈R$500 | ≈R$11.100 |
| **Planning base** | 500 | 4.000 | **≈R$41.300** | ≈R$51.900 |
| Target | 2.000 | 22.400 | ≈R$308.300 | ≈R$362.600 |
| Stretch | 5.000 | 72.000 | ≈R$1,0M | ≈R$1,2M |

Volume is the unknown (7× between planning and target). Plan on the planning base; the pilot replaces the assumptions.

Profit targets for Q13 (monthly, before team pay, net of the reserve, R$1,50): break-even ≈1.240 seats (≈85–155 paying passengers); **R$2.000** ≈2.840 seats (≈195–355); **R$5.000** ≈5.240 seats (≈365–655, ≈262 per teaching day); **R$10.000** ≈9.340 seats (≈640–1.170, ≈467 per teaching day). Recomputed 2026-11-22 with the Cloudflare floor (was ≈1.340 / 2.940 / 5.340 / 9.430 with Vercel Pro).

## 7. Company

- **Entity:** Simples Nacional ME as **SLU or LTDA**, optionally opened through **Inova Simples** (LC 123 art. 65-A) as an on-ramp. MEI (no partners, R$81k cap) and Empresa Júnior (non-profit by law, Lei 13.267/2016) cannot hold the profit.
- **Tax:** with no payroll, Fator R = 0 → **Annex V, 15,5%** first band (Annex III 6% only with payroll ≥28% of revenue). Rio ISS (5%) is inside the DAS. National NFS-e mandatory in Rio since 2026-01-01; IBS/CBS fields for Simples from 2027-01-01. Assume one automated NFS-e per fee or pass until the accountant confirms consolidation (the pass cuts document count).
- **One-off setup:** ≈R$1.050 (JUCERJA + e-CNPJ + signature; secondary quote) + legal review R$5–10k (assumption, get quotes).
- Not holding driver money keeps the company a merchant, not a payment institution (Res. BCB 80; the thresholds quoted in spec/05 were revoked by Res. BCB 494/2025).

## 8. Rollout with gates

| Phase | When | What | Gate to next |
|---|---|---|---|
| 0 Decide | Nov–Dec 2026 | Sign-off (Q13); lawyer + accountant (Q11, Q12); price-test survey at Fundão (Q14); contact PR-6 (Prêmio Engaja / procurement), Fundo Verde/COPPETEC, Parque Tecnológico, CT Decania (parking) | Written lawyer opinion; entity chosen |
| 1 Set up | Jan–Feb 2027 | Open the company; accountant; PSP account (Efí or Mercado Pago) + sandbox; store review notes | CNPJ, PSP sandbox, NFS-e automation |
| 2 Pilot, fee off | Mar–Apr 2027 (2027/1 start, confirm calendar) | Launch fee-off with the voluntary "Apoie" Pix; log repeat pairs; pitch parking perk | ≥22 completed seats/teaching day for 2 weeks (hard-cost break-even) + lawyer clearance |
| 3 Fee on | ≈weeks 5–8 of the semester | `fee_enabled`, R$1,50; pass for repeat pairs; first employer conversations | ≥62 paid seats/teaching day (break-even with reserve); fee conversion stable |
| 4 Institutional | 2027/2 | First employer programme; paid pilot under the dispensa ceiling or via the foundation; next Centelha/Sebrae windows | ≥1 signed institutional line |
| 5 Federation | 2028+ | UFF/Niterói corridor first; needs a new DB-enforced gate rule (rule 4 is `*.ufrj.br` only) | Two net-positive semesters |

**KPIs:** weekly MAU and paying passengers; paid seats per teaching day; fee conversion (≥85% of accepted seats paid in 24 h); repeat-pair share and pass take-up (leakage proxy); net revenue per paid seat (≥R$1,20); monthly surplus vs the cost line; refunds/chargebacks; reports per 1.000 rides and median resolution vs the 48 h SLA; drivers flagged >2 rides/day; institutional pipeline.

## 9. Open questions

Q11–Q14 in `spec/11` §3; the full lawyer (10) and accountant (9) lists are in `research/business-model-and-profit.md` §9.

## 10. What changes after sign-off (not applied yet)

- `CLAUDE.md` product rules 1–3 and `spec/05` §1/§6: reframe to "for-profit platform, capped cost-sharing drivers"; add the invariants of §2; per-route pass; percent-only PSP table; reveal-after-payment; CTB 231 VIII correction; DETRO Jun 2026; revoked BCB thresholds; national NFS-e; Inova Simples basis (LC 123 art. 65-A).
- `spec/07`: tables for passes and fee refunds; retention rows for PSP/NFS-e data; privacy policy draft.
- `spec/03`: BlaBlaCar Brasil driver-side fee/Piloto; Karos acquiring BlaBlaCar Daily; €100 French bonus ended 2025-01-01; Waze fee history contested.
- `spec/01` and `spec/03` §5: bus fare R$5,00 (since 2026-01-04); Uber estimates pre-date the +49,5% app-price inflation of 2025 in Rio.
- Rebranding of landing, app and video: `spec/11` §1, "Business-model pivot", step 3.
