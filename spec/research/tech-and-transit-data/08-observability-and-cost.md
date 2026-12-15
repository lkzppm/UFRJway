> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §8. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Chat / observability".

## 8. Observability & cost

### 8.1 Free tiers
- **Sentry Developer**: 5k errors, 50 replays, 5M spans, 1 user, 30-day retention. Team $26/month (50k errors, unlimited users, 90-day). `@sentry/react-native` integrates with Expo via config plugin and EAS source maps.
- **PostHog**: **1M events, 5k session recordings, 1M feature-flag requests, 100k exceptions, 1,500 survey responses per month free**; pay-as-you-go beyond. RN session replay exists (`posthog-react-native-session-replay`, dev build required, masking supported; was beta). PostHog's error tracking (100k free) can replace Sentry for a small app.
- **EAS Observe** (Expo, GA Aug 2026): crash/insights inside EAS — pricing not captured (**unverified**).

### 8.2 Monthly cost estimate on the recommended stack (USD)

Fixed: Apple Developer Program $99/yr (~$8/mo), Google Play $25 once, domain ~$1/mo.

| Item | 1,000 MAU (pilot) | 10,000 MAU |
|---|---|---|
| Supabase | $0 Free (watch the 7-day pause; DB ≈ 50–100 MB) → recommend **Pro $25** at public launch for backups | Pro $25 + ~$10–35 extra compute/Realtime (peak sockets ~500–1,000 → +$0–10; messages < 5M) ≈ **$35–60** |
| EAS | Free (updates ≤1k MAU, 30 builds) | Starter $19 (3k MAU) + update overage, or Production $199; **cheaper: build locally/GitHub Actions and self-host `expo-updates`** ≈ **$0–19** |
| Maps rendering | $0 (MapLibre + OpenFreeMap, or Google native SDK free) | $0 |
| Address entry | Google Autocomplete (New) ~1k sessions ≈ 12k requests → ~$5; hubs/zones cover most trips | 40k sessions → ~$1,000+ with Google per-request; **use hubs/zones + Photon/self-hosted geocoder or Mapbox Search Box (40k sessions ≈ $120)** → **$0–120** |
| Routing | ~4k routes → $0 (Google 10k free / Mapbox 100k free) | ~40k–60k routes → $0 on Mapbox free; Google would be ~$150–250; OSRM on a $6–12 VPS → **$0–12** |
| Push | $0 (Expo Push) | $0 |
| OTP e-mail | Resend free (3k/mo, 100/day) — borderline; SES ~$0.30 | SES ~$3 or Resend Pro $20 |
| Errors/analytics | $0 (Sentry Dev + PostHog) | PostHog ~2–3M events → ~$0–100 unless you sample; Sentry Team $26 if >5k errors → **$0–130** |
| VPS (optional OSRM/Photon) | $0 | $6–12 |
| **Total** | **≈ $10–45/month** | **≈ $100–350/month** (dominated by geocoding/analytics choices, not by DB/compute) |

---
