> Research › [Market & Product Research — UFRJ-only Carpooling App](../market-and-competitors.md) › §2. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: the `[Sn]` markers resolve in [sources.md](sources.md).

## 2. Carpooling apps in Brazil

### 2.1 BlaBlaCar Brasil (intercity)
- **Scale (2025)**: 22.7M trips in Brazil (+24% YoY), bus tickets +63%, carpools +19%; 22M user accounts; 4,600+ cities (84% of territory); India overtook Brazil as largest market in Oct 2025. **"Só para elas" (women-only) rides grew 129%**; 15% of drivers hold the "Super Driver" badge. [S37][S38]
- **Cost-sharing rules**: app recommends a price from route/estimated costs; driver may adjust within bounds; a **hard cap prevents profit**; **max 4 passengers** per trip to block commercial use. Example: SP–Campinas (100 km) R$15–25/seat; BH–Rio (450 km) R$60–90. [S39][S40]
- **Payment**: passenger pays the **service fee online** (card, **Pix**, Apple/Google Pay); the ride contribution is paid **directly to the driver in cash or Pix, at the latest at drop-off**; drivers may not demand payment before the trip. [S41]
- **Trust**: identity/phone/email confirmation, verified-profile badge, mutual ratings, "BlaBlaBla" chattiness level, pets flag, women-only filter (only women can book those rides). [S42][S43]
- **Cancellation**: passenger cancels >24h → full refund minus fee; <24h → partial; driver cancels → fee reused within 24h or refunded in 5 business days. [S44]
- **BlaBlaCar Daily** (home–work/campus commuting) exists only in France and neighbors — **not in Brazil**. [S45]

### 2.2 Bynd (corporate carpooling)
- B2B platform; automatic match with **max 10-minute detour**, calendar-based scheduled rides; ~37k users, 17 companies, 150k rides at the time of its funding round; clients include Bradesco, Sanofi, Sicredi. **Acquired 100% by Deskbee (Sept 2025)**, rebranded "BeeBynd" inside a hybrid-work workplace platform; Bynd expected to be ~10% of Deskbee revenue. Founders were USP economics alumni, but **no university program was found [unverified]**. [S46][S47][S48]

### 2.3 Waze Carpool (2018–2022)
- Brazil was the **first country with a nationwide launch (Aug 2018)**. Pricing tiers: **R$4 (≤5 km), R$10 (5–40 km), rising to a R$25 cap**; no service fee; **max 2 rides/day per driver** (to keep it non-commercial); planned rides by route/day/time; filters (same gender, coworkers, star rating), mutual social profiles, block/report; **payment only by card via Google Pay**; referral bonus R$15; first ride free. [S49][S50][S51]
- Traction: 2M rides in the first year in Brazil, 460% growth in H1 2019. [S52]
- **Shut down Sept 2022**: post-COVID, commuting fell below errand driving in Waze's mix, hybrid schedules made recurring matches unreliable. [S53][S54]

### 2.4 Caronaê (UFRJ) — the direct predecessor
- **Origin**: won 1st place in UFRJ Fundo Verde's "Soluções Sustentáveis" contest (2014); built by Poli/COPPE/FAU students; launched **4–13 Apr 2016**; became a DCC-IM extension project. [S30][S55][S56][S57]
- **Design** (the "tripod": app + physical hubs + culture change):
  - **Login via CPF + Intranet UFRJ password** (only active students/staff/faculty); optional Facebook link to show mutual friends.
  - **"Classificados de carona"**: driver posts *IDA* (origin neighborhood → destination hub) or *VOLTA* (hub → destination neighborhood), departure time, seats; riders filter by zone/neighborhood(s); per-ride **group chat** with driver and other riders; ride disappears when full; "Falaê" feedback channel.
  - **Zones** from Plano Diretor: Zona Norte, Zona Sul, Zona Oeste, Centro, Baixada, Grande Niterói — because "a ride to your zone, not necessarily your neighborhood, is often enough" to escape the island.
  - **10 physical, color-coded hubs** ("Pontos de Carona") between buildings and parking lots at CT, CCMN, Reitoria, CCS, EEFD and Letras; signs by zone so drivers passing by can see who is waiting for their direction.
  - **No money in-app**: "gratuito, sem movimentações financeiras"; any arrangement is between users. [S58]
