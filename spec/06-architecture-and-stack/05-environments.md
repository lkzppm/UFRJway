> Spec › [06 — Architecture and Stack](../06-architecture-and-stack.md) › §5

## 5. Environments

| Env | Supabase | App | Notes |
|---|---|---|---|
| local | `supabase start` (Docker) | Expo dev build pointing to local | seed hubs/zones |
| stg | Supabase `ufrjway-stg` (`qkvbtqihqavlibpcpgdk`, org UFRJway, Free) | EAS `preview` profile → Play **internal testing** + **TestFlight** | testers from CA/DCE |
| production | Supabase `ufrjway` (`aduouzrulddjmxtwbyod`, Free → Pro at launch) | EAS `production` profile → Play production + App Store | daily backups (Pro) |

Created 2026-11-12. Supabase allows 2 active Free projects per org owner/admin across all their orgs, so the UFRJway org is owned by a dedicated account.

### 5.1 Distribution (decided 2026-11-12)

- **No APK links / sideloading.** Android developer verification is enforced in Brazil since 2026-09-30 for installs from Google Play and other participating stores, and extends to every install on certified devices in 2027; the free "limited distribution" account is capped at 20 devices. Beta testers install from Play instead.
- **Closed beta:** Android via Play Console **internal testing** (≤100 testers, available in minutes, auto-registered for developer verification), then a **closed test**; iOS via **TestFlight** (100 internal; up to 10,000 external after Beta App Review of the first build per version; builds expire after 90 days). Builds with EAS Build, uploads with `eas submit`; JS-only fixes via Expo Update channels `preview`/`production`.
- **Store accounts:** a *personal* Play account created after 2023-11-13 must run a closed test with ≥12 testers for 14 consecutive days before production access; *organization* accounts are exempt but need a D-U-N-S number (up to 30 days), as does Apple organization enrollment. Apple may waive the US$99/yr fee for nonprofit/educational entities publishing free apps. Until Q5 (publishing entity) is answered, the beta may run on personal accounts and the apps are transferred to the entity later (both stores support app transfer).
- Apple's Brazil alternative marketplaces (CADE settlement, 2026) are not used: the App Store remains the iOS channel.

### 5.2 Domain (decided 2026-11-22: buy later)

- **No custom domain is bought yet.** The purchase waits for two things: the mentor approves the project (spec/14 sign-off, Q13) and UFRJ support is in place (Q15). Until then the free hostnames stay: landing `ufrjway.pages.dev` (Cloudflare Pages, PR #26; `ufrjway.vercel.app` redirects there) and the private admin site `ufrjway-admin.pages.dev` (`ufrjway-plano.pages.dev` until 2026-11-24).
- **Candidates:** `ufrjway.com.br` at registro.br (≈R$40/yr; `.br` is not sold by Cloudflare Registrar, so register there and delegate DNS to a Cloudflare Free zone; whether an individual can hold it without a CNPJ is unverified) as the main name, optionally `ufrjway.app` via Cloudflare Registrar (≈US$14/yr, unverified) redirecting to it, or a subdomain under `ufrj.br` if UFRJ hosts it as part of the partnership.
- **Why it matters:** each hosting move has changed the public URL (Vercel → pages.dev), which forces a video re-render and new QR codes; the OTP sender (`SMTP_SENDER`) and the `privacidade@ufrjway.app` contact in the privacy policy and app strings need a domain the project actually owns (today `ufrjway.app` is **not** registered, so those addresses do not work yet); `br.ufrjway.app` as the app bundle id is a reverse-DNS identifier and does not require owning the domain.
- **Name risk:** with a for-profit company, "UFRJ" in a commercial domain makes the use of a public university's name more visible; include it in the lawyer review (Q6) or, better, in the agreement with UFRJ.
- **When bought:** add the zone to Cloudflare; attach the domain to the `ufrjway` Pages project; create the Access application for `admin.<domain>` **before** attaching it to `ufrjway-admin` (Cloudflare cannot add a custom domain that already has an Access policy; `docs/admin-site.md`); verify the domain in Resend/SES and set `SMTP_SENDER`; create the `privacidade@` mailbox or alias; update `SITE_URL` (`apps/landing/src/config.ts`), the Vercel redirect target, docs and the video outro.
