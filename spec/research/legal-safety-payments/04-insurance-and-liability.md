> Research › [UFRJway — Legal, Regulatory and Compliance Research (Brazil)](../legal-safety-payments.md) › §4. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline links; the list for this section is in [sources.md, Section 4 – Insurance / liability](sources.md#section-4--insurance--liability).

## 4. Insurance and liability

### 4.1 Does the driver's car insurance cover carpool passengers?

- Standard Brazilian auto policies cover **RCF-V (danos a terceiros)** and optionally **APP (Acidentes Pessoais de Passageiros)** — death, permanent disability, medical expenses for occupants. APP is optional for private cars and **mandatory only for professional transport** (taxi, app drivers under municipal rules, buses). ([Mutuus – seguro APP](https://www.mutuus.net/blog/seguro-app-conheca/), [Compara Online](https://www.comparaonline.com.br/seguro-de-auto/tip/acidentes-pessoais))
- Insurers generally accept that pure cost sharing does not change the "uso particular" risk profile, **but if profit is proven** they may deny the claim as undeclared commercial use ("uso comercial"/"lucros"). BlaBlaCar's own page says passengers are covered by the driver's insurance and the ToS require drivers to confirm their policy covers carpool passengers as third parties. ([BlaBlaCar – seguro de viagem](https://www.blablacar.com.br/carpool/drivers/seguro-de-viagem), [Insurtalks – falha na proteção](https://www.insurtalks.com.br/posts/falha-na-protecao-seguros-ainda-nao-acompanham-o-crescimento-das-caronas-compartilhadas), [Vida Mochileira](https://vidamochileira.com.br/blablacar-e-seguro/))
- **Product implication:** the no-profit cap is also an *insurance* safeguard. Require drivers to declare they have at least RCF-V (BlaBlaCar requires "seguro de responsabilidade civil em vigor"), recommend APP, and consider a group **APP/accident micro-policy** from an insurtech later (out of MVP scope).

### 4.2 DPVAT / SPVAT status (2025–2026)

- DPVAT charging has been suspended since 2021 (fund surplus); the DPVAT regime was legally "extinguished" and replaced by **SPVAT (LC 207/2024)**, but **LC 211/2024** blocked SPVAT charging for 2025; as of 2026 there is **no active mandatory-insurance charge and no operator/pricing for SPVAT**. Caixa still pays DPVAT-type indemnities for accidents (death, invalidity, medical) and the right to indemnity does not depend on having paid. Multiple outlets warn about fake SPVAT boletos. ([PrevDireitos](https://prevdireitos.com.br/ainda-existe-dpvat-e-o-spvat-entenda-a-situacao-do-seguro-obrigatorio-em-2025-e-2026/), [Zignet](https://blog.zignet.com.br/seguro-obrigatorio-spvat-2026-quem-paga-quanto-e-regras/), [Consulta de Placa](https://consultadeplaca.net/blog/spvat-dpvat-2026-acabou-explicacao-completa)) — exact LC numbers **unverified**.

### 4.3 Civil liability — driver

- **STJ Súmula 145**: in *transporte desinteressado, de simples cortesia*, the driver is liable to the passenger only for **dolo ou culpa grave**. But CC art. 736 §ú says transport is not gratuitous if the driver gets *vantagens indiretas*; some authors argue cost-shared rides are therefore not "cortesia" and the driver answers for ordinary negligence (subjective liability, art. 927), not the strict liability of a transport contract (art. 734). Case law is split; several appellate decisions apply Súmula 145 to app caronas. ([STJ Súmula 145](https://scon.stj.jus.br/SCON/sumstj/doc.jsp?livre=%22145%22.num.&b=SUMU&p=false&l=10&i=1&operador=E&ordenacao=-%40NUM), [AHO Advogados](https://aho.adv.br/blog/artigos/de-carona-com-o-blablacar-de-quem-e-a-responsabilidade-por-danos/), [PUCRS repositório](https://repositorio.pucrs.br/dspace/handle/10923/27523))

### 4.4 Civil liability — platform

- **STF, RE 1.037.396 (Tema 987) and RE 1.057.258 (Tema 533), judged 26 Jun 2025, acórdão published 6 Nov 2025**: art. 19 Marco Civil declared *progressively/partially unconstitutional*. Four regimes: (1) honor crimes still need a court order; (2) general notice-and-takedown for unlawful content after extrajudicial notice; (3) presumed liability for paid ads/boosted content; (4) systemic duty of care for grave crimes (terrorism, child abuse, hate, **gender-based violence**, etc.). Private messaging keeps art. 19 protection. **Marketplaces are governed by the CDC, not art. 19.** All providers must have a **legal representative in Brazil**, publish transparency reports, offer notification/complaint channels and due process in moderation. For UFRJway, the relevant parts are: (a) handle reports of harassment/threats in chat promptly (regime 2/4), (b) keep a complaint channel, (c) as an intermediation platform you will likely be treated as a *fornecedor na cadeia de consumo* under the CDC rather than a neutral host. ([STF notícia](https://noticias.stf.jus.br/postsnoticias/stf-define-parametros-para-responsabilizacao-de-plataformas-por-conteudos-de-terceiros/), [Conjur 26 Jun 2025](https://conjur.com.br/2025-jun-26/supremo-fixa-tese-sobre-responsabilizacao-de-plataformas-por-conteudo-de-usuarios/), [Conjur 7 Nov 2025](https://conjur.com.br/2025-nov-07/supremo-publica-acordao-de-julgamento-sobre-marco-civil-da-internet/), [JusDocs summary](https://jusdocs.com/blog/responsabilidade-civil-plataformas-digitais-stf-art-19-marco-civil-internet))
- Doctrine argues a carona platform may be **solidarily liable** under CDC arts. 7 §ú, 14 and 25 (theory of business risk) when it profits from intermediation; the fewer commercial signals (fees, fare-setting, dispatch), the stronger the "mere intermediary" defense. ([AHO Advogados](https://aho.adv.br/blog/artigos/de-carona-com-o-blablacar-de-quem-e-a-responsabilidade-por-danos/))
- **PL 2445/23-type bills** in Congress propose solidary liability of transport apps for drivers' crimes — not law, monitor. ([Câmara](https://www.camara.leg.br/noticias/1153624-projeto-estabelece-responsabilidade-solidaria-de-aplicativos-de-transporte-por-crimes-cometidos-por-motoristas/))

### 4.5 ToS clauses to mirror (from BlaBlaCar pt-BR)

- Platform is an intermediary and **"não é parte em qualquer acordo celebrado entre si e os outros Membros"**; no responsibility for trip execution, cancellations or member behaviour (CDC caveat: such exclusions are *not* enforceable against consumers in Brazil, art. 51 I, so word them as *descriptions of role*, not exclusions).
- 18+ only; one account per person; accurate information.
- Driver duties: valid CNH, **RCF insurance in force**, vehicle legally registered and in good condition, obey traffic law, no alcohol/drugs, ≤ seat capacity.
- No profit rule with algorithmic cap; driver bears own share.
- Cancellation/no-show policy (BlaBlaCar: full refund >24h, 50% <24h, 0 within 30 min).
- Prohibited conduct: false info, harassment, weapons/illegal items, discrimination; suspension rights.
- Recommended extra clauses for UFRJway: "cost-sharing is not a transport service; the driver is not a professional transporter"; emergency-number guidance; data-sharing with authorities on court order; UFRJ is not a party and does not endorse/operate the app (avoid implying institutional liability).
([BlaBlaCar ToS](https://legal.blablacar.com/pt-br/terms-and-conditions/))

---
