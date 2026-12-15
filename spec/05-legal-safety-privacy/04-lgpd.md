> Spec › [05 — Legal, Safety and Privacy Requirements](../05-legal-safety-privacy.md) › §4

## 4. LGPD (Lei 13.709/2018) requirements

**Legal bases (document in a ROPA)**

| Processing | Base |
|---|---|
| Account, profile, matching, chat | Execução de contrato (art. 7 V) |
| E-mail verification (code by e-mail, or Google sign-in: Google tells us the e-mail, the account name and photo URL and its id; only the e-mail is used, 2026-12-06) | Execução de contrato |
| Location during a ride (foreground only) | Execução de contrato + OS consent; legítimo interesse for safety features with a written balancing test (ANPD 2024 guide) |
| CNH/CRLV images (Tier 1) | Execução de contrato; if biometric matching (Tier 2) → consentimento específico e destacado (art. 11) + RIPD |
| Gender (women-only) | Consentimento; optional, self-declared; balancing test on the filter |
| Criminal certidão | Consentimento específico e destacado; right to contest |
| Abuse/ban records, fraud prevention (incl. the hash of a banned or suspended account's e-mail kept after its deletion until the sanction ends, max 5 years; spec 13 §1, 2026-12-06) | Legítimo interesse |
| Emergency contact / share-trip | Consent of user; minimal info to the contact |

**Obligations**
- Appoint an **encarregado** (a founder is fine) and publish contact. Small-agent exemptions (Res. CD/ANPD 2/2022) likely do not apply once geolocation + biometrics are involved.
- Privacy policy (pt-BR) listing controller, encarregado, data per feature, purposes/bases, processors (Supabase/AWS, Expo, Resend, PostHog, Sentry), international transfer clause, retention per category, rights (art. 18), children policy, versioning. Must match Apple privacy labels and Google Play Data safety.
- **Incident response**: notify ANPD and affected users within 3 business days (Res. CD/ANPD 15/2024); keep an incident register 5 years.
- **Retention schedule** (defaults; see 07): location points ≤30 days; chat 90 days after ride; ride records 3 years (dispute evidence); access logs 6 months (Marco Civil art. 15, applies if operated by a legal entity with economic purpose — assume yes); document images deleted after review; deleted accounts anonymized within 30 days except legally required records.
- **Minors**: 18+ only. If 17-year-old freshmen must be admitted later, they need a guardian-consent flow and a best-interest assessment (ANPD enunciado 2023).
- **Data to/from UFRJ**: public → private sharing needs a convênio + ANPD notice + consent (art. 26 §1, 27). Design Tier A so nothing flows from UFRJ. Sharing incident reports *with* UFRJ needs consent or legal obligation.
- Data subject rights UI: export (JSON), correction, deletion in-app (also an Apple/Google requirement).
