> Spec › [11 — Roadmap, Risks and Open Questions](../11-roadmap-and-open-questions.md) › §1 Phases, part 2 of 2 · the start of §1 (phases 0–4, business-model pivot) is in [01a-phases.md](01a-phases.md)

### Changes proposed from the landing opinions (2026-11-30; B1, B2, B4, B5, B6 and B8 accepted 2026-12-02)

Evidence and method: [research/landing-opinions.md](../research/landing-opinions.md) (146 answers, a convenience sample dominated by CT undergraduates; F1–F12 are its findings). Priorities use MoSCoW as taught in the course (`md/11_ESECI202302-0015-0400-Valor-04-Valor-por-Priorizacao-v2.md`, slide 10: a Must has to exist for the product to be useful). This is a proposal: nothing here is decided until the owner signs off, and each accepted item is written into its own spec file before it is built (CLAUDE.md workflow rule 2).

**Owner's direction (2026-11-30, on reading this proposal).**
- *Trust (F6):* besides the landing copy (A2), attach academic data to the person through the account's e-mail (full name, DRE and the like) as a trust boost. Research and experiments: [research/ufrj-ecosystem.md](../research/ufrj-ecosystem.md) §7. Item B7.
  - *2026-12-02, after the owner's tests:* the e-mail does not give those data; the enrollment declaration issued in SIGA does (name, course, shift, campus, DRE, active enrollment), and it can be the requirement for the verified badge. The DRE is read from the declaration, never typed.
- *Value (F8):* no new mechanism. Make the value clearer and easier to reach in the app, with a simple way to audit it, and perhaps show that in the video. Items B8 and C5.
- *2026-12-02, go-ahead for the app items:* build B1, B2, B4, B5, B6 and B8, plus two new directions. (1) **Saved routes**: "save the time and place of a ride to ask again in one click, or mark it to always ask automatically at certain times" (B1 grows into this: spec 04 §4.8, spec 08 §4, spec 13 §6.4–6.5). (2) **Seat confirmation gates every contact**: "do the most possible so nobody games the system by arranging things outside the app; show the contact of one to the other only after the ride is paid or confirmed" (spec 05 §6.5, spec 13 §6.3; the legal lines of rules 1 and 2 do not move and the fee stays off until Q11). B3 is a test bar, B7 waits for Q20–Q21; section C stays after the beta.

**A. Before the beta, no app release needed**

