> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › Recommended stack. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), all groups.

## Recommended stack

**Client**: Expo SDK 57 (React Native 0.86, TypeScript), `expo-router`, `expo-notifications`, `expo-location` (foreground only in v1), `react-native-maps` (Google provider; free/unlimited native maps) **or** `@maplibre/maplibre-react-native` + OpenFreeMap if you want zero Google dependency; development builds via EAS Free/Starter; EAS Update for OTA.

**Backend**: Supabase — Postgres + **PostGIS** (rides as `geography(LineString)`, `ST_DWithin`/`ST_LineLocatePoint` matching in RPCs), **Auth with email OTP code** (not magic link) + **Before-User-Created hook** enforcing `@ufrj.br` / `*.ufrj.br`, RLS everywhere, **Realtime Broadcast-from-Database** for chat and ride status, Edge Functions + cron for recurring-ride instantiation, routing calls and push fan-out via **Expo Push Service**. Custom SMTP via Resend/SES from day one (built-in SMTP is 2 emails/hour).

**Geo services**: Google Routes `computeRoutes` (Essentials, traffic-aware, 10k free) for route geometry/ETA on ride creation and final detour check; **address entry primarily by campus hubs + bairro/zone picker** (Caronaê's proven model, kills geocoding cost), with Google Places Autocomplete (New) + session tokens + Essentials-only Details for the "other address" case; migrate routing to self-hosted OSRM/Valhalla or Mapbox (100k free directions) if volume grows.

**Transit data**: monthly import of data.rio GTFS (CC BY 4.0) for "bus alternative" and stop-based hubs; optional proxy of the keyless BRT/SPPO GPS feeds for "next BRT at Terminal Fundão".

**Chat**: in-app on Supabase Realtime; WhatsApp `wa.me` link only after mutual acceptance and explicit opt-in.

**Observability**: Sentry (errors) + PostHog (product analytics/feature flags; consider its error tracking to drop Sentry).

**Why**: one language across app and backend, everything needed for a pilot fits in free tiers (~$10–45/month), PostGIS gives real corridor/detour matching without a separate service, Supabase's auth hook gives a server-side, un-bypassable UFRJ-only gate, and the whole stack is exactly what recent open-source carpool/ride projects (OpenRide, Uni-Safar) already use, so there is reference code. Flutter/Firebase/Convex would each force either a second language, geohash-only geoqueries, or a paid tier just to enforce the email-domain rule.

**Open risks to resolve with UFRJ**: (1) whether every student can obtain an `@ufrj.br` alias (vs. SIGA-based auth like Caronaê); (2) whether UFRJ/Prefeitura Universitária will publish shuttle timetables in a structured form; (3) LGPD: location and phone data are personal data — minimise, retain ride locations ≤ 30 days, publish a privacy policy in Portuguese.

---
