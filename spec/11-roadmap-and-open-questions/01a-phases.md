> Spec › [11 — Roadmap, Risks and Open Questions](../11-roadmap-and-open-questions.md) › §1 Phases, part 1 of 2 · the changes proposed from the landing opinions, also part of §1, are in [01b-changes-from-landing-opinions.md](01b-changes-from-landing-opinions.md)

## 1. Phases

### Phase 0 — Foundations (2–3 weeks)
- Legal entity path chosen (júnior empresa / associação / LTDA); Apple + Google developer accounts under a shared org with ≥2 admins.
- Supabase project (sa-east-1), PostGIS, auth hook with `*.ufrj.br` allowlist, Resend/SES SMTP.
- Expo monorepo scaffold, dev builds, CI, Sentry/PostHog.
- Seed data: campuses, hubs (with on-site coordinates), zones, bairros, academic calendar, config (fuel price, tolls).
- Outreach e-mails to TIC, DCC-IM (Caronaê), Fundo Verde, Prefeitura Universitária, DCE.

### Phase 1 — MVP (6–8 weeks) → soft launch with 2–3 units
- Everything in 04 §3 "Must have".
- Admin review queue and reports.
- Terms + privacy policy pt-BR; code of conduct; emergency directory.
- Closed beta with CA testers on EAS preview channel.

### Phase 2 — Semester launch (week 1–2 of semester)
- Store release; launch-week tents; hub signage with QR.
- Transit fallback (09 §6), WhatsApp hand-off, referral.
- Weekly metric review; on-call for reports.

### Phase 3 — Institutional depth (semester 2)
- CAS/SIGA verification if TIC partnership lands (02 §3) or CAFe.
- Carpool parking perk with PU; Praia Vermelha and Caxias hubs activated.
- Tier 2 automated driver KYC if budget.
- **Monetization step 1**: CNPJ + PSP account + lawyer review (Q11); enable the flat fee per confirmed seat behind `fee_enabled` once volume ≥ ~60 completed rides/day (05 §6.2). Target: fee covers infra + store fees (≈US$50–100/month ⇒ ~300–600 confirmed seats/month at R$1). *Proposed replacement (2026-11-19, pending sign-off): the phased plan with gates and KPIs in `spec/14-business-model.md` §8.*
- Hand-over kit: ops runbook, admin training for the next student cohort.

### Phase 4 — Optional
- Macaé; UFF/Niterói federation (shared Ponte corridor); sponsor-funded driver incentives; semester pass replacing per-seat fees if friction is high.

### Business-model pivot (opened 2026-11-19)
The team's mentor (Prof. Xexéo, EEL873) asked for a cost plan with a profit target, so UFRJway stops being framed as a non-profit "carona solidária". Steps, in order:
1. **Cost and capacity plan**: `apps/admin`, page `/custos/` (what the stack costs, how many users it holds, cost per ride and per user); the business plan is the site's home page. Private site: `docs/admin-site.md`.
2. **Business model and profit plan**: research in `spec/research/business-model-and-profit.md`, decisions in `spec/14-business-model.md`; team and mentor sign-off; lawyer and accountant review (Q11).
3. **Rebranding** (landing and app done 2026-11-22 at the owner's request, ahead of the step 2 sign-off; new line "Carona entre gente da UFRJ"; video done the same day): replace "carona solidária" on every surface with the positioning chosen in step 2, and update the rules that prescribe the old wording. Keep the driver-side vocabulary (contribuição, rateio, never corrida/tarifa/ganhos) for as long as step 2 keeps drivers as capped cost-sharers.
   - **Landing** (done 2026-11-22) (`apps/landing`): hero headline in `src/pages/index.astro` (kinetic `<h1>` whose yellow marker sits on "solidária", plus its comment in `src/styles/global.css`), page `title`, the FAQ answer that says the app is free, the footer line, the share text in `src/config.ts`, OG/Twitter image alt in `src/layouts/Base.astro` and the OG image tagline rendered by `scripts/brand-assets.mjs`; redeploy.
   - **App** (done 2026-11-22; the hosted OTP template goes out with the next `supabase/deploy.sh`): `packages/shared/src/i18n/pt-BR.ts` (about and terms summaries, `brandNote`, the onboarding card "Rateio justo, sem taxa", the "gratuito e sem taxas" support screen), the OTP e-mail `supabase/templates/otp.html`, and the legal drafts `docs/terms.pt-BR.md` and `docs/privacy-policy.pt-BR.md` (updated together with the strings); ship through EAS Update.
   - **Video** (done 2026-11-22) (`apps/video`): the intro caption is now "Carona entre / gente da UFRJ." in `src/scenes/Intro.tsx` (same cues; the narration says "Apresentamos o UFRJway" there, so no clip changed), and the outro CTA (`CTA_URL` in `src/constants.ts`, `README.md`) is `ufrjway.pages.dev`, since the Vercel project was deleted. The three 9:16 masters per variant in `renders/` and the 720p web encodes and posters in `apps/landing/public/video` were re-rendered. Then, at the owner's request, nothing about profit: the passageiro rateio caption and narration "É rateio de gasolina e pedágio. Ninguém lucra." became "Rateio justo: conta a distância, a gasolina e o pedágio." (clip regenerated with VoiceStudio), and the app footage's "É só o rateio do custo: ninguém lucra." is covered. The old renders were never posted.
   - **Docs and rules**: spec/10 §7, spec/README, README.md, `docs/brand/README.md`, the CLAUDE.md intro and the spec/05 §1 table header done 2026-11-22; spec/05 rules and §6 and the CLAUDE.md product rules wait for the spec/14 sign-off.
