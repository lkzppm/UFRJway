# Landing Opinion Form: What the Answers Say

Round 1: 146 answers sent between 24 and 30 Nov 2026, read on 2026-11-30. Scope: the answers to the opinion form on the landing page (spec/10 §8), in aggregate and with no contact data. The changes proposed from it are in spec/11 §1, part 2: [01b-changes-from-landing-opinions.md](../11-roadmap-and-open-questions/01b-changes-from-landing-opinions.md). A later round adds numbered sections after §6 (never renumbered); the file then becomes a hub.

## 1. Method and limits

- **Source.** Table `landing_opinions` of the production project, every row (all form version 2), read with one `select` on 2026-11-30 at 22:19 BRT. The query returned the answer columns and three flags about the contact (left or not, e-mail or WhatsApp, whether the e-mail ends in `ufrj.br`). **No e-mail address or phone number was read.**
- **Comments.** The 44 free-text comments were read and coded by hand into themes; one comment can carry several, and the theme counts are approximate. They are paraphrased here and never quoted: the form promises to erase them after 12 months (spec/07 §5) and a quote in git would outlive that. Bairros appear only as clusters.
- **This is a convenience sample, not a survey of UFRJ.** 131 of the 146 answers came through tagged links: five tags name class or course groups and one names an existing carona group. 107 answers came on a single day (27 Nov). Of the 120 people who named a unit, 93 are from CT (77.5%); 124 are undergraduates (84.9%); 5 are faculty or staff. Nobody answered "não" and nobody chose "nenhum dos dois": people who do not care did not open the form. Read every percentage as "among interested people, mostly CT undergraduates, reachable through class groups".
- **The shared link opens at the form** (`…/?ref=<tag>#opiniao`), so a respondent lands on one sentence about the product, the form's intro ("carona só entre gente da UFRJ, dividindo a gasolina e o pedágio"), and may never scroll up to the rest of the page (it has no analytics to tell).
- One person can answer twice ("Responder de novo"); among the 86 answers with a contact no contact repeats. Intent is self-declared. For scale: Caronaê's 2016 survey found 70% would use a dedicated app (spec/01 §4).

## 2. Numbers

| Question | Answers (n = 146) |
|---|---|
| Would you use it? | com certeza 72 (49.3%) · provavelmente 61 (41.8%) · talvez 12 (8.2%) · acho que não 1 (0.7%) · não 0 |
| Take or offer? | pegaria 88 (60.3%) · os dois 36 (24.7%) · daria 22 (15.1%) · nenhum 0 |
| How do you get to UFRJ today? (any number) | ônibus/BRT 103 (70.5%) · carona 47 (32.2%) · carro próprio 45 (30.8%) · Uber/99/táxi 33 (22.6%) · metrô/trem 7 (4.8%) · moto 2 · outro 2 |
| Zone | Sul 54 (37.0%) · Norte 40 (27.4%) · Oeste 36 (24.7%) · Baixada 6 (4.1%) · Outro lugar 4 · Grande Niterói 2 (1.4%) · Centro 1 · blank 3 |
| Link with UFRJ | graduação 124 · pós 17 · docente 3 · técnico 2 |
| Unit | CT 93 · blank 26 · CCS 12 · CCMN 4 · FAU 4 · EQ 2 · EBA 2 · three others, 1 each |
| Contact for the beta notice | 86 (58.9%): e-mail 76, WhatsApp 73, both 63. 56 of the 76 e-mails are `ufrj.br` addresses |
| Comment | 44 (30.1%) |
| Link tag | five class groups 112 (44, 25, 16, 16, 11) · one carona group 18 · no tag 15 · one other 1 |
| Day (UTC) | 24 Nov 1 · 27 Nov 107 · 28 Nov 25 · 29 Nov 7 · 30 Nov 6 |

**What weighs most in a carona (up to three), by side of the car**

| Priority | All (146) | Pegaria (88) | Os dois (36) | Daria (22) |
|---|---|---|---|---|
| Horário que encaixa | 68.5% | 73.9% | 69.4% | 45.5% |
| Segurança | 43.2% | 42.0% | 58.3% | 22.7% |
| Ponto de encontro perto | 36.3% | 39.8% | 30.6% | 31.8% |
| Gastar menos | 31.5% | 30.7% | 16.7% | 59.1% |
| Pontualidade | 29.5% | 21.6% | 38.9% | 45.5% |
| Ser só gente da UFRJ | 28.1% | 22.7% | 33.3% | 40.9% |
| Conforto | 18.5% | 18.2% | 25.0% | 9.1% |
| Opção só mulheres | 13.0% | 17.0% | 8.3% | 4.5% |

