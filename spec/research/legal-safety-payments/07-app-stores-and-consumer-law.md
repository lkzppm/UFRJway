> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §7. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the list for this section is in [sources.md, Section 7 – Stores / CDC](sources.md#section-7--stores--cdc).

## 7. App store and consumer law

### 7.1 CDC applicability

- Courts apply the CDC to ride platforms in both directions: passengers are consumers of the platform's digital service; even drivers have been treated as consumers (technical/economic vulnerability). A platform that "brings users together, sets the rules, intermediates first contact and obtains economic gain" is in the *cadeia de fornecimento*. A **free, non-profit** student platform has a stronger argument that there is no *fornecedor* (art. 3 requires remuneration — but STJ accepts *remuneração indireta*, e.g., data/ads). Assume the CDC applies and design accordingly: clear information (art. 6 III), no abusive clauses (art. 51), effective SAC/complaint channel, and remember that the STF 2025 ruling routes marketplaces to the CDC. ([STJ – CDC intermediário](https://stj.jusbrasil.com.br/noticias/2383770/stj-aplica-caso-a-caso-cdc-em-relacoes-de-consumo-intermediario), [IBIJUS](https://www.ibijus.com/blog/682-reconhecida), [Rafael Portilho – resp. civil apps](https://rafaelportilhoneves.jusbrasil.com.br/artigos/813855306/sobre-a-responsabilidade-civil-de-empresas-de-aplicativos-de-transporte))
- Decreto 7.962/2013 (e-commerce) — if any fee is charged in-app, show supplier identity/CNPJ, address, price breakdown, and a right of withdrawal where applicable (**unverified** applicability to zero-fee apps).

### 7.2 Apple App Store Review Guidelines (relevant sections)

- **3.1.3(e)/3.1.1** — physical services consumed outside the app (a ride) must **not** use In-App Purchase; use Pix/cards/Apple Pay. Booking fees for real-world services also fall outside IAP.
- **1.2 User-Generated Content** — must include filtering of objectionable content, **report mechanism with timely response, ability to block users, published contact info**.
- **5.1.1(v)** — in-app **account deletion** required; don't require personal data beyond core functionality.
- **5.1.5 Location** — use only when relevant, obtain consent; location APIs must not be used *to provide emergency services* (so the SOS button should dial 190/share location, not claim to be an emergency service).
- **4.8 Login Services** — if you offer Google/Facebook login you must also offer Sign in with Apple; **exception** if you use only your own account system or an *education/enterprise account* login — UFRJ e-mail magic-link qualifies as your own system.
- **1.4 Physical harm**, **1.5 Developer info**, **2.3.6 honest age rating**. Age rating: with UGC, chat and no unrestricted web browsing the questionnaire typically yields **13+** (social features) — Apple's 2025 scale is 4+/9+/13+/16+/18+; you can additionally set an 18+ *age assurance* gate in-app. ([Apple guidelines](https://developer.apple.com/app-store/review/guidelines/), [Apple age ratings](https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions/))

### 7.3 Google Play

- **User Generated Content policy** — accept ToS before posting UGC, define objectionable content, robust ongoing moderation, **in-app report and block for both content and users**, timely action, safeguards so monetization doesn't encourage abuse. ([Google Play UGC](https://support.google.com/googleplay/android-developer/answer/9876937?hl=en))
- **Data safety section + privacy policy** mandatory; must match actual SDK behaviour (location, photos, IDs). ([Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en), [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en))
- **IARC content rating questionnaire** mandatory (Brazil ClassInd rating derived automatically; user interaction/location sharing are disclosed as "interactive elements"); misrating → removal. Google Play's simplified scale: 12+/16+/18+ (2026). ([Content ratings](https://support.google.com/googleplay/android-developer/answer/9898843?hl=en), [Developer Program Policy](https://support.google.com/googleplay/android-developer/answer/16810878?hl=en))
- Location permission: background location requires a prominent disclosure and a declaration form; only request if the "share trip" feature truly needs it in background.
- Google Play **account deletion** requirement (web + in-app link) mirrors Apple's (**unverified** exact policy text; it exists since 2024).

### 7.4 Operating entity

- Publishing on both stores, Marco Civil art. 15 logging, STF's "legal representative in Brazil", LGPD controller identity, and any payment vendor onboarding all push toward having a **CNPJ** (e.g., a student association, a júnior empresa, or an LTDA) rather than a natural person. ANPD's small-agent regime and LC 182/2021 startup status both presuppose a legal entity.

---
