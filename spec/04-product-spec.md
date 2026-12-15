# 04 — Product Specification

Working name: **UFRJway**. Sources: 01–03 plus `research/market-and-competitors.md` §4 and `research/legal-safety-payments.md` §5.

## 1. Product principles

1. **Cost-sharing between peers, never a ride service.** Drivers publish trips they are already making. Contributions are capped at real cost. Money never passes through the app. Vocabulary: carona, contribuição, rateio.
2. **Trust comes from the institution.** Verified `@ufrj.br` badge on every profile; course/unit self-declared; reputation from completed rides.
3. **Campus-centric.** One endpoint of every ride is a UFRJ campus hub. Matching is zone → neighbourhood → hub, with separate *ida* (to campus) and *volta* (from campus).
4. **Recurring by default.** A ride can be published once for a set of weekdays across the semester.
5. **Safety by design.** Women-only option, contacts and chat closed until the seat is confirmed, share-trip, SOS, report/block, well-lit hubs.
6. **Cheap to run, easy to hand over.** Free tiers, no background location, no in-app payments, documented ops.
7. **pt-BR first.** All UI text in Portuguese; informal "você"; UFRJ vocabulary (CT, CCMN, bandejão, Fundão).

## 2. Personas

| Persona | Situation | Needs |
|---|---|---|
| **Bia, 21, Engenharia (CT), lives in Tijuca, has a car** | Drives Mon/Wed/Fri, leaves 18:10, 3 empty seats, hates WhatsApp spam | Publish once, get reliable riders, small fuel help, no awkward money talk |
| **Caio, 19, Letras, lives in Nova Iguaçu** | 2.5 h by 479I bus each way, arrives exhausted, has passe livre so price is not the issue | Find a morning ride from a known point in Nova Iguaçu; know who the driver is |
| **Luana, 24, mestrado CCS, lives in Botafogo** | Leaves after 21h classes; buses irregular; wants women-only when possible | Filter women-only, share trip with sister, pickup at a lit hub |
| **Prof. Marcos, 45, COPPE, lives in Niterói** | Drives daily over the Ponte, would take students but doesn't want to organize | Passive offer: "Niterói ↔ Fundão, 08:00/18:30, 2 seats", accept requests with a tap |
| **Ana, DCE volunteer** | Runs the launch on campus | Admin panel: verify documents, handle reports, see metrics |

## 3. MVP scope (one semester to build, launch at semester start)

