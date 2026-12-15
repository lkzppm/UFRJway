# UFRJway — Technical research for the product spec

Date: 2026-09-02. Scope: ride-sharing / carpooling app exclusively for UFRJ students, institutional-email signup.
Items marked **unverified** could not be confirmed against a primary source during this session (web-search budget ran out near the end; the remaining items were checked by direct page fetch only).

---

## Sections

| § | Contents | File |
|---|---|---|
| 1 (1.1–1.5) | 1. Rio de Janeiro public-transport data: 1.1 data.rio / SMTR open data (municipal: SPPO buses, BRT, vans); 1.2 Jaé (municipal ticketing); 1.3 Trains, metro, ferries (state concessions — not in data.rio); 1.4 Fundão / Cidade Universitária specifics; 1.5 Traffic data (Linha Vermelha, Ponte Rio–Niterói) | [01a-rio-transit-open-data.md](tech-and-transit-data/01a-rio-transit-open-data.md) |
| 1 (1.6) | 1. Rio de Janeiro public-transport data (continued): 1.6 Pickup points: sources and OSM coordinates (researched 2026-11-13) | [01b-pickup-points.md](tech-and-transit-data/01b-pickup-points.md) |
| 1 (1.7) | 1. Rio de Janeiro public-transport data (continued): 1.7 Tolls and fuel price (researched 2026-11-13) | [01c-tolls-and-fuel.md](tech-and-transit-data/01c-tolls-and-fuel.md) |
| 2 | 2. Maps & geolocation on a student budget: 2.1 Google Maps Platform (after the 1 Mar 2025 change); 2.2 Mapbox; 2.3 OpenStreetMap stack (cheapest); 2.4 Background location rules | [02-maps-and-geolocation.md](tech-and-transit-data/02-maps-and-geolocation.md) |
| 3 | 3. Mobile stack: Expo vs Flutter | [03-mobile-stack.md](tech-and-transit-data/03-mobile-stack.md) |
| 4 | 4. Backend options: 4.1 Supabase (recommended); 4.2 Firebase; 4.3 Next.js on Vercel + Neon + Drizzle/Prisma; 4.4 Convex; 4.5 PocketBase; 4.6 Push notification services | [04-backend-options.md](tech-and-transit-data/04-backend-options.md) |
| 5 | 5. Ride-matching algorithms: 5.1 Literature (cited); 5.2 Recommended design for UFRJway (campus-centric, mostly recurring rides) | [05-ride-matching.md](tech-and-transit-data/05-ride-matching.md) |
| 6 | 6. Open-source codebases worth studying | [06-open-source-codebases.md](tech-and-transit-data/06-open-source-codebases.md) |
| 7 | 7. Chat & notifications | [07-chat-and-notifications.md](tech-and-transit-data/07-chat-and-notifications.md) |
| 8 | 8. Observability & cost: 8.1 Free tiers; 8.2 Monthly cost estimate on the recommended stack (USD) | [08-observability-and-cost.md](tech-and-transit-data/08-observability-and-cost.md) |
| 9 | 9. Voice and sound for the promo video (researched 2026-11-14): 9.1 Composition; 9.2 Text-to-speech quality in Brazilian Portuguese; 9.3 VoiceStudio (debpalash/VoiceStudio); 9.4 Sound effects; 9.5 Music; 9.6 Posting rules | [09-voice-and-sound.md](tech-and-transit-data/09-voice-and-sound.md) |
| — | Recommended stack | [recommended-stack.md](tech-and-transit-data/recommended-stack.md) |
| — | Sources | [sources.md](tech-and-transit-data/sources.md) |

Each row is one file in [`tech-and-transit-data/`](tech-and-transit-data/). Section numbers never change, so a citation such as "`research/tech-and-transit-data.md` §N" resolves through this table (subsections are in their section's file). How spec files are split: [spec/README.md](../README.md#how-the-files-are-organised).
