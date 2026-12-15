> Spec › [05 — Legal, Safety and Privacy Requirements](../05-legal-safety-privacy.md) › §5

## 5. Safety features

**Required for MVP**
- Verified badges; ratings; plate, phone, Pix key, full name and chat closed until the seat is confirmed (§6.5); first name + initial publicly.
- **Share trip**: link with driver first name, car, plate, hub, times; expires 6 h after ride end. Optional auto-share for rides after 20h: with "compartilhar automaticamente" on, when a ride departing between 20:00 and 05:59 (Rio time) shows as started (`in_progress`) on the driver's or an accepted passenger's phone, the app opens that phone's WhatsApp (or SMS when WhatsApp is missing) addressed to the trusted contact with the share text and a fresh link, once per ride; the person taps send.
- **Live tracking ("Acompanhar ao vivo", decided 2026-12-06)**: the driver's position on a map during the carona, seen by the driver, the passengers with a confirmed seat and whoever holds the share-trip link, so a trusted contact can follow the trip. From 30 min before departure to the end of the carona. Foreground only (no "Always" permission, no background updates): the driver's app sends while it is open and says so in a banner, and the driver can stop it. Only the latest point is stored, deleted at the end, on stop and after 2 h at most (07 §5). Passengers' positions are never sent. Spec 04 §4.5, 13 §6.
- **SOS**: dials **190** first; records the event, the ride and the position (when the foreground permission allows) in `audit_log` for ops (coordinates stripped after 30 days); then, back in the app, offers to open the phone's WhatsApp (or SMS) addressed to the trusted contact with the ride data, a fresh share link and a map link of the position, which the person sends. Apple 5.1.5: do not present it as an emergency *service*, only as a shortcut.
- **How the trusted contact is reached** (Q31, decided by default on 2026-12-06 following CLAUDE.md rule 7, which keeps "SOS (190 + contact)"; the owner may override): on the device, never from our servers. There is no SMS provider in the MVP, and the contact's number never leaves the user's phone except in the message they send. Every text (app, terms, privacy policy) promises only this: we open the message, the person sends it. A server-side SMS or WhatsApp alert needs a provider, a budget line and a new privacy review (spec 11).
- **Emergency directory** in-app: 190 PM, 192 SAMU, 193 Bombeiros, 180 Central da Mulher, 100 Direitos Humanos, Disque Denúncia RJ (21) 2253-1177, **DISEG Fundão (21) 97380-2554**, **DISEG Praia Vermelha (21) 99207-4042**, **CCO PU 24h WhatsApp (21) 99871-1621**, 37ª DP (21) 3399-6370.
- **Women-only preference**: female driver may restrict a ride to women; female passengers may filter women drivers. Self-declared gender with optional later verification; symmetric; documented safety rationale; graceful empty state. Precedents: 99 Mulher, Uber Mulher, BlaBlaCar "Só para elas", Rio state Lei 11.160/2026 context.
- **Report & block** with 48 h SLA, categories, due process; required by Apple 1.2 and Google Play UGC policy.
- **Code of conduct** at signup; Rio Lei 11.160/2026-style guidance for witnesses of harassment; "violência contra a mulher é crime" banner with 180.
- Pickup at curated, lit hubs; discourage arbitrary addresses at night.
- Chat text filter for threats/slurs (block send, offer report).

**Later**: route deviation detection, audio recording (as 99/Uber), automated identity re-checks.
