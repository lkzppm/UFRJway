> Spec › [06 — Architecture and Stack](../06-architecture-and-stack.md) › §7

## 7. Non-functional requirements

- p95 search < 500 ms with 5k open rides (PostGIS indexes; prefilter by direction/date/zone). **Not met today (measured 2026-11-19, local container, synthetic data):** with 35k rows in `rides` (5k open), `search_rides` averaged 286–346 ms and peaked at 644–895 ms because the `rides_select` RLS policy calls `has_request_on()`/`is_admin()` (and `blocked_between()`) per row before the date/direction filters, producing a seq scan whose cost grows with the 3-year history; a bigger Supabase tier does not fix it (cost plan §4.2).
- Push delivery < 10 s for request/accept events.
- Data residency: Supabase region `sa-east-1` (São Paulo) to keep data in Brazil and latency low.
- Backups daily (Pro); point-in-time recovery not required for MVP.
- Availability target: best effort; degrade gracefully (cached rides list) when offline.
- Security: RLS on every table; no service-role key in the app; rate limits on OTP (Supabase defaults) and on requests per user per hour.