**Offer and demand by zone.** "Offers with a car" counts who answered "daria" or "os dois" and also commutes by car today; 16 of the 36 "os dois" do not, so counting them as supply overstates it.

| Zone | Answers | Would take a carona (pegaria + os dois) | Offers with a car | Of those, left a contact |
|---|---|---|---|---|
| Sul | 54 | 45 | 17 | 8 |
| Norte | 40 | 32 | 12 | 5 |
| Oeste | 36 | 32 | 9 | 5 |
| Baixada | 6 | 6 | 0 | 0 |
| Grande Niterói | 2 | 2 | 1 | 1 |
| Centro, outro lugar, blank | 8 | 7 | 3 | 1 |
| **Total** | **146** | **124** | **42** | **20** |

**Bairro clusters** (78 people named one): Zona Sul through the tunnels (Copacabana 6, Laranjeiras 5, Flamengo 4, Botafogo 3, Ipanema 2, Leblon 2, Jardim Botânico 2) 24 · Linha Amarela (Jacarepaguá 9, Barra da Tijuca 5, Recreio 4) 18 · Tijuca 5 and Méier/Cachambi 5 · Campo Grande, Santa Cruz and Guaratiba 7 · Ilha do Governador 6. Thirteen others were named once or twice.

## 3. Findings

- **F1. Interest is strong among the people the team can reach.** 133 of 146 (91.1%) answered "com certeza" or "provavelmente", and 86 (58.9%) left a contact, 75% of those who answered "com certeza". The mean on the 1–5 scale stays between 4.1 and 4.8 across the three sides, the three large zones and every link tag with more than ten answers. Given §1, this confirms a first public (CT undergraduates); it does not measure UFRJ.
- **F2. What weighs most is a time that fits (68.5%), not spending less (31.5%, fourth).** Among people who would take a carona: time 73.9%, safety 42.0%, meeting point nearby 39.8%, cost 30.7%. The form asks nothing about days or times, so the top priority is the one we know least about.
- **F3. Drivers answer differently.** For "daria": spending less 59.1% and punctuality 45.5% lead, safety is 22.7%. Their comments ask for cancellation rules, a waiting list, the right to refuse a passenger and fewer taps. Drivers are the scarce side (spec/10 §2). With n = 22, read direction, not precise shares.
- **F4. Willingness to offer is not the bottleneck; cars per corridor are.** 42 of the 45 people who commute by car would offer a carona (93.3%). That is 42 cars for 124 people who would take one, 101 of whom do not commute by car. By zone the ratio goes from about 1 car per 2.6 riders (Sul, Norte) to 1 per 3.6 (Oeste) and none in the Baixada.
- **F5. The most repeated reason not to use it is an empty app.** About 13 of the 44 comments: few rides, few people, nothing for my region or my time (named: Recreio, the Avenida Brasil side of Zona Norte, Xerém). It is the failure in spec/03 §2 in the users' own words.
- **F6. Trust means knowing the other person is from UFRJ, and several people ask for things the app already does.** About 14 comments are about safety or identity: proof of the UFRJ link, verified drivers, ratings on both sides, seeing who offers and who asks, the driver choosing whom to take. The institutional gate, the driver review, mutual ratings, accept/decline and block are all in the MVP; these respondents apparently did not know (see §1, the link opens at the form). One request conflicts with rule 6: seeing the plate before acceptance.
- **F7. The competitor is the WhatsApp group, and a third of the sample is already in one.** 47 (32.2%) already get to UFRJ by carona and 18 answers came from one carona group. Their complaints are about the medium: the message is missed and the car is already full, watching the group all day is stressful, drivers do not say where they are going, nobody enforces rules, people cancel at the last minute. They ask for a notification when a carona appears, booking ahead, a waiting list, a structured listing (from, to, time, seats, value) and offering with one tap. About 8 comments.
- **F8. People want the value fixed, visible and explained.** About 6 comments: fixed, fair, a calculation they can see, close to the bus fare. One careful respondent reads "dividindo a gasolina e o pedágio" as an unpredictable value. The app already fixes the contribution when the ride is published (no RPC changes it afterwards; the effective amount can only fall as the car fills, spec/05 §3) and shows the breakdown, but the sentence people read describes a formula, not a number. Two requests collide with the product rules: a cancellation fee (spec/04 §4.6, no money penalties) and paying through the app (spec/05 §6.3).
- **F9. Ease is a condition, not a bonus.** About 13 comments: few steps, simple, fluid, better than the WhatsApp and Telegram options. One driver who answered "talvez" says he would drop it if arranging caronas takes work.
- **F10. Ride-hailing users are a distinct group.** 33 people (22.6%) use Uber, 99 or taxis, 19 of them in Zona Sul. They have the highest share of "com certeza" among the modes (54.5%) and care most about time (75.8%) and a meeting point nearby (60.6%).
- **F11. Corridors.** Zona Sul through the tunnels is the densest (most answers, most cars, most people already in carona groups and most ride-hailing users). Jacarepaguá and Ilha do Governador appear with 9 and 6 named answers and are not in the demand priorities of spec/09 §4 and spec/10 §2. Grande Niterói (2 answers) and the Baixada (6) are far below their shares in the Plano Diretor data (6.5% and 7%, spec/01 §4); that is more likely the sample than the demand.
- **F12. Channel.** A tagged link in a class group gives a one-day spike (107, 25, 7, 6 on consecutive days). A basic-cycle course group reaches across programmes (44 answers from 8 units). 20 of the 76 e-mails left (26.3%) are not `ufrj.br` addresses, 6 of 14 among graduate students: those people will meet the OTP gate with an address they may not use (spec/11 §2, OTP risk). Only 20 contacts belong to people who would offer a carona and commute by car, against the 50–100 drivers spec/10 §2 wants before launch.

