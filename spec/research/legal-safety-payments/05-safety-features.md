> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §5. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the list for this section is in [sources.md, Section 5 – Safety](sources.md#section-5--safety).

## 5. Safety features — expected and required

### 5.1 Statutes checked

- **"Lei 14.597/2023"** — the number the brief cites appears to be the **Lei Geral do Esporte** (14 Jun 2023), unrelated to ride-hailing (**unverified**: planalto fetch failed). The *camera-in-car* obligation that circulates online is **Salvador municipal Lei 9.887/2025** (interior camera ≥1080p, 32 GB card, company pays/reimburses), not federal. ([BNews](https://www.bnews.com.br/noticias/politica/nova-lei-em-salvador-obriga-instalacao-de-cameras-em-carros-de-aplicativo-veja-regras.html), [O Povo](https://www.opovo.com.br/trends/lei-aprovada-obriga-motoristas-de-aplicativo-a-mudarem-seus-carros-e-fazer-novas-instalacoes/))
- No federal "Lei da Carona". No federal statute mandates SOS buttons; municipal Rio OTT decree requires complaint/rating mechanisms for *remunerated* apps.
- **Rio State Lei 11.160/2026 (17 Apr 2026)** — state policy against abuse of women in collective transport, **app transport and taxis**: driver protocols (assist victim, call authorities), training, DETRO complaint channel. Aimed at professional drivers; not directly applicable to carona but a good template for in-app guidance. ([Agência Brasil](https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2026-04/rio-tera-lei-contra-abuso-mulheres-no-transporte-coletivo), [CNN](https://www.cnnbrasil.com.br/nacional/sudeste/rj/rj-aprova-lei-contra-abuso-a-mulheres-em-transportes-publicos/))
- **Rio State Lei 9.996/2023** (program to prevent violence against women in transport apps) and **PL 26/23** (approved 1st round May 2026: transparency report on violence against women, in-app banner "violência contra a mulher é crime"). ([Diário do Rio](https://diariodorio.com/aplicativos-de-transporte-terao-que-criar-canal-informativo-e-exibir-dados-de-violencia-contra-mulheres))

### 5.2 Women-only option — legal considerations

- **99 Mulher / 99 Mais Mulheres** (since Mar 2021, nationwide) lets female drivers accept only female passengers; gender is verified "by documents registered" plus a new facial check; 99 reported −5% harassment per million rides. **Lady Driver** (SP/RJ) is a women-only app licensed by São Paulo city. Uber added a "motorista mulher" preference for passengers in 2026 (limited hours). No court decision striking these down was found; they are framed as safety/affirmative measures. Under Brazilian law, sex-based differentiation is lawful when it is a proportionate protective measure (cf. women-only train cars in Rio/SP established by state law). ([TechTudo](https://www.techtudo.com.br/noticias/2021/03/motorista-mulher-da-99-pode-receber-corridas-somente-de-passageiras.ghtml), [99 Mais Mulheres](https://99app.com/seguranca/99-mais-mulheres/), [Lady Driver](https://www2.ladydriver.com.br/), [EM – Uber motorista mulher 2026](https://www.em.com.br/gerais/2026/03/7375099-uber-passageiras-podem-escolher-motorista-mulher-mas-horario-e-limitado.html), [Canaltech](https://canaltech.com.br/apps/quais-sao-os-apps-de-transporte-que-permitem-escolher-uma-motorista-mulher/))
- **Design guidance:** make it an *opt-in preference* ("prefiro viajar só com mulheres"), self-declared gender with an optional verification step, applied symmetrically (women drivers can restrict to women passengers; women passengers can filter women drivers). Do not expose the filter as a general "exclude men" mechanism for other purposes; document the safety rationale (LGPD balancing test + anti-discrimination note). Consider "não-binárie" handling and a policy for trans users consistent with Rio State anti-discrimination law (**unverified** specifics).

### 5.3 Rio-specific context

- Fundão is bordered by Linha Vermelha/Linha Amarela and Complexo da Maré; on 26 Nov 2025 a police operation closed Linha Amarela and bullets hit classroom F2018 (CCMN), suspending classes. Students already organize informal paid rides to avoid 2-hour bus journeys. ([Terra](https://www.terra.com.br/noticias/panico-no-rio-tiroteio-bloqueia-a-linha-amarela-e-interrompe-aulas-na-ufrj,d9190bd24678c191e635ff808c6d86b87u29d2k6.html), [Mix Vale](https://www.mixvale.com.br/2025/11/26/tiroteio-na-vila-do-joao-atinge-sala-da-ufrj-e-fecha-linha-amarela-no-rio-de-janeiro/), [Trem das Onze](https://tremdasonze.substack.com/p/desconhecido-ntimo-relatos-sobre-a-carona-niter-i-fund-o))
- **Campus security contacts (Prefeitura Universitária UFRJ):** DISEG Fundão **(21) 97380-2554**; DISEG Praia Vermelha **(21) 99207-4042**; **CCO 24h WhatsApp (21) 99871-1621**; Corpo de Bombeiros Ilha do Fundão (21) 2334-6431 / 2334-6433; 37ª DP (21) 3399-6370 / 2334-6308; Polícia Federal plantão (21) 2203-4000; Ouvidoria UFRJ (21) 3938-1619. ([PU-UFRJ telefones úteis](https://prefeitura.ufrj.br/home-da-seguranca/telefones-uteis/), [PU-UFRJ segurança](https://prefeitura.ufrj.br/home-da-seguranca/), [Nota Dez 2024](https://prefeitura.ufrj.br/2024/12/nota-sobre-seguranca-na-cidade-universitaria/))
- **Public emergency numbers:** **190** Polícia Militar; **192** SAMU; **193** Bombeiros; **180** Central de Atendimento à Mulher (24h, free; WhatsApp (61) 9610-0180); **197** Polícia Civil (national number; in RJ use Disque Denúncia); **100** Disque Direitos Humanos; **Disque Denúncia RJ (21) 2253-1177** / 0300-253-1177 / app (anonymous). ([Ligue 180](https://www.gov.br/mdh/pt-br/ligue180), [Disque Denúncia](https://www.disquedenuncia.org.br/page/sobre), [PU-UFRJ](https://prefeitura.ufrj.br/home-da-seguranca/telefones-uteis/))

### 5.4 Feature checklist (market baseline; also what app stores expect)

- Verified profiles (UFRJ e-mail, photo, driver docs badge), ratings and written reviews after each trip.
- **SOS button** → dials 190 and sends live location + trip data to a trusted contact; optional silent alert to app ops.
- **Share trip** (live link with plate, driver name, ETA) to a contact; auto-share option for night trips.
- **Report & block** (required by Apple 1.2 and Google Play UGC policy), with SLA; ban list; safety team contact.
- **Women-only preference** (5.2).
- In-app masked chat (no phone numbers until confirmed), pickup at well-lit "pontos de encontro" (CT, Reitoria, Letras, Praia Vermelha) rather than arbitrary addresses at night.
- Trip start/end confirmation, route deviation detection (later).
- In-app emergency directory (5.3) and a "código de conduta" screen at signup; Rio Lei 11.160/2026-style guidance for witnesses of harassment.
- Cost-sharing calculator and comprovante de rateio for blitz situations.

---
