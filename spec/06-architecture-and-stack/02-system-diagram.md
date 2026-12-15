> Spec › [06 — Architecture and Stack](../06-architecture-and-stack.md) › §2

## 2. System diagram

```
┌──────────────┐   OTP e-mail (Resend/SES)
│ Expo app     │◄──────────────────────────┐
│ (iOS/Android)│                            │
└──────┬───────┘                            │
       │ supabase-js (JWT, RLS)             │
       ▼                                    │
┌───────────────────────────────────────────┴───────────────┐
│ Supabase project                                          │
│  Auth ── Before-User-Created hook: allow *.ufrj.br only   │
│  Postgres + PostGIS ── rides, requests, hubs, zones, ...  │
│  RPC: search_rides(), request_seat(), accept_request()... │
│  Realtime: postgres_changes on messages (chat, RLS)       │
│     and ride_locations (live driver position, RLS)        │
│  Storage: private bucket for driver docs (short-lived)    │
│  Edge Functions: route_ride (Google Routes), send_push,   │
│     instantiate_recurring (cron), gtfs_import (cron),     │
│     live_route (live map: route, ETA, turns),             │
│     brt_gps_proxy (cron 60s, optional)                    │
└──────┬─────────────────────┬──────────────────────────────┘
       │ Expo Push API       │ Google Routes / OSRM / Valhalla
       ▼                     ▼
  APNs / FCM           external routing
```
