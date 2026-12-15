> Spec › [05 — Legal, Safety and Privacy Requirements](../05-legal-safety-privacy.md) › §2

## 2. Driver verification (tiered)

| Tier | Who | What | How |
|---|---|---|---|
| 0 | everyone | institutional e-mail OTP (or, since 2026-12-06, Google sign-in with an account on an institutional address; same domain gate, spec 13 §1), profile photo (face), 18+ attestation | automated |
| 1 | drivers (MVP) | CNH-e (with QR) + CRLV-e + selfie; declarations: CNH valid, RCF-V insurance in force, car registered | **manual review**: reviewer scans the CNH QR with Senatran's **Vio** app; store only hashed CNH number, category, expiry, plate, reviewer, date; delete images after decision |
| 2 | drivers (later) | automated face-match + QR validation | Serpro Datavalid via a credentialed GCC (Portaria SENATRAN 139/2025 regime since mid-2026) or a vendor (unico, idwall, CAF, Didit ≈US$0.33/KYC unverified). Face-match = biometric = sensitive data → RIPD + specific consent |
| optional | drivers | Polícia Federal certidão de antecedentes (free, 90-day validity, self-uploaded) | consent-based; store only "apresentada em / válida até"; published blocking criteria; appeal channel |

gov.br Login Único is documented for public bodies only; treat as unavailable to a student app in 2026. There is no public API to validate the CNH QR except Datavalid.