| # | Change | Why | Today | Priority | Touches |
|---|---|---|---|---|---|
| A1 | Opinion form v3: ask the days and time windows people go to and leave campus, an optional gender, and whether they have a car to come to campus. Then send tagged links to CCS, CCMN, Letras/CFCH/CCJE, graduate programmes, faculty and staff lists, and Niterói and Baixada groups | F2, research §5 | v2 asks none of the three; 77.5% of the units named are CT | Must | spec/10 §8, spec/07 `landing_opinions` and §5, spec/13 §6, `packages/shared/src/landingOpinion.ts`, a new migration, `docs/privacy-policy.pt-BR.md`, the admin opinion page |
| A2 | Say what already exists in the sentence shared links open on (the form's intro) and in the hero: only confirmed UFRJ e-mails get in; you see who it is before asking and the driver sees who asked before accepting; the contribution is a value in reais shown before you ask for the seat and it does not rise. New FAQ entries: cancellation and faltas, "posso recusar um passageiro?", what happens when a carona is full, when the plate appears | F6, F8 | The features are built; the intro says "dividindo a gasolina e o pedágio"; the FAQ has six entries and none of these | Must | `apps/landing/src/pages/index.astro`, onboarding strings in `packages/shared/src/i18n/pt-BR.ts`; spec/10 §7 stays as is |
| A3 | Open by corridor, offer side first: invite the contacts who would offer a carona before everyone else, corridor by corridor (Zona Sul through the tunnels, then Tijuca/Méier, then Linha Amarela), and set a minimum of recurring rides per corridor and time before riders are invited (Q18) | F4, F5, F11, F12 | spec/10 §2 takes its corridors from Caronaê's 2016 data and asks for 50–100 drivers; the list has 20 offer-side contacts with a car | Must | spec/10 §1–§2, spec/09 §4 |
| A4 | The beta notice asks people to create or test their `@ufrj.br` address before the beta opens | F12 | Not written | Should | beta notice text, spec/10 §4 |
| A5 | Bring staging level with production (`supabase/deploy.sh stg`) so form v3 is rehearsed there | research §6 | Staging is three migrations behind | Should | ops |

**B. In the app, for the beta**

| # | Change | Why | Today | Priority | Touches |
|---|---|---|---|---|---|
| B1 | "Avise-me": a push as soon as a ride or template that fits an active standing request is published, offered from the empty search and from a full ride. **Accepted 2026-12-02**, extended to saved routes with automatic requests (spec 04 §4.8, spec 13 §6.4–6.5) | F2, F7 | spec/08 §4 describes a nightly match; no matching job exists in `supabase/migrations` (standing requests are stored, listed to drivers and expired, nothing else) | Must | spec/08 §4, spec/13 §6, a migration (match on publish, insert into `notifications_outbox`), `apps/mobile` empty state and full ride |
| B2 | Reliability rules where the decision is made: the late-cancel and falta rules on the ride detail before "Pedir vaga" and next to accept/decline, where the passenger's counters already are; record that there is no cancellation fee and why (D1). **Accepted 2026-12-02** (spec 04 §4.4, §4.6) | F3, F8 | Counters, suspension and the T−60 confirmation exist; the rules live only in the code of conduct | Must | i18n strings, spec/04 §4.6 |
| B3 | Beta acceptance bar: the smoke flow (onboarding, publish, request, accept) run on a low-end Android phone and judged for fluidity before testers get the build | F9 | Smoke test listed in the conventions, no device bar | Must | test plan |
| B4 | Waiting list on a full ride: the request waits in order; when a seat is released the next person is offered it and the driver still accepts or declines. **Accepted 2026-12-02** (spec 13 §6.6) | F3, F7 | In neither the spec nor the code; a full ride answers `ride_full` | Should | spec/04 §3 and §4.6, spec/07 `ride_requests`, spec/13 §6 |
| B5 | One-tap repeat: "Publicar de novo" from a past ride and "Pedir de novo" from a past request. **Accepted 2026-12-02** (spec 04 §4.9) | F9 | Recurring templates and the remembered search exist; no repeat action | Should | `apps/mobile` rides tab, spec/04 §4.3–§4.4 |
| B6 | An empty search shows the demand already registered on that corridor and offers "Avise-me" in one tap; the drivers' demand board groups requests by corridor and time (spec/08 §5). **Accepted 2026-12-02**, counts only, with a floor kept in `app_config` (1 in the beta, Q23; spec 13 §6.7) | F5 | The board lists raw standing requests | Should | spec/08 §5, `apps/mobile` |
| B7 | "Matrícula verificada" badge from the SIGA enrollment declaration (research §7.2 P4, §7.3): the user issues the declaration (one button in SIGA) and sends the PDF; the app reads name, course, shift, campus, DRE and the active enrollment from it; a reviewer checks the code at gnosys; the badge expires with the academic period. The DRE is kept only as a hash, one verified account per student; the PDF is deleted after the check. The unit read from the e-mail address is shown without a badge. Google sign-in is only a faster login (the name is editable). The live CAS/SIGA lookup stays behind Q2 | F6; owner's direction | Only the "E-mail UFRJ verificado" badge; role and unit are self-declared; spec/02 §4 foresees the declaration as optional, reviewed by hand | Should; open: how the code is checked (Q20), what staff and faculty present (Q21), the owner's remaining tests (research §7.4) | spec/02 §4, spec/04 §4.1 and §5, spec/07 `profiles` and §5, spec/13, an Edge Function, the admin review queue, `docs/privacy-policy.pt-BR.md` |
| B8 | Audit the value in one tap: a "Ver a conta" action beside the contribution on the search card and the ride detail, opening the breakdown (distance, fuel, tolls, people in the car) before "Pedir vaga". **Accepted 2026-12-02** (spec 04 §4.4) | F8; owner's direction | The ride detail has a "Comprovante de rateio" link under the value; the search card shows the value only; neither says it answers "how was this calculated?" | Must | `apps/mobile` `RideCard` and ride detail, i18n strings |

**C. After the beta**

| # | Change | Why | Today | Priority | Touches |
|---|---|---|---|---|---|
| C1 | A ride link for class and carona groups: the driver publishes in the app and posts a link showing what the listing shows; asking for the seat needs the app | F7; spec/10 §4 "publique aqui e no app" | Only the safety trip-share link exists | Should | spec/04 §3 (v1.1), spec/13 |
| C2 | Saved places (Casa, Estágio) in the address search | Two comments: people who alternate between two bairros or leave campus for an internship | The last search is remembered | Could | `apps/mobile` |
| C3 | Search results on a map with the rides' meeting points, static, no live location | One comment; "ponto de encontro perto" 36.3% | Maps only in the pickers | Could | spec/04 §4.4 |
| C4 | Admin opinion page: a "commutes by car" filter, so the offer side is not inflated by "os dois" without a car | F4 | The page compares sides per zone | Could | `apps/admin` |
| C5 | Video, passageiro variant: show the tap that opens the conta, not only the sheet | Owner's direction ("talvez") | The beat "Comprovante de rateio" shows the sheet and says what counts | Could | `apps/video` timeline and narration |

**D. Asked for and not done (record the answer)**

| # | Request | Why not | Answer instead |
|---|---|---|---|
| D1 | A cancellation fee (one driver) | No funds are ever held: spec/04 §4.6, rule 1 | B2 and B4 |
| D2 | Paying the contribution through the app to guarantee the amount (one comment, neutral) | Rejected in spec/05 §6.3 | The value fixed on screen, the comprovante, the report category "cobrança acima do combinado" |
| D3 | The plate visible before acceptance (one comment) | Rule 6 | Model and colour are already public; A2 says when the plate appears |
| D4 | Admit people who work at Fundão without a UFRJ e-mail (one comment) | Rule 4 | Q16 |
