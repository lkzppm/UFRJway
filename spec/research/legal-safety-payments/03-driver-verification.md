> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §3. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the list for this section is in [sources.md, Section 3 – Verification](sources.md#section-3--verification).

## 3. Driver verification options

### 3.1 Serpro Datavalid (official, bases RFB + CNH/RENACH)

- Validates biographic fields and **biometrics against the CNH photo base** (face and 10-finger), and since 2024 can **read/decode/validate the CNH QR code** against the official base. Accuracy claimed 99.9%. Sold via Loja Serpro with tiered per-query pricing ("cobrado conforme uso na faixa de consumo, desconto progressivo"; contact comercial@serpro.gov.br). Public price tables **not retrievable** this session (store returned 403). ([Serpro – Datavalid V5 2024](https://www.serpro.gov.br/menu/noticias/noticias-2024/nova-versao-do-datavalid), [Loja Serpro Datavalid](https://loja.serpro.gov.br/product/datavalid), [Datavalid novidades](https://campanhas.serpro.gov.br/datavalid/novidades/))
- **Important 2025–2026 change:** **Portaria SENATRAN 139/2025** created a new authorization model for Senatran data. Since **mid-2026** Datavalid/Consulta Senatran users must (a) be credentialed by Senatran (private entities with traffic-related activity that prove need), (b) contract a Senatran-credentialed **GCC – Gerenciadora de Consentimento e Ciência** that records the citizen's consent, and (c) register RFB "templates" declaring purpose/legal base. Deadline for existing clients was 14 May 2026; access could be cut from 23 Jun 2026. This adds vendor cost and paperwork for a small student app. ([Serpro Central de Ajuda – Datavalid/Senatran](https://centraldeajuda.serpro.gov.br/duvidas/pt/avisos/datavalidsenatran/), [Consulta Online Senatran docs](https://centraldeajuda.serpro.gov.br/consultasenatran/documentacao/), [PGCC manual](https://hom-pgcc.np.bsa.estaleiro.serpro.gov.br/manual/credenciamento/passo_a_passo_credenciamento_gcc/))
- **Consulta Online Senatran** (CNH, veículo/CRLV, infrações) is the sibling product for vehicle/plate validation under the same credentialing regime. ([Loja Serpro – Consulta Senatran](https://loja.serpro.gov.br/consulta-online-senatran/product/consultasenatran))

### 3.2 CNH Digital / Carteira Digital de Trânsito (CDT) QR code

- Every CNH (physical since 2017 and digital) carries a QR code; the **Vio app** (Senatran/Serpro, Android/iOS, works across South America) reads it and confirms authenticity against the official base. Anyone can use Vio; there is **no public API** for third-party apps to validate the QR directly — Datavalid's QR endpoint is the official programmatic route. ([Ministério dos Transportes – Vio](https://www.gov.br/transportes/pt-br/assuntos/noticias/ultimas-noticias/autenticidade-da-cnh-e-do-crlv-digitais-ja-pode-ser-confirmada-na-america-do-sul), [Senatran tutorial – QR](https://portalservicos.senatran.serpro.gov.br/static/carteiradigital/tutoriais/html/demo_25.html), [CDT – validação facial](https://portalservicos.senatran.serpro.gov.br/static/carteiradigital/tutoriais/html/demo_8.html))
- **Cheap approach:** ask the driver to upload the CNH-e PDF/screenshot (with QR) + selfie; a reviewer scans the QR with Vio during manual review. Zero API cost, LGPD-simpler (no biometric algorithm), scales poorly.

### 3.3 gov.br Login Único

- OpenID Connect provider; returns CPF, name, social name, verified e-mail/phone, photo, **account level (Bronze/Prata/Ouro)** and **selos de confiabilidade** (INSS, biometria TSE/CNH, banks, etc.). Documentation targets **public bodies**; credentials are requested from SGD/MGI (integracaoid@gestao.gov.br). Private-sector use exists mainly via banks as identity *validators* (Portaria SGD/MGI 11229/2025 defines identity providers "pública ou privada") and an MGI roadmap for private platforms, but **there is no evidence in the docs that an arbitrary private app can register as a gov.br relying party today** — treat as **unverified / likely not available** to a student startup in 2026. CNH data is not among the scopes. ([acesso.gov.br roteiro](https://acesso.gov.br/roteiro-tecnico/iniciarintegracao.html), [Portaria 11229/2025](https://www.legisweb.com.br/legislacao/?id=487857), [ENAP – ID digital e setor privado](https://www.enap.gov.br/acontece/noticias/identidade-digital-e-aprimorada-com-base-em-escuta-ao-setor-privado/), [Mobile Time 2021](https://www.mobiletime.com.br/noticias/07/10/2021/serpro-propoe-integrar-gov-br-ao-mercado-para-melhorar-ambiente-de-negocios/))

### 3.4 Commercial KYC vendors

| Vendor | What | Price hints |
|---|---|---|
| **unico** (IDCloud) | Face liveness + match vs CNH/gov bases, doc OCR | Enterprise contracts; no public price. ([unico](https://www.unico.io/)) |
| **idwall** | OCR CNH, face match, background (processos/antecedentes) | Enterprise; Didit's comparison page frames idwall as Brazil-only, contract-based. ([idwall KYC](https://idwall.co/kyc-know-your-customer/), [Didit vs idwall](https://didit.me/pt-BR/blog/didit-vs-idwall-cobertura-global-vs-kyc-exclusivo-para-brasil/)) |
| **CAF** (Combate à Fraude) | OCR + face + Datavalid wrapper | Enterprise. |
| **BigDataCorp** (BigID) | Data validation, 500 free queries to start | Pay-per-query after free tier. ([BigDataCorp](https://www.solucoes.bigdatacorp.com.br/antifraude)) |
| **Didit** | Global KYC | Quoted **US$0.33/full KYC, 500 free/month**, no contract — cheapest documented option, but does it validate against RENACH? (**unverified**). ([Didit Brasil](https://didit.me/solutions/countries/brazil/)) |
| **Infosimples** | "SENATRAN / Validar CNH" API that drives the public Senatran portal with the *driver's own* login (5 queries/day per login) | Per-query, account required; legally grey after Portaria 139/2025 — **use with caution**. ([Infosimples](https://infosimples.com/consultas/senatran-validar-cnh/)) |
| **Serasa Experian** | Doc/biometric validation, "Serasa Score" | Enterprise. |

### 3.5 Recommended tiered approach for MVP

1. **Tier 0 (all users):** UFRJ e-mail verification (magic link) + phone OTP + selfie profile photo.
2. **Tier 1 (drivers):** upload CNH-e (PDF with QR) + CRLV-e + selfie; **manual review** with Vio QR scan; store only hashed CNH number, category, validity date, plate; delete raw images after approval (or keep encrypted ≤ X days). Show "verificado" badge.
3. **Tier 2 (later, if budget):** Datavalid face-match + QR validation through a GCC, or a vendor like unico/Didit.

### 3.6 Background checks (antecedentes criminais)

- The **Polícia Federal certidão de antecedentes criminais** is free, online, valid 90 days, with a public authenticity validator. State certidões (TJRJ) are also free online. ([PF](https://www.gov.br/pf/pt-br/assuntos/antecedentes-criminais))
- Legality: Lei 12.587 art. 11-B *requires* it for remunerated app drivers, but for a carona app there is no legal mandate. Academic analysis (SciELO, "A Uberização dos Antecedentes Criminais") argues criminal-record data should be treated as **sensitive**, requiring specific, highlighted consent, transparency in ToS, purpose limitation and a **right to contest** before rejection. Courts have ordered platforms to re-analyze registrations when a clean certidão is presented. ([SciELO](https://www.scielo.br/j/rdp/a/ymM4bLrL5N4nHPLcHYdFXSH/?lang=pt), [Doutor Multas – apontamento Uber](https://doutormultas.com.br/apontamento-criminal-uber/))
- **Recommendation:** for MVP, ask drivers to *self-upload* the PF certidão (user-initiated, consent-based, validated via PF's validator), keep only "apresentada em DD/MM, válida até DD/MM" and not the content; define in the policy which findings block a driver (e.g., final convictions for crimes against persons / sexual crimes / DUI) and provide an appeal channel.

---