- **Metrics**: 2 months after launch — **8,831 registered users, 497 drivers, 1,439 riders, 2,642 shared trips, ~65 trips/weekday, ~130 riders/day, avg occupancy 3.0** (vs 2.23 for informal carpoolers and 1.70 for all drivers). Lifetime: **>70,000 rides by Mar 2020 (~20k/yr)**; GitHub org states 15,000+ students served. Pre-launch survey (3,137 people): 65% of drivers already offered rides; 84% success rate when offering. [S30][S57][S59]
- **Death**: paused Mar 2020 (COVID) and then **"lack of resources to maintain server and app-store accounts"**. Backend (Laravel/PHP, GPL-3), iOS (Swift) and auth repos are archived/open source; a "caronae-site-novo" repo was updated Dec 2025; Parque Tecnológico da UFRJ lists a **R$49,880, 1-year relaunch** to extend to park companies. Status: **restructuring, no public relaunch date [unverified]**. [S57][S59][S60]

### 2.5 Other Brazilian university carpooling initiatives
| Initiative | University | Year | What it was | Outcome |
|---|---|---|---|---|
| **UniCaronas** (unicaronas.com.br) | Unicamp, PUCCAMP, FACAMP | 2007 | Student-built website | Cited as Brazil's first; dormant **[unverified]** [S61][S62] |
| **Zaznu** | Unicamp | 2014 | App with rewards for offering rides; 1,000+ users | No later trace **[unverified]** [S62] |
| **Daily Ride** | USP alumni | 2015 | Android beta; drivers "negotiate fuel split" | No later trace [S63] |
| **Wepool** | Fecaf (SP), planned corporate | 2018 | CPF login + registered college; free, ad-funded; 771 users; R$35k self-funded | Pilot only [S64] |
| **Carona Solidária UFPR** | UFPR | 2010–2012 | CA-led; pilot week with a tent "Ponto de Carona", uniformed monitors, stickers, route map; ~1,900 people reached; painted fixed points; web system never finished | Faded after strikes consumed organizers [S65] |
| **UnB Carona Solidária** | UnB | 2013 | Sustainability study/program | Referenced by Caronaê [S30] |
| **"Me leva"** | UFSC | — | Engineering students' app; a "Caronas-UFSC" Facebook group also exists | **[unverified]** [S61] |
| **RideUFF** | UFF (Niterói) | 2019 | TCC app: offer/search rides with preset dates, times, destinations | Academic prototype [S66] |
| **Wunder Carpool** | Rio de Janeiro (city-wide) | ~2018–2019 | Free carpool app (Manila-born); Rio was its only Brazilian city | Left Rio; Wunder pivoted to B2B SaaS (exit date **[unverified]**) [S67][S68] |
| "Carona Certa", "Ride Away", "Ride Share Brasil" | — | — | **No credible product found [unverified]** | — |

**Pattern**: every campus effort in Brazil was student-run, launched with energy, and died from (a) no funding for servers/app-store fees, (b) organizer turnover/graduation, (c) COVID, or (d) never shipping the software. Caronaê is the only one with meaningful scale, and its differentiators were institutional login, zone-based matching, physical hubs and institutional backing.

### 2.6 Brazilian research on barriers
- Feevale journal (2025, n=51, snowball sample — small): women's adoption is shaped by safety; **22% reported negative experiences (delays, cancellations)**; **86% asked for better safety and communication**; lack of women-only options was a concern; 64% value sustainability, mostly younger respondents. [S69]
- Brazilian users show **more trust in virtual communities (Facebook/WhatsApp groups) than in dedicated apps** — a warning that an app must import the social-proof of groups (mutual friends, course, center) rather than replace them cold. [S70]

### 2.7 Regulatory watch: "bus-like" group rides
Buser-style collaborative charter is under STF litigation (judgment suspended Nov 2025 and again Apr 2026; Nunes Marques allowed Buser in Paraná pending plenary). Selling individual seats on fixed routes with stops looks like regular transport to regulators. **A student app should frame group rides as private cost-sharing (no profit, capped contribution, no per-seat "tickets")** to stay on the BlaBlaCar side of the line. [S71][S72]

---
