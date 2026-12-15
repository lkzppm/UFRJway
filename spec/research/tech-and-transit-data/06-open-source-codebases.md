> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §6. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Open source".

## 6. Open-source codebases worth studying

| Project | What | Stack | License | Status |
|---|---|---|---|---|
| **Caronaê (UFRJ)** — github.com/caronae | The previous UFRJ carpool app, "used by 15k+ UFRJ students". Repos: `caronae-backend` (Laravel/PHP 7, Postgres, Redis, JWT, admin dashboard, REST API for apps; 1,027 commits, **archived 9 Oct 2022**), `caronae-ios` (Swift), `caronae-android`, `caronae-ufrj-authentication` (PHP, SIGA→Caronaê adaptor that pulls name/course/photo/status and issues a token), `caronae-infra` (Terraform/AWS), `caronae-docker`, `caronae-site-novo` (JS, updated Dec 2025 — someone is reviving the site). | PHP/Laravel + native apps | **GPL-3.0** (backend, iOS, auth), GPL-2.0 (nginx image) | Discontinued; invaluable for domain model (hubs, zones, "going/leaving" rides, routine rides by weekday, ratings, in-app chat — from the app's public description; exact schema **unverified** in this session). GPL means you can't copy code into a closed app, but you can study it or fork under GPL. |
| **Mobicoop** — gitlab.com/mobicoop/mobicoop-platform-public (mirror github.com/Covivo/mobicoop) | French cooperative platform: carpooling, hitchhiking, solidarity transport, PT info; API + web client + mobile apps + admin + BI. 17k commits. | PHP (Symfony/API Platform per ecosystem docs — **unverified**), routing engine not confirmed | **AGPL-3.0** | Active; heavyweight, good reference for matching/geography services and an admin console. |
| **OpenRide** — github.com/adam-nelson/openride | 2026 "self-hostable ride-hailing/ride-booking MVP for regional operators": Expo SDK 56, Next.js 16, **Supabase Postgres + PostGIS, MapLibre GL, Valhalla**, Stripe Connect, Twilio. | TS | **Apache-2.0** | 4 stars, 20 commits — tiny, but a near-identical stack to the one recommended below; worth reading for the PostGIS + Valhalla wiring. |
| **Uni-Safar-APP** — github.com/waliullah-azhar/Uni-Safar-APP | "Secure student-to-student peer carpooling network for university students, React Native (Expo) + Supabase", OSM/Leaflet. | JS | **unverified** | Updated Jun 2026, 1 star. |
| **Caronei** — github.com/caiofov/Caronei | "Aplicativo de caronas para a UFC" (Universidade Federal do Ceará), React Native + Express. | JS | **unverified** | 2024, small. |
| **Carpoolr** — github.com/MohamedAly8/Carpoolr | Full-stack React Native ride sharing, recurring rides, "tour mode". | RN | **MIT** | 90 commits, 2 stars. |
| **Ridesharer** (anchetaWern) | Pusher tutorial app: RN + PHP + Elasticsearch geo-queries. | RN/PHP | unverified | Tutorial value only. |
| **openrides** (openridesph) | Community ride-hailing with bidding (PH). | — | unverified | Different model. |
| **ShareRide** (ahsan0608), **ridesharing-uber-lyft-app** (amitshekhariitbhu) | Uber-clone style Android apps. | Android | unverified | Not carpool. |
| **RJ-SMTR/mobilidade-rio-api**, **pygtfsrealtime** | City's GTFS API and GTFS-RT tooling. | Python | GPL-3.0 / AGPL-3.0 | For transit integration. |

Not found / defunct: "GoCarma" (no maintained repo found — **unverified**), "Liftshare" (commercial, closed), the SourceForge "OpenRide" (2010-era Java, dead), lcoenen/OpenRide (decentralised experiment, stale).

---
