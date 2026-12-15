> Spec › [05 — Legal, Safety and Privacy Requirements](../05-legal-safety-privacy.md) › §9–10

## 9. App store readiness

- Apple: 1.2 UGC (filter, report, block, contact), 5.1.1(v) account deletion, 5.1.5 location, 4.8 sign-in (own e-mail system → no Sign in with Apple needed; document the exception. With "Entrar com Google" (2026-12-06, spec 13 §1) the app is no longer exclusively on its own sign-in, so the review notes must claim the 4.8 exception "an education, enterprise, or business app that requires the user to sign in with an existing education or enterprise account": every account, by code or by Google, is a UFRJ address. Sign in with Apple would not help anyway: its private relay hides the address the institutional gate needs. Guideline text read 2026-12-06; whether App Review accepts the exception is **unverified**, and the Google button can stay off in the iOS build until it is), 3.1.3(e) no IAP, honest age rating (likely 13+ with UGC; add in-app 18+ gate).
- Google Play: UGC policy, Data safety form, IARC questionnaire (interactive elements: user interaction, location sharing), account deletion URL, no background-location permission requested.
- Operating entity: get a **CNPJ** (student association, júnior empresa, associação or LTDA) — needed for store accounts, Marco Civil logging, LGPD controller identity, STF legal-representative requirement, any future vendor onboarding.
- Distribution path, Android developer verification (Brazil, 2026-09-30) and the Play 12-tester rule for personal accounts: `06-architecture-and-stack.md` §5.1.

## 10. MVP compliance checklist

1. Legal entity + published contact + encarregado.
2. ToS + Privacy Policy (pt-BR) per §8 and §4.
3. Contribution calculator with hard cap; comprovante de rateio; no commission (flat separate platform fee only per §6.2, not in MVP).
4. Driver KYC Tier 1 with Vio QR check; optional PF certidão with consent + appeal.
5. Off-platform Pix copia-e-cola; no funds held.
6. Safety set per §5 with emergency directory.
7. LGPD: ROPA, balancing tests (geolocation, women-only), RIPD if biometrics, 3-day incident process, retention schedule, 6-month access logs.
8. Store readiness per §9.
9. Monitoring list per §1.
