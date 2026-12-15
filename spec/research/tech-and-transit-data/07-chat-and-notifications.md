> Research › [UFRJway — Technical research for the product spec](../tech-and-transit-data.md) › §7. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: [sources.md](sources.md), group "Chat / observability".

## 7. Chat & notifications

| Option | Cost | Pros | Cons / privacy |
|---|---|---|---|
| **Supabase Realtime + `messages` table** | Included (Free: 200 concurrent conns, 2M msgs/mo; Pro: 500 / 5M) | Same auth + RLS, no extra vendor, messages persisted in your DB under LGPD control, easy to open a thread only after a match is accepted, easy moderation/export. | You build the UI (use `react-native-gifted-chat`), typing/presence via Presence; push on new message via DB webhook → Expo Push. 200 concurrent sockets is enough for ~1–2k MAU; beyond that Pro. |
| **Stream Chat** | Maker plan free if <5 team members and <$10k monthly revenue: **1,000 MAU, 100 concurrent, 1M API calls**; Build $399/month (10k MAU) | Polished RN SDK, moderation, offline. | Cliff at 1k MAU; user data with a US vendor (DPA needed under LGPD). |
| **Sendbird** | Developer plan 1,000 MAU / 20 concurrent; Starter ≈$399–499/month | Similar. | Same cliff. |
| **WhatsApp deep link** `https://wa.me/55DDDNNNNNNNN?text=...` | $0 | Zero build cost; everyone in Brazil is on WhatsApp; conversation continues where users already are. | **Reveals the phone number** to the other party (and wa.me lets anyone probe whether a number is active); no in-app audit trail for harassment reports; can't revoke after the fact. Mitigation: reveal only after both sides accept, require explicit opt-in ("compartilhar meu WhatsApp com passageiros aceitos"), offer in-app chat as the default and WhatsApp as a shortcut, log the reveal event for safety reports. |

Recommendation: in-app chat on Supabase Realtime (Broadcast from Database + `messages` table, thread created on ride acceptance, closed 24 h after the ride), plus an optional, per-user-opt-in WhatsApp button after acceptance. Push through Expo Push Service triggered by DB webhooks (new request, accepted, ride starting in 30 min, new message).

---
