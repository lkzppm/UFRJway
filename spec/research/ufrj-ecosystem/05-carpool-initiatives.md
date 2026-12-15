> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › §5. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline (the "Source:" lines and links); the full list is [sources.md](sources.md).

## 5. Existing carpool initiatives at UFRJ

### 5.1 Caronaê (the direct precedent)

**Origin and funding**
- Won 1st place in the "Concurso Soluções Sustentáveis" of the **Fundo Verde/UFRJ 2014**; team from Politécnica, COPPE and FAU (architecture, communication, environmental/civil/materials/computer engineering); mentored by Prof. Ronaldo Balassiano (PET/COPPE); development started March 2015 by Computer Science students. Sources: https://coppe.ufrj.br/planeta-coppe/alunos-lancam-aplicativo-para-estimular-o-uso-compartilhado-de-veiculos-no-campus-da-ufrj/ , https://fundoverde.ufrj.br/en/mobilidade/ , https://www.researchgate.net/publication/341294768_Caronae_gerenciamento_da_mobilidade_urbana_na_UFRJ
- Launched **4 Apr 2016** (start of 2016.1), Android first, iOS later; free. Sources: https://agenciabrasil.ebc.com.br/pesquisa-e-innovacao/noticia/2016-04/universitarios-lancam-aplicativo-para-compartilhamento-de , https://exame.com/tecnologia/universitarios-lancam-aplicativo-para-compartilhar-caronas/ , https://www.geografia.ufrj.br/aplicativo-de-caronas/

**How it verified students**
- Access "integrated with UFRJ databases", restricted to "students, teachers and employees"; user supplies CPF and the system checks the UFRJ registration; partnership with the TIC superintendence. Sources: https://prefeitura.ufrj.br/2016/02/prefeitura-da-ufrj-apoia-sistema-de-caronas-criado-por-alunos-para-cidade-universitaria/ , https://coppe.ufrj.br/planeta-coppe/alunos-lancam-aplicativo-para-estimular-o-uso-compartilhado-de-veiculos-no-campus-da-ufrj/
- Technically (open-source `caronae-ufrj-authentication`, PHP, GPL-3.0): user is redirected to the **UFRJ Intranet CAS** (phpCAS); after login the service queries **SIGA** (internal search endpoint) for `nome`, `nomeCurso`, `situacaoMatricula`, `nivel`, `alunoServidor`, `urlFoto`; maps to `name`, `id_ufrj` (IdentificacaoUFRJ), `course`, `profile` (Servidor / Graduação / Mestrado…), `profile_pic_url`; posts to the Caronaê API which returns a temporary token; redirects to the app. Sources: https://github.com/caronae/caronae-ufrj-authentication , https://raw.githubusercontent.com/caronae/caronae-ufrj-authentication/master/src/Caronae/UFRJ/SigaService.php , https://github.com/caronae/caronae-ufrj-authentication/blob/master/src/Caronae/SigaToCaronaeAdaptor.php
- Multi-institution model via `caronae-sdk-php`: each institution gets an ID/password and calls `authorize()` with name, course, institutional id, profile level, photo. Source: https://github.com/caronae/caronae-sdk-php
- Facebook integration showed mutual friends for trust. Source: https://www.ecycle.com.br/caronae-universitarios-lancam-aplicativo-para-compartilhamento-de-caronas/

**Product design**
- Feed of ride offers (origin, destination, driver), in-app chat, **10 physical carpool pickup points** on campus installed by the Prefeitura Universitária near parking accesses; destination zones Norte, Sul, Oeste, Centro, Grande Niterói, Baixada (plus free-text). Sources: https://prefeitura.ufrj.br/2016/02/prefeitura-da-ufrj-apoia-sistema-de-caronas-criado-por-alunos-para-cidade-universitaria/ , https://coppe.ufrj.br/planeta-coppe/...
- Pre-launch survey of 701 students: 53% already used rides, 81% would trust a dedicated app; ~7,000 students already in informal ride systems (social networks/WhatsApp). Source: https://coppe.ufrj.br/planeta-coppe/alunos-lancam-aplicativo-para-estimular-o-uso-compartilhado-de-veiculos-no-campus-da-ufrj/

**Traction**
- Two months after launch: 8,831 registered users, 2,642 shared trips, average 3.0 occupants/vehicle (ENEDS 2016 paper by Igor Andrade Rocha, Manuel F. Meyer, Michel Balassiano, Ronaldo Balassiano). Source: https://anais.eneds.org.br/index.php/eneds/article/view/419
- Six-month figures (IM extension page): 9,282 registered, 646 drivers, 7,527 rides (~60/day), 1,872 distinct riders. Source: http://www.im.ufrj.br/index.php/pt/extensao/projetos-e-parcerias/820-caronae
- 2016–2018: 12,000 users, 6,000 rides (Fundo Verde); >16,000 users overall; GitHub org claims ">15,000 students"; **>70,000 rides total (~20,000/yr)** by 2020; expanded to Praia Vermelha and Macaé (Enactus UFRJ Macaé launched it there because "the only option was overcrowded buses"; login via Intranet). Sources: https://fundoverde.ufrj.br/en/mobilidade/ , https://github.com/caronae , https://caronae.org/ , https://parque.ufrj.br/programas_especiais/caronae/ , http://engenharias.macae.ufrj.br/index.php/avisos-e-noticias/166-caronae (this last page now serves gambling spam — content **unverified**, cited from search snippet only)