### Must have
- Sign-up with institutional e-mail OTP; profile (name, photo, self-declared role/unit, optional gender, optional WhatsApp number)
- Driver onboarding: car (model, colour, plate), CNH-e + CRLV-e + selfie upload → manual review → "Motorista verificado" badge
- Curated **hubs** (campus pickup points) and **zones/bairros** (see 09)
- **Publish ride** (single or recurring): direction, hub, zone+bairro (+ optional meeting point text), departure time ± window, seats, suggested contribution (auto-calculated, editable within cap, "grátis" allowed), women-only toggle, notes
- **Find ride**: browse by direction, zone/bairro, date/time; list sorted by match score; ride detail with driver profile
- **Request seat → driver accepts/declines** (two-sided consent); ride fills, auto-closes when full; a full ride keeps a **waiting list** in order (§4.4, decided 2026-12-02)
- **Ride chat** (driver + passengers with a confirmed seat), opened when the seat is confirmed, read-only 24 h after ride
- Ride-day flow: "confirmar presença" ping 60 min before, "estou no ponto", "saindo", "cheguei"; auto seat release on cancel
- Contribution display + "Pagar via Pix" (copia-e-cola from driver's key) + "paguei"/"recebi" marks; "comprovante de rateio"
- "Apoie o UFRJway" voluntary Pix tip on the ride-completed screen (no fee in MVP)
- Mutual ratings + short review after ride; badges (e-mail verificado, motorista verificado, N caronas, 0 faltas)
- Safety: share trip link, SOS (dial 190, record the location for ops, then open a WhatsApp/SMS message with the trip link and location to the trusted contact, which the user sends; 05 §5), emergency directory, report & block, code of conduct at signup
- **"Acompanhar ao vivo"** (decided by the owner 2026-12-06): the driver's position on a map during the carona, for the driver, the passengers with a confirmed seat and the trusted contact's share link; foreground only (§4.5)
- Push notifications (request, acceptance, reminders, chat)
- **Saved routes** ("trajetos salvos"): a passenger saves where and when they go, gets a push when a ride that fits is published ("Avise-me") and can let the app ask for the seat automatically; the home shows the next carona of each route with one "Pedir vaga" (§4.8, decided 2026-12-02)
- Demand by corridor: drivers see how many people saved routes per corridor and hour (counts only, from a floor kept in `app_config`: 1 in the beta), and an empty search shows the same count (§4.4, spec 08 §5)
- One-tap repeat: "Publicar de novo" and "Pedir de novo" (§4.9)
- Admin web: document review queue, reports queue, user suspension, hub management, basic metrics
- Account deletion in-app; privacy policy and terms in pt-BR

### Should have (v1.1)
- Transit fallback: "próximo BRT/ônibus/Intercampi" from the hub (09)
- WhatsApp hand-off button after acceptance (opt-in)
- Ride templates for the semester with holiday calendar awareness
- Referral link and semester leaderboard ("caronas concluídas por unidade")

### Later (v2+)
- CAS/SIGA verification (02 §3)
- Intercampus corridors as first-class (Fundão ↔ PV ↔ Centro) with Intercampi timetable comparison
- **Flat platform fee per confirmed seat** (separate Pix to UFRJway via PSP dynamic QR; driver still receives 100% of the contribution) — the end-state revenue model, 05 §6.2; requires CNPJ, PSP, lawyer review (11 Q11)
- Semester pass as an alternative to per-seat fees
- Praia Vermelha, Caxias, Macaé hubs activation
- Carpool parking perk with Prefeitura Universitária

### Explicitly out of scope
- On-demand hailing, driver dispatch, a live map of nearby drivers (the only live map is "Acompanhar ao vivo", the driver's position on a carona the viewer is already part of, §4.5)
- Background location tracking
- Percentage commission on contributions, wallets, escrow, split payments to driver sub-accounts (05 §6.3)
- Minors (<18)
- Non-UFRJ users (UFF/Niterói later via federation idea, not now)

## 4. User flows

### 4.1 Onboarding
1. Splash → "Entrar com e-mail da UFRJ" → e-mail field validated client-side for `*.ufrj.br` (server enforces). Below it, when enabled, "Entrar com Google" (2026-12-06, spec 13 §1): the system browser opens Google's account chooser; a UFRJ account (a unit's Google Workspace, or a Google account registered on a UFRJ address) signs in and continues at step 3, skipping the code; any other account comes back with "Essa conta Google não é de um e-mail da UFRJ…". Someone who already signed in by code lands on the same account.
2. OTP code screen; "Não recebeu? Verifique spam do e-mail pessoal; o @ufrj.br redireciona."; link "Criar meu @ufrj.br na Intranet".
3. Profile (if the profile cannot be read, a "Não deu pra carregar sua conta" screen with "Tentar de novo" and "Sair" replaces the form, so an existing account is never onboarded twice; QA A13, 2026-12-06): name, photo (optional at sign-up — decided 2026-09-14; the avatar shows the first initial until one is added from the profile; when provided, face visible), role (Graduação/Pós/Docente/Técnico), unit/centre (CT, CCMN, CCS, CFCH, CCJE, CLA, Macaé, Caxias…), gender (optional: Mulher/Homem/Não-binárie/Prefiro não dizer; changeable later in Perfil, where leaving "Mulher" first asks, then cancels the person's women-only rides that have not started and withdraws their requests on women-only rides, without counting; decided 2026-12-06, spec 13 §6 `set_gender`), age gate 18+ checkbox.
4. Code of conduct + terms + privacy acceptance (scroll-to-accept).
5. Choose: "Quero oferecer caronas" → driver onboarding; else → home.

### 4.2 Driver onboarding
- Car: model, colour, plate (masked as `ABC-••34` until the seat is confirmed, the same two characters SQL `mask_plate` hides), seats available.
- Documents: CNH-e (PDF/photo with QR), CRLV-e, selfie. Declarations: CNH valid, RCF insurance in force, car legally registered.
- Pix key (optional but recommended; masked until a passenger is accepted).
- Status "Em análise" → reviewer scans QR with Vio app (Senatran) → "Verificado" or "Reprovado" with reason. Images deleted after decision; store only hashed CNH number, category, expiry, plate.

### 4.3 Publish ride (driver)
One scrolling page modelled on Buscar (decided by the owner 2026-12-04; replaces the three-step wizard and its review step): the brand hero ("Tem vaga no carro, {nome}?"), the route card overlapping it, then Quando, Vagas e contribuição and Observações, and a sticky bar with the value per person and "Publicar carona". The page is the review; there is no separate preview step.
- Direction: **Ida (pra UFRJ)** or **Volta (da UFRJ)**; the two route rows trade places as on Buscar.
- Campus hub picker (default Fundão; list from 09).
- Other end: **address search like a ride-hailing app** (autocomplete, "usar minha localização") or a bairro from the list; the pick fills zone/bairro automatically (`resolve_place`), pre-fills the meeting point text and stores the pin (`meeting_point`). The row shows the bairro and the zone. The zone → bairro pickers stay hidden: they are the fallback, behind "Não achou? Escolher o bairro na lista", and open by themselves when a pick does not resolve to a bairro. (Decided 2026-09-06, replacing the zone-first flow; pickers hidden since 2026-12-04.)
- Ponto de encontro: one optional inline row in the route card, with a one-line hint.
- Shortcuts: the driver's last ride sits in the hero as a row with a repeat icon button on the right (a `repeat` glyph, read as "Repetir a última carona" by screen readers; icon instead of the "Repetir" text pill since the owner's 2026-12-08 review). The row opens that ride's details; only the repeat icon fills the page from it (§4.9; decided by the owner 2026-12-04); a filled page says where it came from and offers "Começar do zero". While no route is picked, the demand board (08 §5) sits under the card.
- When: three day chips (Hoje, Amanhã, "Outro dia") + time + tolerance; or **recorrente** ("Repetir toda semana"): weekdays chips (Seg…Sex) + end date (default end of semester); flipping the switch cross-fades these fields and the content below slides to its new place instead of jumping (decided by the owner 2026-12-06; design-system §5). Dates and times are picked, never typed (decided by the owner 2026-12-04): "Outro dia" and the end date open a calendar sheet (one tap on a day; the single ride's calendar stops 60 days ahead, the `publish_ride` limit, the end date's 365 days ahead, the `publish_template` limit), and the time opens a time sheet (hour and minutes in 5-minute steps, then "Usar 07:20").
- Seats (1–4). Women-only toggle (visible only if driver's gender = Mulher).
- Contribution: computed suggestion (05 §3) shown as "Sugerido R$ X por pessoa (custo estimado R$ Y ÷ Z)"; editable slider 0…cap; "Grátis". The distance and tolls behind it fold into one line ("≈ 12,4 km · sem pedágio · Ajustar") that opens by itself when the distance is missing or invalid. The distance is prefilled from the server's bound for this campus point, bairro and pin (05 §3.1) and can only go down from it; tolls are chips of the official table. Without a fuel price (reference data not loaded) the page shows a retry and does not publish. Each passenger pays what is owed when more are accepted (05 §3.0), shown on the ride and in the Pix code. (2026-12-06, QA C2, C4, A9, M17.)
- Recurring rides: the page lists the driver's active ones ("Suas caronas recorrentes") with "Encerrar" (13 §6 `end_template`): no new dates; the next rides with no accepted passenger are cancelled without counting as the driver's cancellations; those with a passenger stay. To change one, end it and publish again. At most 4 rides a day and 6 recurring rides per driver (13 §7). (2026-12-06, QA A8, A7.)
- Notes (bagagem, mochila, silêncio, música…): one "Adicionar observações" line until asked for.
- Publish: a refused publish gives an error haptic, scrolls to the first block with an error and shows the error there. Route geometry is computed once server-side (hub ↔ bairro centroid or pin) for matching.

### 4.4 Find ride (passenger)
- Home shows two tabs: **Ida** / **Volta**. The search shell has two smart fields: the **UFRJ end** is a campus/hub picker ("Qualquer ponto do Fundão", "CT — Bloco A", "Praia Vermelha · Portão principal"…) and the **other end** is an address search (autocomplete + current location) with the bairro list as fallback. Both pickers show a **map** (MapLibre + OpenFreeMap): the campus sheet plots the hubs of the selected campus and the address sheet ends in an Uber-style "confirm the pin" step where dragging the map adjusts the point (reverse geocoded). Hubs without coordinates are listed without a marker. The chosen place is remembered. Filters: date (default today/tomorrow), time window, women-only, verified driver only. (Decided 2026-09-06.)
- Day: the same three chips as Oferecer carona (Hoje, Amanhã, "Outro dia" with the calendar sheet, up to 60 days ahead, since no ride can be published later than that; decided by the owner 2026-12-04). "Hoje" and "Amanhã" follow the clock: they roll over at midnight and when the app comes back to the foreground, and a picked day that has passed becomes today (2026-12-06, QA A12). The search has no time field: a departure window only arrives with "Pedir de novo" or a saved route and shows as a chip that clears it.
- Results are paged 20 at a time; the next page loads when the list reaches its end, so no ride of the day is out of reach. A ride drops out once it departs (requests close then), and rides of blocked people or of drivers whose account is suspended, banned or deleted never show (2026-12-06, QA M6, A4, A5).
- Results: card with driver photo, first name + unit badge, hub, meeting point, time, seats left, contribution with a **"Ver a conta"** link beside it, badges, rating, "recorrente Seg/Qua/Sex". Full rides appear at the end, marked "Lotada", with "Entrar na lista de espera".
- Ride screen (2026-12-06, QA M3, M5): pull to refresh, and it refreshes by itself every 20 s while it is open and when the app comes back to the foreground; "Pedir vaga" appears only once the passenger's own request is known (never while it loads or after that read failed, which shows "Tentar de novo"), and again after a request was cancelled or declined; a network error says so with "Tentar de novo", "Carona não encontrada" only when the ride really does not exist or is not visible. Tapping a push opens the screen it is about.
- Detail → "Pedir vaga" with optional message → status "Aguardando". Driver gets push; accepts → the seat is confirmed (with the platform fee on, once it is paid) → chat opens, full name, plate and (if opted) WhatsApp and Pix key revealed. Before that both sides see only the public profile. The optional message cannot carry a phone, e-mail, @, link or Pix key; the field says so and the app blocks it before sending (spec 13 §6.3).
- **"Ver a conta"** (roadmap B8): beside the contribution on the search card and on the ride detail, before "Pedir vaga". It opens the breakdown already used by the comprovante (distance, fuel price and consumption, tolls, people sharing, cap) in one tap, answering "como foi calculado?". The card fetches the ride row on tap; no new contract.
- **Rules where the decision is made** (roadmap B2): above "Pedir vaga", one short block: free cancellation up to 2 h before; later it counts as "cancelamento tardio"; not showing up counts as "falta"; 3 faltas suspend the account; there is no fee for cancelling. The driver sees the same rules next to accept/decline, with the passenger's counters that are already shown there.
- **Full ride** (roadmap B4): "Entrar na lista de espera" puts the request in the ride's queue ("Você é o 2º da lista"). When a seat is released, the first in the list is sent to the driver automatically and told ("Abriu uma vaga!"); the driver accepts or declines as usual. Leaving the list never counts. Beside it, "Avise-me" opens the saved-route form prefilled from the ride.
- Empty state: "N pessoas pediram este trajeto neste horário" when the count reaches the floor (spec 08 §5; 1 in the beta), and **"Avise-me"**, which saves the route in one tap from the search filters (push on, automatic request off; weekdays Monday to Friday, or only that day on a weekend; the search's time window, else the whole day) with "Desfazer" in the toast; show transit fallback (v1.1). The full form is not repeated here: it is the "Salvar este trajeto" button on the hero (next item).
- **Saved routes on the hero** (owner 2026-12-04): two icon buttons on the trailing side of the greeting's last line, right above the corner of the search card, so both stay within reach however many results the search returns. **"Salvar este trajeto"** (one bookmark) opens the saved-route form prefilled from the search filters (§4.8); **"Trajetos salvos"** (stacked bookmarks) opens the list. Both are always there, with or without results and with or without saved routes; the rail keeps its "Ver todos". They show no text, so each carries its name for screen readers.
- After a request is sent: "Salvar este trajeto" (prefilled from the search, not from the ride).

### 4.5 Ride day
- T−60 min: push to all "Confirmar presença?" (passenger) / "Confirmar saída?" (driver). Unconfirmed passengers by T−15 are auto-released (counts as late-cancel after the second time). Built 2026-12-06 (QA audit L1, spec 13 §6 `ride_day_presence`): the job runs every 5 min; it releases only someone who was asked at least 30 min before departure, so a late acceptance is never released by it; "after the second time" is read as the third and later releases of a semester.
- Driver taps "Saindo" (accepted from 1 h before the departure time; "Concluída" from the departure time on; decided 2026-12-06, QA audit A2) → passengers notified; "Cheguei no ponto" → pings. Requests still pending at that moment are declined and each requester gets the usual "Pedido não aceito" push; the "Saindo" confirmation tells the driver how many (same on completion, manual or automatic). (Decided 2026-11-13, spec 13 §6.)
- Passenger "Compartilhar viagem" → public link (driver first name, car, plate, hub, ETA) to a contact via share sheet; the link is an https page of the site (`/viagem`), so it opens in any browser and is tappable in WhatsApp, and an expired or unknown link says "Link expirado ou inválido" (2026-12-06, QA M9); SOS button always visible during ride. While the carona is in the live-tracking window the page also shows the car's latest position ("Acompanhar ao vivo" below).
- **"Acompanhar ao vivo"** (decided by the owner 2026-12-06; spec 13 §6 `share_ride_location`): from 30 min before departure while the carona is open or full, and while it is in progress, the ride screen has one "Acompanhar ao vivo" entry for the driver and for passengers with a confirmed seat (13 §6.3). It opens a full-screen navigation-style map (layout revised by the owner 2026-12-06): the UFRJway mascot as a small 3D vehicle (the logo's helmet on wheels, decided by the owner 2026-12-06) that glides along the route, the route still ahead, the target pin (the meeting point before the carona starts, the destination once it is in progress), the minutes left, the arrival time and the distance, and for the driver the next turn. The panel also says who is on the carona (owner, 2026-12-08): a passenger sees the driver (photo, first name + initial, rating as a driver and caronas concluídas), the plate and the car's model and colour, and the first names and photos of the other passengers with a confirmed seat (`ride_companions`, spec 13 §6; nobody in a block with the viewer is listed); the driver sees the confirmed passengers; one row opens the ride chat and, when the driver shares a number, the driver's WhatsApp. Route, ETA and turn instructions come from the routing provider through the `live_route` Edge Function (spec 13 §6). The view opens in 3D (tilted, following the car, buildings) for the driver in both phases and for everyone once the carona is in progress, and in 2D (north up, car and target in frame) for a passenger before it starts; a 2D/3D toggle switches it, and a drag stops the camera following until "Centralizar". The map opens on the whole stretch (the car, the route ahead and the target) and, in 3D, then descends to the car; it is not shown before it is framed (owner, 2026-12-08). The map credits sit behind an "i" button on the map (owner, 2026-12-06), not as a line in the panel. While a carona the person drives or has a confirmed seat on has its live map open, a card on top of Buscar and Oferecer (one `navigate` glyph on the left, "Carona em andamento" / "Você está dirigindo agora" / "Sua carona sai às 14:30", the route and a chevron; no mascot and no "Ao vivo" ring; the whole card is the button, owner 2026-12-08) opens the map in one tap, so leaving the map never strands the person (owner, 2026-12-06); on Oferecer it takes the place of "Repetir". The viewer's own dot is drawn on the device and never sent. There is no "Atualizada há" chip: after 60 s without an update the mascot fades and the panel says the driver may have closed the app.
  - Only the driver's position is shared; passengers never send theirs in this version.
  - Foreground only (CLAUDE.md rule 5): the driver's app sends while it is open on the ride screen or the live map, at most every 10 s or 25 m (the server ignores anything closer than 4 s to the last point), and stops when the app goes to the background or the screen closes. On the driver's own live map the device also reads the GPS once a second for the navigation; that reading stays on the phone, only the throttled point is sent. Never the "Sempre" permission.
  - On by default for the driver inside the window, with a banner "Sua posição aparece para os passageiros enquanto o app estiver aberto" and a stop/resume control; stopping deletes the stored point.
  - The trusted contact's share link shows the same point (polled, no login) while the link is valid and the carona is in the window.
  - Only the latest point is kept, overwritten on each update, deleted when the carona is completed or cancelled, when the driver stops, and after 2 h at most; there is no trail or history (07 §5).
- Driver taps "Concluída" (or auto at T+3 h). Rating prompts to both sides. Contribution screen with Pix copia-e-cola.

### 4.6 Cancellation and reliability
- Passenger cancel ≥2 h before: free. <2 h: "cancelamento tardio" counter. No confirmation + no show: "falta" counter. The driver can mark a falta during the ride, once the departure tolerance has passed (2026-12-06), and up to 24 h after it is completed; a ride nobody rode does not count in anyone's "caronas"; "Recebi" (contribution received) stays available with no limit, since the Pix often arrives later. (Decided 2026-11-13, spec 13 §6.)
- Driver cancel: passengers notified, counter; ≥3 in a semester → temporary suspension of publishing. Only a cancellation that leaves someone without an accepted seat counts (decided by default 2026-12-06, QA audit M15; the owner may override).
- **The driver does not show up** (decided 2026-12-03, spec 13 §6 `report_driver_no_show`). A passenger with an accepted seat taps "O motorista não apareceu" on the ride. It is offered once the departure tolerance (`window_min`) has passed, or as soon as the driver has left or closed the ride, and until 24 h after the ride is completed.
  - The driver is notified. The ride counts once in the driver's "faltas como motorista", however many of its passengers report it; two such rides in a semester suspend publishing for 14 days.
  - The driver can answer with "Contestar" within 24 h of the report. The contest files a report (48 h SLA, 05 §5) and a moderator corrects the counters; the contest alone changes nothing.
  - Between the two sides of a reported no-show there is no "Marcar falta", no rating and nothing to pay, and the passenger is not counted as having ridden.
  - If a charge with payout is ever adopted (05 §6.6, not adopted), a reported request is not paid out to the driver.
- Counters for the current semester are shown on the metrics page, not as a list on the profile (decided 2026-12-04 by the owner): Perfil → tap a rating or the caronas tile opens "Suas métricas" on the driver or passenger side. Each counter with a limit reads against it ("1 de 3"), with these rules in plain words; auto-suspension after 3 faltas; appeal via report channel.
- No money penalties, and no cancellation fee: the app never holds funds (the contribution goes passenger→driver by Pix outside the app, rule 1), so there is nothing to withhold, and a fee would make the platform take money for the ride. Reliability comes from the counters, the suspension and the waiting list that fills a released seat (roadmap D1, decided 2026-12-02).
- Waiting list: leaving it or cancelling a request the driver has not accepted never counts.
- Automatic requests (§4.8): cancelling before the driver accepts never counts; after acceptance there are 30 minutes to cancel without it counting as late; then the normal rules. Three cancelled automatic requests on a route switch its automatic requests off, with a push.
- The rules are shown where the decision is made: ride detail before "Pedir vaga", the request card of the driver next to accept/decline, the confirmation of "Cancelar pedido".

### 4.7 Reports and moderation
- Report from profile, ride, or chat message; categories (assédio, direção perigosa, não apareceu, cobrança acima do combinado, outro); free text; attach chat context automatically.
- Admin queue with SLA 48 h; actions: warn, suspend, ban; user notified with due process text.
- Block: hides each other's rides and messages permanently. An accepted seat between the two on a ride that has not started is cancelled, without counting against either, and the other side is told without the reason (decided 2026-12-06, QA audit A4; spec 13 §6 `block_user`).

### 4.8 Saved routes and automatic requests (decided 2026-12-02)
"Quero salvar o horário e o lugar de uma carona pra pedir de novo num clique, ou marcar pra pedir sempre automaticamente em certos horários." (owner)
- A saved route has: a name (optional, "Casa → Fundão"), an icon (optional, added 2026-12-03 by the owner: casa, faculdade, trabalho ou estágio, laboratório, academia, pessoas, coração, estrela; without one the card shows faculdade on an ida and casa on a volta), Ida/Volta, the campus hub, the other end (address search with pin, or zone/bairro), weekdays, a time window, "prefiro motorista mulher", and two switches: **"Me avise"** (on by default: push when a ride that fits is published) and **"Pedir vaga automaticamente"** (off by default). With the second on, an optional "contribuição máxima" and a window of at most 2 h.
- Where it is created: the "Trajetos salvos" screen (opened from the profile and from the "Trajetos salvos" icon button on Buscar's hero, §4.4; by the owner's decisions of 2026-12-04 the row left "Minhas caronas", and the row that replaced it under the results on Buscar became the hero button, because it sank under a long list of results); the "Salvar este trajeto" icon button on Buscar's hero; "Avise-me" on an empty search; "Avise-me" on a full ride; "Salvar este trajeto" after a request; "Salvar como trajeto" from "Pedir de novo". Each opens the same form, prefilled, except "Avise-me" on an empty search, which saves in one tap with undo (§4.4); an automatic request is never switched on without the form.
- Home: for each active route, the next carona that fits with one "Pedir vaga" (or its status when already requested).
- Automatic request: when a ride that fits is published, leaves in 2 h or more, costs no more than the ceiling, and the passenger has no other request that day in that direction, the app asks for the seat. The passenger gets "Pedimos uma vaga pra você" and can cancel in one tap; the driver sees "pedido automático" and accepts or declines. Never on the passenger's own ride, never with a blocked person, never against the women-only rule, never while suspended, at most one a day per route.
- States: Ativo, Pausado (one switch; stops pushes and automatic requests), Expirado. A route lasts 60 days from its last use or edit; 7 days before it ends a push offers "Renovar"; an expired route stays in the list for 90 days with "Renovar". Limits: 10 routes, 3 with automatic requests.
- Privacy: the route, its address and pin (rounded to about 110 m) are seen only by its owner. Drivers see counts by corridor (spec 08 §5).

### 4.9 One-tap repeat (decided 2026-12-02, roadmap B5)
- **"Publicar de novo"** on a past ride of the driver: opens the publish form filled with the same direction, hub, other end (bairro, meeting point text and pin), time, seats, women-only, notes and contribution (re-capped with today's fuel price), on the next date with the same weekday. The driver changes what they want and publishes. A ride from a recurring template offers the same, plus a link to the template.
- **"Pedir de novo"** on a past request of the passenger: runs the search with the same direction, campus, bairro and a ±45 min window on the next date with the same weekday, and offers "Salvar como trajeto" (form prefilled with that weekday and a ±30 min window).
- Both use data the app already reads (spec 13 §6.2; `rides.meeting_point_lat/lng` were added for the pin).
- In "Minhas caronas", switching between "Como passageiro" and "Como motorista" cross-fades the content of the tab instead of cutting to it (owner 2026-12-04; design-system §5).
- In "Minhas caronas" the repeats are the action bar at the bottom of the history card itself ("Pedir de novo" and "Salvar trajeto" side by side for a passenger, "Publicar de novo" for a driver), not buttons under it (decided by the owner 2026-12-04).

### 4.10 Public profile of another person (decided by the owner 2026-12-08)
- Tapping a person's photo opens their public profile (`app/user/[id].tsx`): the driver on a ride card in the search results and on the ride screen, each passenger on the driver's ride screen and on a request card, the sender's photo in the ride chat, and the driver on the live panel. The person's own photo opens nothing new (their profile is the Perfil tab).
- It shows only what is already public (`profiles_public`, spec 13 §5, plus the car in `vehicles_public`): photo, first name + initial, role and unit, the badges ("E-mail UFRJ verificado", "Motorista verificado"), since when the person is on UFRJway (month and year), caronas concluídas, the rating as a driver and as a passenger (each from 3 ratings, with the count), the semester's reliability counters (faltas and cancelamentos tardios; for someone who drives also caronas canceladas and faltas como motorista) and, for a verified driver, the car's model and colour.
- It never shows the last name, gender, e-mail, WhatsApp, plate, Pix key, the text or the author of a rating (QA audit L9), or the person's rides. Contacts stay on the ride screen, behind the confirmed seat (13 §6.3).
- Actions: "Bloquear" / "Desbloquear" (§4.7) and, when the profile was opened from a carona, "Denunciar" (the report form of that carona). Whoever blocked sees the profile with a line saying so and "Desbloquear"; the blocked side, and anyone opening a deleted account, sees "Perfil indisponível".
- Nothing new is stored and no new data is exposed: the screen reads views every signed-in person can already read.

## 5. Feature requirements (condensed)

| Feature | Requirement | Notes |
|---|---|---|
| Auth | OTP e-mail; domain allowlist server-side; session refresh; account deletion | 02 §2, 06 |
| Profile | Photo required; first name + initial shown publicly; full name to counterparts with a confirmed seat only (13 §6.3) | LGPD minimization |
| Hubs/zones | Seeded from 09; admin-editable; each hub has name, campus, description, lat/lng, "iluminado", photo | |
| Ride | Single/recurring; status: aberta, cheia, em_andamento, concluída, cancelada | 07 |
| Matching | Corridor score; women-only hard filter; verified-driver filter | 08 |
| Chat | Per-ride thread for the driver and passengers with a confirmed seat; text only in MVP; profanity/threat filter list; retained 90 days | Supabase Realtime, 13 §6.3 |
| Contact gate | Full name, plate, WhatsApp, Pix key and chat open only on a confirmed seat (accepted, and the platform fee paid when it is on); text shown before that (request message, ride notes and meeting point, names, car) rejects phones, e-mails, @, links and Pix keys | 05 §6.5, 13 §6.3 |
| Saved routes | Up to 10 per person, 3 automatic; notify on publish; automatic requests; next carona per route on the home; 60-day life with renewal | §4.8, 08 §4, 13 §6.4–6.5 |
| Waiting list | Ordered queue on a full ride; next in line offered a released seat; driver decides; leaving is free | §4.4, 13 §6.6 |
| Demand | Counts by corridor and hour, floor in `app_config` (1 in the beta); empty search and drivers' board | 08 §5, 13 §6.7 |
| Contribution | Formula with cap; comprovante PDF/screen; Pix copia-e-cola generated client-side (static BR Code) | 05 §3, §6.1 |
| Platform fee (later) | Flat fee per confirmed seat, separate PSP Pix charge with txid + webhook; seat "confirmada" on payment; waived for grátis rides; feature-flagged via `app_config.fee_enabled` | 05 §6.2, 07 `fee_charges` |
| Ratings | 1–5 + optional text. **Two ratings per person, by role** (decided 2026-12-03 by the owner): as a driver (what passengers gave them) and as a passenger (what drivers gave them), never mixed, because they measure different things and a passenger chooses a ride by how the person drives. Each is shown as an aggregate after ≥3 ratings in that role; under that the screens say "Novo como motorista" / "novo como passageiro" instead of hiding the line. Where each appears: the driver rating on ride cards, the search and the ride screen; the passenger rating on the request the driver receives; both on the person's own profile, where each opens the metrics page of its role (§4.6; 2026-12-04: average, count and "2 de 3 avaliações" under the minimum, never single ratings, comments, who rated or a per-star split). The role comes from the ride that was rated, so nothing new is asked on the rating screen | 13 §5, §6 |
| Safety | Share link (expires 6 h after ride), SOS, directory, report/block, code of conduct | 05 §5 |
| Live tracking | "Acompanhar ao vivo": the driver's latest position on a map, from 30 min before departure to the end of the carona; driver, confirmed passengers and the share link only; foreground only; latest point only, deleted at the end, on stop and after 2 h | §4.5, 05 §5, 13 §6 (2026-12-06) |
| Notifications | Expo Push; categories user-controllable; no route pushes 22:00–07:00 | 13 §6.8 |
| Admin | Internal admin site `apps/admin` behind Cloudflare Access (06 §2), Supabase Studio until the queues are built; RBAC role `admin` | |
| Analytics | PostHog events: signup, ride_published, request_sent, request_accepted, ride_completed, rating_given, report_filed; since 2026-12-02 route_saved, route_auto_toggled, waitlist_joined, repeat_tapped, view_breakdown_tapped, contact_text_rejected (`{field, kind}`, never the text) | 10 §6 |
| Accessibility | Font scaling, contrast, screen-reader labels; pt-BR strings in a single i18n file | |
| Offline | Read cached rides; queue actions | nice-to-have |

## 6. Copy and tone

- Friendly, short, campus vocabulary. "Bora de carona?" "Sua carona do CT pra Tijuca tá confirmada."
- Money copy is always "contribuição pros custos", "rateio sugerido", never "preço da corrida".
- Safety copy is calm and practical, never alarmist; always show the emergency directory one tap away.