## 4. A reading with the course's Kano categories

An interpretation, since the form was not a Kano questionnaire (`md/16_ESECI202302-0050-0200-Gestao-da-Qualidade.md`, slide 39):

- **Obrigatórios ou esperados** (absence causes dissatisfaction): everyone is verifiably from UFRJ, the driver is verified, the app is simple and does not stutter, the data is safe. People mention them as reasons to walk away, not as reasons to come.
- **Unidimensionais** (satisfaction grows with performance): a carona at my time, from my region, with a meeting point nearby, at a fair value. This is where the product competes with the WhatsApp group.
- **Atrativos** (nobody misses them, they delight): a notification when a carona appears, a waiting list, the calculation shown, meeting people from one's course.

## 5. What this round cannot answer

- Days and times, the top priority (F2).
- The size of the demand for women-only rides: 19 people chose it (15 of them would only take a carona), but the form does not ask gender, so there is no base to divide by.
- Units other than CT, faculty and staff (the passive-driver persona of spec/04 §2 has 5 answers), Grande Niterói and the Baixada.
- Willingness to pay the platform fee: not asked on purpose (spec/10 §7; price test in spec/11 Q14).
- Anything about people who are not interested.

## 6. Side finding: staging is behind production

`ufrjway-stg` stops at migration `20261113200002`; production also has the three opinion-form migrations (`20261124000001`, `20261124000002`, `20261125000001`). A change to the form cannot be rehearsed on staging until `supabase/deploy.sh stg` runs.

## Sources

- Table `landing_opinions`, production project, 146 rows read on 2026-11-30 (spec/07 §2, spec/13 §6). The live view of the same data is the admin site's page `/opinioes/` (`docs/admin-site.md`).
- The questions and the label of every answer: `apps/landing/src/data/opinion.ts` and `packages/shared/src/landingOpinion.ts`; the decisions behind the form: spec/10 §8.
- What exists in the app and the database today: `supabase/migrations`, `apps/mobile` and spec/13 at commit `e00f8f3` (develop, 2026-11-30).
- Course material (EEL873, Prof. Xexéo): `md/16_ESECI202302-0050-0200-Gestao-da-Qualidade.md`, slide 39 (Kano categories); `md/29_ESECI202302-0600-0100-Requisitos-de-Software.md`, slide 46 (questionnaire as an elicitation technique).