**Status today**
- Went offline **March 2020** (COVID) and, per the Parque Tecnológico, because of "lack of resources for server and app-store maintenance". Sources: https://caronae.org/ , https://parque.ufrj.br/programas_especiais/caronae/
- GitHub: `caronae-backend` (Laravel/PHP 7, PostgreSQL, Redis, JWT REST API, 1,027 commits, 40 stars, 17 forks, GPL-3.0) **archived 9 Oct 2022**, last push 1 Jun 2021; `caronae-android` (923 commits, Firebase FCM, Fastlane, GPL-3.0) archived 9 Oct 2022; `caronae-ios` (Swift, 20 stars, updated Jun 2022); `caronae-sdk-php` archived Apr 2023; infra repos (Terraform/AWS, Docker, Nginx) 2019. Sources: https://github.com/caronae , https://api.github.com/repos/caronae/caronae-backend , https://github.com/caronae/caronae-android
- **Revival signals:** an Extension Project of DCC-IM coordinated by Prof. Maria Luiza Machado Campos; won top score in the Parque Tecnológico "Projetos Especiais" call (R$ 49,880, 1 year) to relaunch with Park companies as pilot; a Jul 2024 hiring challenge for a front-end dev (contact caronae@dcc.ufrj.br, deadline 11 Aug 2024); a new site repo `caronae-site-novo` with 180 commits and PRs merged as recently as **18 Dec 2025** (maintainer andradenathan). caronae.org still says "restructuring and preparation for a future relaunch" with no download links. Sources: https://parque.ufrj.br/programas_especiais/caronae/ , https://github.com/caronae/desafio-tecnico-caronae-dev , https://api.github.com/repos/caronae/caronae-site-novo/commits?per_page=3 , https://caronae.org/
- Feb 2026: UFRJ and RJ state reactivated the Fundo Verde council (7 years without deliberative meetings); Caronaê cited as a flagship mobility project; >R$ 4.2 M invested in sustainable mobility. Source: https://conexao.ufrj.br/2026/02/ufrj-e-governo-do-rio-retomam-reunioes-do-conselho-do-fundo-verde-e-reforcam-agenda-de-sustentabilidade-na-cidade-universitaria/
- **Takeaway:** Caronaê is dormant but not dead; a new UFRJ-only app would compete with (or could partner with) the DCC-IM relaunch. Its GPL-3.0 code and its CAS+SIGA auth pattern are reusable references.

### 5.2 Informal groups

- Facebook group "Niterói UFRJ (Fundão)" (>850 members, drivers post offers with WhatsApp; rules: only offers, R$ 5/person) — cited in the Caronaê ENEDS paper and Geografia announcement (2016). Sources: https://anais.eneds.org.br/index.php/eneds/article/download/419/379 (via search snippet) , https://www.geografia.ufrj.br/aplicativo-de-caronas/
- 2019 account of the Niterói–Fundão carpool: Facebook groups + apps, ~R$ 7 per ride, up to five strangers, "silent etiquette". Source: https://tremdasonze.substack.com/p/desconhecido-ntimo-relatos-sobre-a-carona-niter-i-fund-o
- Historic "pontos de carona" on Fundão where drivers stopped for students (CFCH memory piece). Source: http://www.cfch.ufrj.br/index.php/decania/noticias/1370-memorias-do-movimento-estudantil-no-campus-da-praia-vermelha
- Specific current WhatsApp groups ("Carona Fundão", "Carona Solidária UFRJ", "Carona Praia Vermelha") could not be verified by web search (closed groups) — **unverified**.

### 5.3 Related programs and comparable apps

- Fundo Verde mobility portfolio: Integra UFRJ bike share (60 bikes, 8 stations, ~90,000 trips 2017–2020; new system 2022), VAM electric shuttles to the Parque Tecnológico (10,000 passengers in 2016). Source: https://fundoverde.ufrj.br/en/mobilidade/
- **RideUFF** (UFF, 2019): student carpool app verified via idUFF, cites Caronaê. Source: https://app.uff.br/riuff/bitstream/handle/1/10982/RIDEUFF_artigofinal_patrick_e_vitor.pdf?sequence=1&isAllowed=y
- No evidence of DCE/CA-run carpool apps; DCE Mário Prata activity found is about student ID cards. Source: https://www.facebook.com/dce.ufrj/posts/fa%C3%A7a-o-pedido-da-sua-carteirinha-estudantil-da-ufrja-carteirinha-estudantil-%C3%A9-o-/1054554400471786/

---
