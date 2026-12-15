> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §2. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the list for this section is in [sources.md, Section 2 – LGPD / Marco Civil](sources.md#section-2--lgpd--marco-civil).

## 2. LGPD (Lei 13.709/2018) and Marco Civil obligations

### 2.1 Legal bases (art. 7 and art. 11)

| Processing | Suggested base | Notes |
|---|---|---|
| Account, profile, trip matching, messaging | **Execução de contrato** (art. 7 V) | Core service; no consent needed. |
| Institutional e-mail verification | Execução de contrato | UFRJ e-mail itself is personal data; store hash/verified flag. |
| Real-time location during a trip | Execução de contrato + **consentimento** for OS permission; **legítimo interesse** (art. 7 IX) for safety features | Geolocation is personal data (not per se sensitive) but can reveal sensitive inferences; ANPD's 2024 Legítimo Interesse guide requires a documented **teste de balanceamento** (finalidade → necessidade → balanceamento/salvaguardas). ([ANPD guia](https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-lanca-guia-orientativo-sobre-legitimo-interesse), [Data Privacy Br](https://www.dataprivacybr.org/guia-do-legitimo-interesse-orientacoes-da-anpd/)) |
| CNH photo / document images | Execução de contrato or **consentimento específico e destacado** (art. 11) if biometric matching is used | A CNH image contains a photo; if you run **face matching (selfie vs CNH)** you process **biometric data = sensitive** (art. 5 II / art. 11). ANPD has a Technical Note 23/2025 on biometrics and a resolution expected in 2026 (**unverified**). ([Confidata](https://confidata.com.br/blog/lgpd-dados-biometricos-reconhecimento-facial-digital), [ANPD tomada de subsídios](https://www.gov.br/participamaisbrasil/ts-dados-biometricos)) |
| Gender (for women-only filter) | **Consentimento** (self-declared, optional field) | Gender is not on LGPD's sensitive list, but "vida sexual" and inferences are; treat as optional, user-controlled. |
| Criminal background | **Consentimento específico e destacado** (treated as sensitive by doctrine) | See §3.6. |
| Fraud prevention, abuse/ban records | Legítimo interesse (art. 7 IX) + art. 7 X (proteção ao crédito is not applicable) | Keep a balancing test on file. |
| Emergency contact / share-trip | Consent of the user; legitimate interest re: the third party contact | Inform the contact minimally. |

### 2.2 Minors (students under 18)

- LGPD **art. 14**: processing of children's/adolescents' data must be in their *best interest*; parental consent is mandated for **crianças (<12)**. For **adolescentes (12–17)**, the **ANPD Enunciado (24 May 2023)** says processing may rely on any art. 7/11 base, provided the best interest prevails and is assessed case by case. ([ANPD notícia](https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-divulga-enunciado-sobre-o-tratamento-de-dados-pessoais-de-criancas-e-adolescentes), [Conjur](https://conjur.com.br/2023-nov-17/tratamento-de-dados-de-criancas-e-adolescentes/), [Machado Meyer](https://www.machadomeyer.com.br/pt/inteligencia-juridica/publicacoes-ij/direito-digital/nova-regra-de-tratamento-de-dados-de-criancas-e-adolescentes))
- **Recommendation:** restrict to 18+ (drivers must be 18+ anyway to hold a CNH; passengers under 18 raise ECA/guardianship issues and BlaBlaCar/Uber both require 18+ or guardian-managed teen accounts). If 17-year-old freshmen must be admitted as passengers, require guardian consent flow and a best-interest assessment; using minors' data also disqualifies "pequeno porte" flexibilities (see 2.4).

### 2.3 Data subject rights, retention, deletion

- Rights (art. 18): confirmation, access, correction, anonymization/blocking/deletion, portability, information on sharing, revocation of consent. Apple also requires **in-app account deletion** (Guideline 5.1.1(v)). ([Apple guidelines](https://developer.apple.com/app-store/review/guidelines/))
- Retention: keep only for the purpose (art. 15/16); exceptions for legal obligations and *exercício regular de direitos* (e.g., keep trip/dispute records for the civil limitation period; common practice 3–5 years for dispute evidence — **unverified** as a rule). Location traces: purpose-limit, aggregate/anonymize after a short window (industry practice cited: ≤12 months). ([Jetimob LGPD/geo](https://www.jetimob.com/blog/geolocalizacao/), [Parceria Jurídica](https://parceriajuridica.com.br/lgpd-no-rastreamento-veicular-limites-consentimento-e-risco/))
- **Marco Civil art. 15**: an application provider *constituído como pessoa jurídica com fins econômicos* must keep **registros de acesso a aplicações** (date/time, IP, session start/end) under secrecy for **6 months**; authorities can request extension; disclosure only by court order (art. 10). If the app is run as a non-commercial student project by natural persons, art. 15 does not apply by default, but a court can order retention (§1). Note the conflict debated post-STF between 6-month logs and LGPD minimization. ([Modelo Inicial – art. 15](https://modeloinicial.com.br/lei/L-12965-2014/marco-civil-internet/art-15), [Conjur Aug 2025](https://www.conjur.com.br/2025-ago-27/incoerencia-dos-prazos-de-guarda-de-dados-no-marco-civil-o-conflito-nao-solucionado-pelo-stf/))

### 2.4 Governance: DPO, records, incidents, small-agent regime

- **Encarregado (DPO)**: LGPD art. 41. **Resolução CD/ANPD 2/2022** exempts *agentes de tratamento de pequeno porte* (ME/EPP, startups per LC 182/2021, non-profits, natural persons) from appointing one and gives simplified records + doubled deadlines — **but not if processing is "alto risco"**, which includes large-scale or rights-affecting processing combined with sensitive data, children's data, innovative tech, or surveillance of public areas. Face-matching + continuous geolocation likely pushes the app into high-risk; plan to appoint an encarregado (can be a student/founder; contact must be published) and keep a **ROPA** (registro de operações). ANPD's 2024 Guia do Encarregado adds detail. ([ANPD Resolução 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022), [Tozzini Freire – guia encarregado](https://tozzinifreire.com.br/boletins/novo-guia-da-anpd-sobre-o-encarregado))
- **Security incidents — Resolução CD/ANPD 15/2024**: notify ANPD and affected titulares within **3 business days** of becoming aware (small agents: doubled), keep an incident register ≥5 years. ([ANPD Res. 15/2024 via ABRAPP](https://www.abrapp.org.br/legislacao/resolucao-cd-anpd-no-15-de-24-de-abril-de-2024/), [Confidata](https://confidata.com.br/blog/comunicacao-incidente-seguranca-anpd))
- **RIPD (DPIA)** — recommended for geolocation + biometrics; ANPD can demand it (art. 38).

### 2.5 Privacy policy content (minimum)

Identity/contact of controller and encarregado; data collected per feature (e-mail, name, photo, CNH, plate, location, chat, ratings, device/IP logs); purposes and legal base for each; sharing (cloud providers, KYC vendor, payment provider, university if any, authorities on court order); international transfer (US cloud → ANPD Resolução 19/2024 standard clauses — **unverified** number); retention per category; rights and how to exercise; cookies/SDKs; children policy; changes/versioning. Must match Apple privacy labels and Google Play **Data safety** form. ([Google Play Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en), [Usemobile LGPD apps](https://usemobile.com.br/lgpd/))

### 2.6 Sharing with UFRJ

- UFRJ is a public entity. **LGPD art. 26 §1** forbids the public sector from transferring personal data from its databases to private entities except (i) decentralized execution of a public activity, (ii) publicly accessible data, (iii) legal provision or **contract/convênio** (which must be communicated to ANPD), (iv) fraud prevention / protection of the titular. **Art. 27** requires ANPD notice and generally the titular's consent for public→private sharing. So: a "does this e-mail belong to an active student?" API from UFRJ needs a convênio + user consent; the simpler path is **e-mail-domain verification + optional student-ID (carteirinha/SIGA screenshot) upload** with no data flowing from UFRJ. Conversely, sharing *your* users' data with UFRJ (e.g., incident reports) needs a documented base (consent or legal obligation). ([LGPD art. 26](https://lgpd-brasil.info/capitulo_04/artigo_26), [LGPD art. 27](https://lgpd-brasil.info/capitulo_04/artigo_27))

---
