> Research › [Market & Product Research — UFRJ-only Carpooling App](../market-and-competitors.md) › §4. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: the `[Sn]` markers resolve in [sources.md](sources.md).

## 4. Product patterns for a niche campus carpool app

### 4.1 Matching: recurring rides vs one-off
- **Recurring, schedule-based matching** is the norm in every surviving commuter product (Karos, BlaBlaCar Daily, Liftshare "regular journeys", Waze "planned rides", Bynd calendar). For UFRJ, class schedules repeat weekly for a semester — a driver should be able to publish "Seg/Qua/Sex, sai do CT às 18:10 → Tijuca" once.
- **Zone-first matching** (Caronaê): let riders search by zone (Zona Norte/Sul/Oeste/Centro/Baixada/Niterói) then narrow by neighborhood; on the way *in*, match on origin neighborhood → campus hub; on the way *out*, hub → destination zone. Caronaê found the *return* trip is where matching potential concentrates (everyone leaves from the same place at similar times).
- **Detour budget**: Bynd caps detour at 10 minutes; Waze matched only riders on the driver's existing route.

### 4.2 Offer vs request flows
- **Offer-first ("classificados")** worked at Caronaê: drivers post seats; riders browse/filter and join a per-ride chat. Simple, and mirrors how Facebook groups behave.
- **Request-first** (Waze: riders request from any number of drivers and wait for one to confirm) adds a demand signal drivers can react to; useful for the inbound trip where riders are scattered.
- Recommended: support both, but default UI to *offers* and show a lightweight "quem precisa de carona pra Zona Norte às 18h" demand board so drivers see latent demand (Caronaê's hubs did this physically).

### 4.3 Meeting points
- Named, fixed pickup points solve most coordination problems: Caronaê's 10 color-coded hubs by center; Niterói's "posto X"; Hitch's stations. Ship a curated list of Fundão hubs (CT blocos, CCMN, CCS, Letras, EEFD, Reitoria, Terminal de Integração) and well-known off-campus points (Praça Saens Peña, Largo do Machado, Estação Central, Caxias terminal…). Let drivers pick from the list rather than free-text.

### 4.4 Women-only rides and gender preferences
- Mainstream in Brazil now: BlaBlaCar "Só para elas" (+129% in 2025; only women can book), Uber Mulher (13 capitals, 6 am–8 pm), 99Mulher, Pítia routing; Waze Carpool had a same-gender filter. The Feevale study found lack of women-only options a stated barrier.
- Pattern: a per-ride toggle "só mulheres" set by a female driver; a search filter for female riders; and optionally a profile preference "prefiro caronas só com mulheres". Note Uber's lesson: supply of female drivers is thin (8% at Uber) so the feature must degrade gracefully (show wait/alternatives rather than empty results).

### 4.5 Ratings, reviews, verified badges
- Two-sided ratings after every ride (BlaBlaCar, Hitch "360° reviews"); badges for verified identity (Uber Aug 2025, 99, BlaBlaCar "Perfil Verificado") and for reliability (BlaBlaCar "Super Driver", held by 15% of drivers).
- Campus-specific badges are cheap and powerful: "e-mail @ufrj.br verificado", center/course (CT, CCS…), mutual friends/contacts, "X caronas concluídas", "0 no-shows".

### 4.6 Chat and WhatsApp
- Caronaê used an in-app per-ride group chat (driver + all riders) — also the channel for "estou saindo". 99's Aug 2026 offensive-message filter shows in-app chat needs moderation.
- Brazilian users live in WhatsApp; the pragmatic pattern is in-app chat for pre-match (no phone exposure) and a **`https://wa.me/55DDDNÚMERO?text=<url-encoded>`** deep link after a ride is confirmed, with a prefilled message ("Oi, sou X do UFRJway, confirmando a carona de hoje 18:10 no CT"). Phone number in E.164 without symbols; prefilled text is editable by the sender. [S94][S95]

### 4.7 Cost-splitting norms and a suggested-contribution calculator
- Norms observed: **R$7 Niterói–Fundão** informal; Waze tiers R$4 / R$10 / ≤R$25; BlaBlaCar ≈ R$0.15–0.25 per passenger-km on intercity routes with a hard cap and 4-passenger limit; Karos/Daily €1.50–8 per passenger.
- Inputs for a calculator: distance (km), fuel price (ANP Rio average **R$6.13/L in Feb 2026, R$6.56/L in Jul 2026** [S96][S97]; both secondary, state-level. Superseded 2026-11-13 by the ANP municipal weekly figure R$ 6,48/L for 01–07/11/2026, see `tech-and-transit-data.md` §1.7), consumption (default ~11 km/L), tolls on route (Ponte Rio–Niterói, Linha Amarela; Linha Vermelha is toll-free), number of seats filled. Example: 25 km / 11 km/L × R$6.56 ≈ **R$15 fuel** → with 3 riders ≈ **R$5 each**; add a wear/parking allowance if desired, but keep a visible **cap** (e.g., never above ~bus fare × 2) to preserve the non-commercial framing that BlaBlaCar and Waze rely on.
- Show the suggestion as "contribuição sugerida", editable by the driver within bounds; make "grátis" a first-class option (Caronaê culture).

### 4.8 No-show and cancellation policies
- BlaBlaCar: >24h full refund minus fee, <24h partial, driver-cancel refunds fee; BlaBlaCar Daily: full refund if cancelled before meeting time, 24h to dispute. Feevale: 22% of Brazilian carpoolers reported delays/cancellations as negative experiences.
- For a no-payment or off-app-payment app, enforce reliability with **reputation, not money**: visible late-cancel and no-show counters, automatic seat release on cancel, "confirm 1 hour before" ping, and temporary suspension after repeated no-shows.

### 4.9 Group rides / "bus-like" fixed routes
- Demand exists (Niterói gas-station convoys, Baixada), but keep it as **recurring shared rides with capped, non-profit contributions**; avoid selling per-seat "tickets" on published routes (Buser litigation). Vans/fretamento for students are a separate regulated product (EMTU-style rules in SP). [S71][S98]

### 4.10 Payment: Pix in-app vs off-app
- **Off-app Pix/cash** is the Brazilian carpool default (BlaBlaCar pays the driver directly in cash/Pix at drop-off; Caronaê had no money at all). In-app card capture (Waze, Google Pay only) added friction and was tied to a paid business model.
- Practical v1 pattern: show the suggested contribution, let the driver store a **Pix key/QR** in profile, and offer a "Pagar via Pix" button that copies the key or opens a Pix "copia e cola"; record "pago" for reputation. Move payment in-app only if the app takes a fee or needs escrow for cancellation policies.

---
