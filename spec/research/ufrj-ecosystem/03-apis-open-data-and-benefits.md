> Research › [UFRJ Carpooling App – Background Research](../ufrj-ecosystem.md) › §3. The report's date, scope and labels (such as **unverified**) are set at the top of that file.
> Sources: inline (the "Source:" lines and links); the full list is [sources.md](sources.md).

## 3. Public APIs, open data, enrollment verification, student ID, transport benefits

### 3.1 Open data / APIs

- **dados.ufrj.br** is a CKAN portal ("Impulsionado por CKAN", CKAN API link) but currently lists **zero datasets** (1 organization, 10 groups). Source: https://dados.ufrj.br/
- A CKAN portal for the CHS (Centro de Ciências Humanas e Sociais?) exists at https://dadosabertos.ch.ufrj.br/ (TLS certificate error on fetch; contents **unverified**).
- No public SIGA API. Caronaê's authentication service consumed an internal, **Elasticsearch-style SIGA search endpoint** (env `SIGA_SEARCH_URL`, query `q=IdentificacaoUFRJ:{id}`, response `hits.hits[0]._source` with `nome`, `nomeCurso`, `situacaoMatricula` (regex `ativ[ao]`), `nivel`, `alunoServidor`, `urlFoto`) — network-restricted, no public auth. Sources: https://raw.githubusercontent.com/caronae/caronae-ufrj-authentication/master/src/Caronae/UFRJ/SigaService.php , https://github.com/caronae/caronae-ufrj-authentication/blob/master/src/Caronae/SigaToCaronaeAdaptor.php

### 3.2 Enrollment verification documents

- Students self-issue "declaração de matrícula ativa / cotista / bolsista" via SIGA/Portal; these carry an electronic signature/authentication code. Source: https://direito.ufrj.br/wp-content/uploads/2020/04/EMISS%C3%83O-DE-DOCUMENTOS.pdf
- UFRJ has a **public document-authenticity checker** at https://gnosys.ufrj.br/Documentos/autenticacao covering ~15 certificate types (regular enrollment, enrollment with period, post-grad, completion, bolsista, social name, "university transit pass eligibility", etc.). It is a web form, **no documented API**. Source: https://gnosys.ufrj.br/Documentos/autenticacao
- Possible product use: ask the user to upload the PDF declaration or type its code, then (manually or via scraping — legal/ToS **unverified**) validate at gnosys. Prefer email-code verification plus optional declaration upload.

### 3.3 Student ID card

- Student IDs are now **digital only**, shown in the "Portal Aluno UFRJ" app after the student uploads a 3x4 photo (≤100 KB) on the web portal. Sources: https://www.cartadeservicos.ufrj.br/servico/405 , https://sites.google.com/a/ppgi.ufrj.br/alunosppgiufrj/carteirinha-foto-no-siga , https://apps.apple.com/br/app/portal-aluno-ufrj/id1478665826
- DCE Mário Prata also sells the DNE/meia-entrada card (https://meiaentradaestudantil.com.br/dce_ufrj). Not useful for verification.

### 3.4 Transport benefits (Bilhete Único Universitário / RioCard / Jaé)

- RioCard Universitário (municipal gratuity): eligible are quota students, ProUni, or per-capita family income ≤ 1 minimum wage; 4 trips/day, 76 trips/month; **municipal buses, BRT, VLT only — not train, metro, ferry or intermunicipal**. Source: https://ahoradodinheiro.com.br/gratuidades/gratuidade-cartao-riocard-universitario/
- UFRJ PR-7 instructs quota students to print the "declaração de cotista" from SIGA (Serviços → Relatórios → Certidões → Cotista) to apply; UFRJ sends rosters to SMTR. Sources: https://xn--polticasestudantis-jyb.ufrj.br/index.php/135-bilhete-unico-universitario-passe-livre , https://politicasestudantis.ufrj.br/index.php/368-comunicado-bilhete-unico-universitario
- **Jaé** (Rio's new digital fare system) offers "Jaé Gratuidade" for university students under the same municipal rules: upload docs incl. a university declaration ≤60 days old, answer in 10 days, 76 trips/month, QR code or card; works on municipal buses, BRT, VLT, vans; **not Metro or SuperVia**. Source: https://www.jae.com.br/gratuidade/estudantes-e-universitarios/ , https://www.jae.com.br/
- UFRJ's own **Auxílio Transporte (DAE/PR-7)**: Intermunicipal R$ 380 (one-off), Municipal 1 (Duque de Caxias campus) R$ 200/month, Municipal 2 (Macaé) R$ 100/month; only 1 in 4 applicants reportedly receive it. Sources: https://cartadeservicos.ufrj.br/servico/282 , https://www.pitacosufrj.com/post/o-custo-do-acesso-%C3%A0-universidade
- Programa de Ações Afirmativas: the "cotista" declaration in SIGA is the concrete artefact; no API.

---
