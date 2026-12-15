# 12 — Why UFRJway and not (just) Caronaê

Sources: `research/ufrj-ecosystem.md` §5, `research/market-and-competitors.md` §2.4, `research/legal-safety-payments.md`, `research/tech-and-transit-data.md` §6. Facts about Caronaê's current relaunch are as of 2026-09-02 and partly unverified.

## 1. What Caronaê was (be fair to it)

- Fundo Verde 2014 winner; launched Apr 2016; DCC-IM extension project; CAS + SIGA login through a TIC partnership; 10 physical colour-coded hubs installed by the Prefeitura; zone/bairro classifieds with separate IDA/VOLTA; per-ride group chat; Facebook mutual friends for trust; explicitly **no money in-app** ("gratuito, sem movimentações financeiras").
- Native Android + Swift iOS apps, Laravel/PHP backend on AWS (Terraform), Postgres/Redis. GPL-3.0.
- >16k users, >70k rides, average occupancy 3.0. It proved demand and the zone→hub model.
- Went offline Mar 2020; stayed offline for **"falta de recursos para manutenção de servidor e contas nas lojas"**. Code archived Oct 2022. A DCC-IM relaunch has a R$49.9k Parque Tecnológico grant whose stated pilot is **companies in the Parque**, a new website repo (commits Dec 2025), and no public date.

Caronaê's domain insight (zones, hubs, ida/volta, campus-centric) is correct and UFRJway keeps it. The justification for a new product is everything else.

## 2. The differences that justify UFRJway

| Dimension | Caronaê (2016–2020) | UFRJway (spec) | Why it matters |
|---|---|---|---|
| **Survivability** | AWS + two native apps + PHP backend; needed money and a maintainer; died of hosting/store costs | Single TypeScript codebase (Expo + Supabase), free tiers, <US$50/month, OTA updates, hand-over kit and shared org accounts from day one (`06`, `11`) | The cause of death is designed away, not hoped away |
| **Existence dependency** | Could not run without TIC's internal SIGA endpoint (CAS + Elasticsearch lookup) | Works on day one with institutional e-mail OTP; CAS/SIGA/CAFe are an *upgrade tier*, not a prerequisite (`02`) | No partnership → no app was Caronaê's structural risk; UFRJway degrades gracefully |
| **Money** | Deliberately none; users negotiated in chat; the informal "carona paga" markets (Niterói R$5–7) stayed outside the app | Explicit, **capped** cost-sharing calculator, Pix copia-e-cola off-app, "paguei/recebi", **comprovante de rateio** for DETRO blitzes, yearly summary (`05` §3, §6) | Removes the awkward negotiation, keeps drivers on the legal side of Lei 13.640, and captures the paid-carona corridors Caronaê never served |
| **Safety** | Trust via Facebook mutual friends; no driver document check; no share-trip; no SOS; no women-only | CNH-e/CRLV-e/selfie review with Vio QR check, women-only rides and preference, share-trip link, SOS with campus security numbers, plate, phone, Pix key and chat closed until the seat is confirmed, report/block with SLA, code of conduct (`05` §5) | Campus context changed (Dec 2024 kidnapping attempt, Nov 2025 shooting) and Uber/99/BlaBlaCar made these features table stakes |
| **Matching** | Browse-and-filter feed by zone/bairro | Corridor scoring in PostGIS (bairro adjacency, optional pin with detour/monotonic check), recurring templates instantiated on the academic calendar, saved routes matched on publish with optional automatic requests, a waiting list on full rides, demand counts by corridor for drivers (`08`) | Recurring schedules are what every surviving commuter carpool uses; Caronaê's feed required re-posting |
| **Geography** | Fundão-centric zones; Praia Vermelha and Macaé added late | Intermunicipal corridors (Baixada, Niterói/SG, Caxias/Xerém) first-class with off-campus meeting points and toll-aware costs; PV/Centro/Caxias hubs in the seed (`09`) | >1/3 of students live outside the city; that is where the pain and the paid market are |
| **Transit context** | None | data.rio GTFS + live BRT feed, curated Intercampi timetables, "alternativa de ônibus" empty state (`09` §6) | A carona app that also tells you the next BRT is useful even when there is no ride |
| **Reliability** | Ride disappears when full; no no-show handling reported | Confirm-before-departure pings, auto seat release, visible no-show/late-cancel counters, semester suspension rules (`04` §4.6) | 22% of Brazilian carpoolers cite delays/cancellations as their main negative experience |
| **Compliance** | Pre-LGPD (2016); no published retention/deletion model | LGPD bases per feature, retention schedule, in-app deletion, encarregado, incident process, store UGC rules (`05` §4, §9) | LGPD (2020), STF platform-liability ruling (2025) and store policies did not exist or bind in 2016 |
| **Governance** | Extension project tied to one lab and one grant | Institutional home *and* an operating entity with succession; explicit partner map (PU, Fundo Verde, DCE/CAs, DCC-IM) (`10`, `11`) | Organizer turnover killed every other Brazilian campus carpool |
| **Relaunch focus** | Parque Tecnológico companies pilot (per grant description) | Students first, Fundão + intermunicipal corridors, semester-start launch | Different first audience; complementary rather than duplicate |

## 3. One-paragraph justification (for pitches)

> Caronaê proved that UFRJ students will carpool through an institution-gated app — 70,000 rides — and then died because a PHP backend on AWS and two native apps cost more than a student project could sustain, and because it could not exist without an internal UFRJ endpoint. UFRJway keeps Caronaê's proven design (zones, campus hubs, ida/volta) and rebuilds it for 2026: a single TypeScript codebase on free tiers that costs less than R$250 a month, an institutional-e-mail gate that works without any UFRJ integration, honest and legally capped cost-sharing via Pix instead of pretending money doesn't change hands, the safety toolkit users now expect (women-only, share-trip, SOS, verified drivers), recurring schedule matching for the corridors where the pain actually is (Baixada, Niterói, Caxias), and LGPD compliance from day one.

## 4. What Caronaê still has that UFRJway does not

- Institutional legitimacy (DCC-IM, Fundo Verde, TIC partnership) and a grant.
- The physical hubs and brand memory among staff and older students.
- CAS + SIGA verification, which is stronger than e-mail.

**Therefore:** the spec's recommendation (`02` §7) is to differentiate on product while opening a partnership conversation early. The best outcome is that UFRJway becomes the Caronaê relaunch's student-facing product, inheriting the hubs and the CAS path; the acceptable outcome is two complementary apps with shared hubs; the outcome to avoid is a duplicate-app war at launch week.
