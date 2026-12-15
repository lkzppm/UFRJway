> Spec › [06 — Architecture and Stack](../06-architecture-and-stack.md) › §6

## 6. Cost model (USD/month)

> **Superseded 2026-11-19** by the cost and capacity plan (`apps/admin`, page `/custos/`, model in `apps/admin/src/lib/cost-model.ts`; prices read on official pages that day, capacity per Supabase tier, simulator). Main corrections: floor ≈US$46/month with Supabase Pro + the staging Micro project (US$35) and stores, with landing and plan on Cloudflare Pages Free since 2026-11-22 (it was ≈US$66 with the Vercel Pro seat that commercial use on Vercel requires; Hobby is personal/non-commercial only); EAS Free ends at 1,000 MAU and Starter includes 3,000 (US$54 at 10k MAU); Google Routes passes its 10k free calls near 11k MAU. The table below is kept for history.

| Item | Pilot (≤1k MAU) | 10k MAU |
|---|---|---|
| Supabase | 0 (Free; pauses after 7 idle days) → 25 (Pro at launch) | 35–60 |
| EAS | 0 | 0–19 (Starter US$19 + usage; or build locally + self-host updates) |
| Maps | 0 | 0 |
| Routing | 0 | 0–12 (OSRM VPS) |
| Geocoding | 0–5 | 0–120 (only if free-text addresses are enabled) |
| Push | 0 | 0 |
| OTP e-mail | 0 | 3–20 |
| Sentry/PostHog | 0 | 0–130 |
| Apple Developer | ~8 (99/yr; waivable for nonprofits) | ~8 |
| Google Play | 25 one-time | 0 |
| **Total** | **≈10–45** | **≈100–350** |

Compare: Caronaê died over exactly these costs. Budget a sponsor for the Apple fee and the Supabase Pro tier before launch.
