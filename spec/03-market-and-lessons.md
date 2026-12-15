# 03 — Market, Competitors and Lessons

Sources: `research/market-and-competitors.md` (full competitor table, ~100 URLs).

## 1. Landscape (Sep 2026)

| Name | Region | Model | Verification | Payment | Status |
|---|---|---|---|---|---|
| Uber (X/Moto/Seu Preço/Mulher) | Brazil, Rio | Professional ride-hailing, dynamic pricing, negotiation pilot | CNH-EAR, background check, live selfie; rider ID badge (2025) | In-app | Active; Uber Moto 3M riders in Rio; Uber Mulher 06h–20h in 13 capitals |
| 99 | Brazil | Ride-hailing + 99Negocia + 99Pay | CNH-EAR, facial recognition; passenger badge | In-app / Pix | Active; auto audio recording of all trips (Aug 2026) |
| inDrive | Brazil, Rio | Passenger-bid pricing, choose driver | Lighter driver docs; passenger facial ID | Cash/card | Active |
| BlaBlaCar Brasil | Intercity | Cost-sharing carpool + bus marketplace; price cap, 4-pax limit, women-only | ID/phone/e-mail, badges, ratings | Fee online; contribution cash/Pix to driver | 22.7M trips in 2025; "Só para elas" +129% |
| Bynd → BeeBynd | Corporate | Scheduled commute matching, 10-min detour cap | Corporate e-mail | Employer-funded | Acquired by Deskbee Sep 2025 |
| Waze Carpool | BR/US/IL/MX | Non-profit commute carpool, R$4–25 tiers, 2 rides/day cap | Social profile | Card via Google Pay | Shut down Sep 2022 |
| **Caronaê** | UFRJ | Gated classifieds + physical hubs + zones, no money | CPF + Intranet | None | Paused 2020; relaunch in preparation |
| UniCaronas / Zaznu / Daily Ride / Wepool / UFPR / RideUFF / "Me leva" | BR campuses | Student-built | Various | Free | All dormant or prototypes |
| Zimride | US universities | Licensed private ride boards | University SSO | Off-platform | Suspended Dec 2020 |
| Scoop | US enterprise | Per-ride commute carpool | Work e-mail | Employer credits | Collapsed 2020, pivoted |
| Hitch | Texas | Station-to-station intercity, scheduled | Background checks; school e-mail discount | In-app | Growing |
| Liftshare | UK universities | Private schemes | University membership | Off-platform | 20+ years |
| Karos Campus | France | Daily commute; pays drivers and student unions; riders free | Account | App pays drivers | Active |
| BlaBlaCar Daily | France | Subsidized commute; ambassadors; driver bonuses | Account | Subsidy | Active |
| Mobicoop | France | Cooperative, no commission, AGPL | Account | Free | Niche |

## 2. Why carpool products die (and what to do about it)

| Cause of death | Examples | Mitigation in UFRJway |
|---|---|---|
| No money for servers / store fees | Caronaê, every BR campus app | Free tiers + <US$50/mo target; secure a sponsor (Fundo Verde, Parque, CA/DCE) for the Apple fee; multi-admin ownership of accounts |
| Organizer turnover / graduation | UFPR, Zaznu | Institutional home (extension project or student org), documented ops, succession in roadmap |
| Commute shocks (COVID, hybrid) | Waze Carpool, Scoop, Zimride | Near-zero fixed cost so hibernation is cheap |
| Open marketplace lacks density | Zimride public board, HN consensus | Closed community, one destination, recurring schedules |
| Driver economics don't justify hassle | Waze (US), HN | Frame as cost-sharing among peers; make posting a recurring ride a one-time action; parking perk via PU |
| Never shipped | Wepool, RideUFF | MVP in one semester, see 11 |

## 3. Lessons to copy

1. **Closed community + institution-backed trust.** 81% of UFRJ respondents trust an institution-gated app. Show the gate (badge) everywhere.
2. **Schedule-based, recurring rides beat on-demand.** Karos, Daily, Liftshare, Hitch, Bynd, Caronaê all match on recurring routes/times. Class schedules repeat weekly for a semester.
3. **Zone → neighbourhood → hub.** Caronaê's insight: "a ride to your zone is often enough to escape the island". The *return* trip is where matching concentrates (everyone leaves from the same place).
4. **Physical anchors.** Caronaê's 10 hubs, UFPR's painted points, Hitch's stations, DC slugging. Curate hubs; print signage with QR codes.
5. **Cost-sharing with a visible cap.** BlaBlaCar (hard no-profit cap, 4 pax), Waze (R$4/10/25 tiers, 2 rides/day). Contribution paid off-app to the driver. "Grátis" is a first-class option.
6. **Women-only is mainstream and expected.** BlaBlaCar, Uber, 99, Waze had it. Must degrade gracefully (thin supply of women drivers).
7. **Reliability, not fraud, is the recurring complaint** (22% of BR carpoolers cite delays/cancellations). Enforce via reputation: no-show counters, confirm-before-departure ping, auto seat release.
8. **Negotiable/editable price is culturally normal in Brazil** (inDrive, 99Negocia, Uber Seu Preço). An editable suggested contribution within a cap fits.
9. **Pay or perk the supply side.** Karos pays drivers and student unions; Berkeley/Stanford use parking. UFRJ's lever is Prefeitura parking (Caronaê planned carpool-only spots).
10. **WhatsApp is where Brazilians talk.** In-app chat for pre-match privacy, `wa.me` hand-off after mutual acceptance and opt-in.

## 4. Positioning

- **Not** a ride-hailing app. No dispatch, no fares, no drivers earning income. "Carona entre gente da UFRJ."
- **Not** BlaBlaCar (intercity, strangers, fees). Short recurring commutes, closed community, no fees.
- **Not** a WhatsApp group. Verified identities, reputation, schedules, safety tools, searchable.
- The white space: no Brazilian ride-hailing or carpool player verifies institutional e-mail or targets campus commutes. Uber's "campus" offer is B2B vouchers only.

## 5. Price anchors (for the contribution calculator and copy)

| Reference | Value |
|---|---|
| Informal Niterói–Fundão seat | R$5–7 |
| Municipal bus fare | ≈R$4.70 (2025; verify) |
| Waze Carpool tiers (2018–22) | R$4 / R$10 / ≤R$25 |
| ANP Rio gasoline Jul 2026 | ≈R$6.56/L |
| Uber X Fundão↔Tijuca / Centro / Copacabana | ≈R$24 / R$29 / R$55–60 (derived, unverified) |
| Uber Moto 13-min trip | ≈R$13 |

Suggested contribution target: **R$5–12 per seat**, always below ride-hailing and near bus parity, capped by the no-profit formula (05 §3).
