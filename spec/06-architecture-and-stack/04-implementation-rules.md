> Spec › [06 — Architecture and Stack](../06-architecture-and-stack.md) › §4

## 4. Key implementation rules

- **Domain allowlist is enforced in the database hook**, never only in the client. Hook rejects with `403` and message "Use seu e-mail institucional da UFRJ". A `BEFORE INSERT` trigger on `auth.users` is the fallback if hooks are unavailable on the plan.
- **OTP code**, not magic link (`signInWithOtp` + `verifyOtp({ type: 'email' })`).
- PostGIS lives in the `extensions` schema; geography columns `geography(Point,4326)` / `geography(LineString,4326)` with GIST indexes; matching in `security invoker` RPCs so RLS applies.
- **No background location.** `expo-location` foreground only; optional Android foreground service for the driver during an active ride (v1.1). Never request `Always`/`ACCESS_BACKGROUND_LOCATION`. "Acompanhar ao vivo" (2026-12-06, 04 §4.5) follows the same rule: the driver's app sends its position (`watchPositionAsync`, accuracy Balanced, at most every 10 s or 25 m) only while it is in the foreground on the ride screen or the live map; members receive it through Realtime `postgres_changes` on `ride_locations`, the share link polls `get_trip_share_location` (13 §6).
- Development builds from day one (push, maps, PostHog replay all require it; Expo Go is insufficient).
- External routing is called only on ride create/edit and on final accept (detour check). Searches use precomputed geometry. The one exception is the live map ("Acompanhar ao vivo", 2026-12-06): while it is open the app calls the `live_route` Edge Function (13 §6.2), at most once per 5 s per user and ride, and the function sends the provider only the car's coordinates, the target's and the heading.
- All user-facing strings in `packages/shared/i18n/pt-BR.ts`; no hardcoded text in components.
- Driver document images go to a private Storage bucket with a 30-day lifecycle rule; deleted on review decision by the Edge Function.
- Secrets via EAS secrets / Supabase secrets; `.env.example` committed.
- **API keys** (decided 2026-11-12): the app uses the Supabase **publishable key** (`sb_publishable_…`, `EXPO_PUBLIC_SUPABASE_PUBLISHABLE_KEY`); Edge Functions use the **secret key** (`SUPABASE_SECRET_KEYS`, `apikey` header only) and authenticate their callers with shared secrets kept in Supabase Vault + function secrets. The legacy JWT `anon`/`service_role` keys are deprecated by Supabase for the end of 2026 and are disabled once no shipped build uses them.
- **DB → Edge Function calls** go through `pg_net` from triggers / pg_cron (migration `20261112000001`), not dashboard webhooks, so every environment is reproducible with `supabase/deploy.sh`.
