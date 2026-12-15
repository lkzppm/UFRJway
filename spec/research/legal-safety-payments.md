# UFRJway — Legal, Regulatory and Compliance Research (Brazil)

**Date:** 2026-09-02 (§9 added 2026-12-02)
**Scope:** Carpooling / cost-sharing app restricted to UFRJ students (institutional e-mail sign-up), drivers use their own cars and split costs.
**Status of this document:** Product/legal *research* compiled from public web sources. It is **not legal advice**. Several primary sources (planalto.gov.br, STF, Serpro store) could not be fetched directly during this session and were reconstructed from secondary sources; those items are flagged **unverified**. Validate anything load-bearing with a Brazilian lawyer before launch.

---

## Sections

| § | Contents | File |
|---|---|---|
| 0 | 0. Executive framing (why the model matters) | [00-executive-framing.md](legal-safety-payments/00-executive-framing.md) |
| 1 (1.1–1.2) | 1. Legality of carona solidária / cost-sharing carpooling: 1.1 Federal statutes; 1.2 Rio de Janeiro (city and state) | [01a-federal-and-rio-law.md](legal-safety-payments/01a-federal-and-rio-law.md) |
| 1 (1.3–1.5) | 1. Legality of carona solidária / cost-sharing carpooling (continued): 1.3 Court cases (BlaBlaCar and carona); 1.4 Limits the app must enforce so drivers are not deemed commercial transporters; 1.5 Bills (PLs) | [01b-court-cases-limits-and-bills.md](legal-safety-payments/01b-court-cases-limits-and-bills.md) |
| 2 | 2. LGPD (Lei 13.709/2018) and Marco Civil obligations: 2.1 Legal bases (art. 7 and art. 11); 2.2 Minors (students under 18); 2.3 Data subject rights, retention, deletion; 2.4 Governance: DPO, records, incidents, small-agent regime; 2.5 Privacy policy content (minimum); 2.6 Sharing with UFRJ | [02-lgpd-and-marco-civil.md](legal-safety-payments/02-lgpd-and-marco-civil.md) |
| 3 | 3. Driver verification options: 3.1 Serpro Datavalid (official, bases RFB + CNH/RENACH); 3.2 CNH Digital / Carteira Digital de Trânsito (CDT) QR code; 3.3 gov.br Login Único; 3.4 Commercial KYC vendors; 3.5 Recommended tiered approach for MVP; 3.6 Background checks (antecedentes criminais) | [03-driver-verification.md](legal-safety-payments/03-driver-verification.md) |
| 4 | 4. Insurance and liability: 4.1 Does the driver's car insurance cover carpool passengers?; 4.2 DPVAT / SPVAT status (2025–2026); 4.3 Civil liability — driver; 4.4 Civil liability — platform; 4.5 ToS clauses to mirror (from BlaBlaCar pt-BR) | [04-insurance-and-liability.md](legal-safety-payments/04-insurance-and-liability.md) |
| 5 | 5. Safety features — expected and required: 5.1 Statutes checked; 5.2 Women-only option — legal considerations; 5.3 Rio-specific context; 5.4 Feature checklist (market baseline; also what app stores expect) | [05-safety-features.md](legal-safety-payments/05-safety-features.md) |
| 6 | 6. Payments: 6.1 Pix is the norm; showing a Pix key/"copia e cola" does not make you a payment institution; 6.2 If in-app split payments are wanted later; 6.3 Tax implications for drivers | [06-payments.md](legal-safety-payments/06-payments.md) |
| 7 | 7. App store and consumer law: 7.1 CDC applicability; 7.2 Apple App Store Review Guidelines (relevant sections); 7.3 Google Play; 7.4 Operating entity | [07-app-stores-and-consumer-law.md](legal-safety-payments/07-app-stores-and-consumer-law.md) |
| 8 | 8. Consolidated MVP compliance checklist | [08-mvp-compliance-checklist.md](legal-safety-payments/08-mvp-compliance-checklist.md) |
| 9 (9.1–9.4) | 9. One charge with split (2026-12-02): 9.1 Can one Pix be divided; 9.2 What each PSP offers; 9.3 Cost of one R$6 ride; 9.4 What a sandbox needs | [09a-split-mechanics-and-psps.md](legal-safety-payments/09a-split-mechanics-and-psps.md) |
| 9 (9.5–9.6) | 9. One charge with split (continued): 9.5 Regulation; 9.6 Tax | [09b-regulation-and-tax.md](legal-safety-payments/09b-regulation-and-tax.md) |
| 9 (9.7) | 9. One charge with split (continued): 9.7 The legal line, BlaBlaCar in Brazil and Europe, mitigations | [09c-legal-line.md](legal-safety-payments/09c-legal-line.md) |
| 9 (9.8–9.11) | 9. One charge with split (continued): 9.8 Product consequences; 9.9 Options compared; 9.10 Recommendation and sandbox experiment; 9.11 Unverified items | [09d-options-and-recommendation.md](legal-safety-payments/09d-options-and-recommendation.md) |
| 9 (9.12–9.14) | 9. One charge with split (second pass): 9.12 Does a gateway pay the driver's own Pix key; 9.13 Provider facts (Asaas, Woovi, Transfeera, Stark Bank, Efí, others); 9.14 Cost by route | [09e-routes-to-a-plain-pix-key.md](legal-safety-payments/09e-routes-to-a-plain-pix-key.md) |
| 9 (9.15–9.20) | 9. One charge with split (second pass, continued): 9.15 Regulation re-read; 9.16 What others do in Brazil; 9.17 Options revised (C2, E); 9.18 Recommendation and experiments; 9.19 Unverified items; 9.20 Owner's constraint (one payment) and the preferred design | [09f-second-pass-regulation-and-options.md](legal-safety-payments/09f-second-pass-regulation-and-options.md) |
| — | Sources | [sources.md](legal-safety-payments/sources.md) |

Each row is one file in [`legal-safety-payments/`](legal-safety-payments/). Section numbers never change, so a citation such as "`research/legal-safety-payments.md` §N" resolves through this table (subsections are in their section's file). How spec files are split: [spec/README.md](../README.md#how-the-files-are-organised).
