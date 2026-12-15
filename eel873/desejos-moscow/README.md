# Quais os desejos de suas partes interessadas? Priorização MoSCoW do UFRJway

> **Versão em PDF (relatório da entrega):** [EEL873_2026-2_Desejos-MoSCoW-UFRJway.pdf](EEL873_2026-2_Desejos-MoSCoW-UFRJway.pdf)

**EEL873 — Engenharia de Software** · 2026/2 · turma 15208 · Prof. Geraldo Xexéo (COS/UFRJ)

**Grupo P**

| Integrante | DRE |
|---|---|
| Julio Cesar Menescal | 124023615 |
| Eduardo Martins | 124163423 |
| Lucas Pereira Pacheco de Medeiros | 126436084 |

Projeto: **UFRJway**, app de carona entre pessoas da comunidade UFRJ, com rateio dos custos reais da viagem e sem lucro para quem dirige ([spec/04][s04]).

## Sumário

1. [Enunciado](#enunciado)
2. [Método e limitações](#metodo)
3. [Critério MoSCoW](#criterio)
4. [Resumo por parte interessada](#resumo)
5. [Classificação em relação a todos os usuários](#usuarios)
6. [Desejos por parte interessada](#desejos)
7. [Conflitos e como a priorização os trata](#conflitos)
8. [Escopo Must consolidado do MVP](#must)
9. [Referências](#referencias)

Arquivo com todas as linhas: [`desejos-moscow.csv`](desejos-moscow.csv).

<a id="enunciado"></a>
## 1. Enunciado

> Faça uma investigação e descubra 5 desejos de suas partes interessadas em relação ao software necessário. Em relação a todos os usuários, classifique usando o método MoSCoW. Isso deve estar no GitHub.

O enunciado no Moodle cita a "Livraria Resolve" por erro; o professor orientou que os trabalhos do projeto são sempre sobre o projeto do grupo.

**Leitura adotada.** As partes interessadas são as **17 da planilha T1** entregue pelo grupo (`EEL873_2026-2_Partes-Interessadas_Grupo-P.xlsx`), com os mesmos nomes. Para cada uma há **5 desejos em relação ao software**, num total de **85**. Todos recebem uma classe MoSCoW. A seção 5 destaca o que o enunciado pede por último: a classificação dos desejos **dos usuários do sistema** (Passageiro, Motorista, Servidores/Docentes e Administrador).

<a id="metodo"></a>
## 2. Método e limitações

Parte interessada é quem pode afetar, ser afetado ou perceber que será afetado pelo projeto (deck 13, slide 8). Usuários têm **objetivos** (o que fazem com o sistema); usuários e demais partes têm **interesses** (o que esperam que o sistema mude) (deck 13, slide 15). Os desejos abaixo cobrem os dois.

**Formato.** Cada desejo é uma história do usuário, *Como [papel] desejo [objetivo] para [razão]* (deck 30, slide 13), no mesmo formato da aba TX da T1. A história é negociável: é um desejo, ponto de partida para a conversa (INVEST, deck 30, slide 39). Cada desejo tem um ID `SIGLA-NN` que o liga à parte interessada.

**Técnicas e fontes** (técnicas de elicitação do deck 29, slide 46):

| Origem | O que significa | Técnica | Desejos |
|---|---|---|:-:|
| **T1** | Declarado na planilha T1: colunas *Necessidades* e *Motivações* ou uma das 3 histórias da aba TX. | Análise de partes interessadas do grupo | 17 |
| **Formulário** | Pedido ou queixa de usuários potenciais nas respostas ao formulário de opinião da landing (146 respostas, 24 a 30/11/2026), lidos na análise agregada de [`spec/research/landing-opinions.md`][form] (achados F1–F12) e nas decisões de [`spec/11` §1, parte 2][s11-1b] (itens A–D). | Questionário | 10 |
| **Documental** | Decorre de documento: especificação do repositório, lei ou regra de loja de aplicativos (como resumidas em [`spec/05`][s05-1]). | Centrada em documento | 42 |
| **Hipótese** | Hipótese de elicitação do grupo, sem fonte que a declare. **Precisa ser validada com a parte.** | — | 16 |

**Papel no sistema.** Os desejos de partes que usam o app levam o papel canônico: Passageiro, Motorista ou Administrador. A T1 não tem uma parte "Administrador": o papel é exercido no piloto pela Equipe de Desenvolvimento e por voluntários do DCE (persona Ana, [04 §2][s04]). Por isso os desejos de administrador aparecem em ED-03, ED-04 e DC-03.

**Limitações.**

- **Nenhuma parte interessada institucional foi entrevistada.** Os desejos de Reitoria, DISEG, TIC, Prefeitura Universitária, Encarregado de LGPD, Fundo Verde, DCC-IM, SMTR e DETRO-RJ e lojas são documentais ou hipóteses. Devem ser validados primeiro os das partes com poder alto na T1: Reitoria UFRJ, TIC / UFRJ, Prefeitura Universitária, SMTR e DETRO-RJ e Encarregado de LGPD.
- **O formulário é uma amostra de conveniência**, não uma pesquisa da UFRJ: dos que informaram a unidade, 77,5% são do CT; 84,9% das respostas são de graduação; só 5 são de docentes ou técnicos ([`landing-opinions.md` §1][form]). Os desejos de Servidores/Docentes não têm base empírica própria.
- **Desejos com origem T1 ou Documental também são leitura do grupo.** A T1 dá a necessidade em uma linha; a história detalhada é nossa.
- **A classe é prioridade, não estado de implementação.** Um Must pode ainda não estar construído (por exemplo, as telas de administração, [06 §1][s06-1]).
- **Há muitos Must (48 de 85).** Isso reflete duas coisas: o escopo Must de [04 §3][s04] é amplo, e várias partes pedem o mesmo requisito com palavras diferentes. Consolidados, os Must viram 17 requisitos ([seção 8](#must)). O MVP não precisa ter todos os Must no primeiro ciclo: eles são entregues em ciclos (deck 11, slide 11).
- **Prioridades mudam** (deck 11, slide 26). A classificação vale para o spec de 14/12/2026.

<a id="criterio"></a>
## 3. Critério MoSCoW

Definição usada (deck 11, slide 10, a partir do IIBA): **Must have**, o que precisa existir para o produto ser útil (fator crítico de sucesso); **Should have**, o que deveria ter; **Could have**, o que poderia ter; **Won't have**, o que não terá. Won't vale *desta vez*: pode voltar numa versão futura.

**Horizonte:** o **MVP do piloto no campus da Cidade Universitária (Fundão)**, a fase 1 do roadmap, com lançamento restrito a 2 ou 3 unidades ([11 §1][s11-1a]). A régua é o escopo de [`spec/04-product-spec.md` §3][s04]:

| Classe | Regra aplicada | Situação no spec |
|---|---|---|
| **M — Must** | Sem isso o piloto não funciona, é ilegal ou não pode ser publicado. | "Must have" de 04 §3, requisito de 04 §5 sem marca de "later", ou obrigação legal ou de loja que o spec 05 exige para o MVP. |
| **S — Should** | Importante e esperado, mas o piloto entrega valor sem isso ou tem um contorno. | "Should have (v1.1)" de 04 §3, ou item com prioridade Should nas mudanças de 11 §1. |
| **C — Could** | Desejável, de impacto menor ou que só rende com uso acumulado. | Item "Later" sem dependência externa, ou desejo compatível com o produto que o spec não prevê. |
| **W — Won't (desta vez)** | Fora desta versão de forma explícita. | "Explicitly out of scope" de 04 §3; item "Later" que depende de convênio, parceria ou acordo externo; ou desejo que conflita com uma regra do produto ou com a lei. |

Dois ajustes da teoria vista em aula (deck 11, slide 14): **(1)** a prioridade não é só do usuário, também vem de governo, patrocinador e equipe, por isso as partes não usuárias também são classificadas; **(2)** dependências herdam prioridade: um requisito custodial, como a fila de revisão de documentos (ED-03), herda o Must do selo de motorista verificado. Os desejos do Prof. Xexéo tratam da entrega da disciplina, não do app; a classe deles é a que a entrega exige.

<a id="resumo"></a>
## 4. Resumo por parte interessada

| Parte interessada (T1) | Poder (T1) | Engajamento (T1) | Papel no sistema | M | S | C | W |
|---|---|---|---|:-:|:-:|:-:|:-:|
| [PE — Passageiro Estudante](#pe) | Baixo | Desconhece | Passageiro | 4 | 0 | 0 | 1 |
| [ME — Motorista Estudante](#me) | Baixo | Desconhece | Motorista | 4 | 0 | 0 | 1 |
| [SD — Servidores/Docentes](#sd) | Médio | Apoia | Passageiro e Motorista | 2 | 1 | 1 | 1 |
| [MV — Moradores da Vila Residencial do Fundão](#mv) | Baixo | Neutro | — | 0 | 0 | 4 | 1 |
| [RE — Reitoria UFRJ](#re) | Alto | Neutro | — | 2 | 0 | 1 | 2 |
| [DS — DISEG - UFRJ](#ds) | Médio | Apoia | — | 3 | 0 | 1 | 1 |
| [ED — Equipe de Desenvolvimento](#ed) | Alto | Lidera | Administrador (ED-03, ED-04) | 4 | 0 | 0 | 1 |
| [RG — SMTR e DETRO-RJ](#rg) | Alto | Desconhece | — | 5 | 0 | 0 | 0 |
| [PX — Prof. Xexéo (Avaliador)](#px) | Alto | Apoia | — | 3 | 2 | 0 | 0 |
| [TI — TIC / UFRJ](#ti) | Alto | Desconhece | — | 3 | 1 | 0 | 1 |
| [CA — DCC-IM / Caronaê](#ca) | Médio | Neutro | — | 2 | 1 | 1 | 1 |
| [PU — Prefeitura Universitária](#pu) | Alto | Apoia | — | 1 | 1 | 1 | 2 |
| [LG — Encarregado de LGPD](#lg) | Alto | Desconhece | — | 4 | 1 | 0 | 0 |
| [FV — Fundo Verde](#fv) | Médio | Desconhece | — | 0 | 3 | 1 | 1 |
| [DC — DCE/CAs](#dc) | Baixo | Apoia | Administrador (DC-03) | 4 | 0 | 0 | 1 |
| [LA — Lojas de App (Apple/Google)](#la) | Baixo | Desconhece | — | 4 | 0 | 0 | 1 |
| [WA — Grupos de WhatsApp](#wa) | Baixo | Neutro | Passageiro e Motorista (quem hoje usa os grupos) | 3 | 1 | 0 | 1 |
| **Total (17 partes, 85 desejos)** | | | | **48** | **11** | **10** | **16** |

Origem × classe:

| Origem | M | S | C | W | Total |
|---|:-:|:-:|:-:|:-:|:-:|
| T1 | 11 | 2 | 2 | 2 | 17 |
| Formulário | 6 | 1 | 0 | 3 | 10 |
| Documental | 30 | 5 | 1 | 6 | 42 |
| Hipótese | 1 | 3 | 7 | 5 | 16 |

Nenhum desejo classificado como Must é só hipótese sem requisito no spec: os Must de origem Hipótese (CA-02) já estão cobertos por requisitos Must de [04 §3][s04].

<a id="usuarios"></a>
## 5. Classificação em relação a todos os usuários

Desejos das partes que **usam o sistema**, ordenados por MoSCoW: Passageiro Estudante, Motorista Estudante, Servidores/Docentes, quem hoje combina carona nos Grupos de WhatsApp (usuários potenciais) e o papel de Administrador (ED-03, ED-04, DC-03). São 23 desejos: **16 Must, 2 Should, 1 Could e 4 Won't**.

| Classe | ID | Papel | Desejo (resumo) | Origem | Parte interessada |
|---|---|---|---|---|---|
| **Must** | [PE-01](#pe-01) | Passageiro | Buscar carona por sentido, ponto do campus, bairro e dia, com horário, vagas e contribuição | T1 | Passageiro Estudante |
| **Must** | [PE-02](#pe-02) | Passageiro | Pedir vaga, ser avisado do aceite ou recusa; chat abre com a vaga confirmada | T1 | Passageiro Estudante |
| **Must** | [PE-03](#pe-03) | Passageiro | Ver o perfil público e as avaliações do motorista antes de pedir | Formulário | Passageiro Estudante |
| **Must** | [PE-04](#pe-04) | Passageiro | Salvar trajeto, ser avisado de carona que sirva, pedido automático opcional | Formulário | Passageiro Estudante |
| **Must** | [ME-01](#me-01) | Motorista | Publicar carona avulsa ou recorrente | T1 | Motorista Estudante |
| **Must** | [ME-02](#me-02) | Motorista | Definir vagas (1 a 4); carona fecha sozinha quando lota | T1 | Motorista Estudante |
| **Must** | [ME-03](#me-03) | Motorista | Aceitar ou recusar vendo perfil, avaliação e contadores do passageiro | Formulário | Motorista Estudante |
| **Must** | [ME-04](#me-04) | Motorista | Contribuição sugerida com teto, "Ver a conta", Pix e comprovante de rateio | T1 | Motorista Estudante |
| **Must** | [SD-01](#sd-01) | Passageiro e Motorista | Entrar com e-mail de unidade e se declarar Docente ou Técnico | Documental | Servidores/Docentes |
| **Must** | [SD-02](#sd-02) | Motorista | Publicar uma vez a carona diária e aceitar pedidos com um toque | Documental | Servidores/Docentes |
| **Must** | [ED-03](#ed-03) | Administrador | Fila de revisão de documentos do motorista | Documental | Equipe de Desenvolvimento |
| **Must** | [ED-04](#ed-04) | Administrador | Gerir pontos de encontro e ver métricas básicas | Documental | Equipe de Desenvolvimento |
| **Must** | [DC-03](#dc-03) | Administrador | Fila de denúncias com prazo de 48 h e advertir, suspender, banir | Documental | DCE/CAs |
| **Must** | [WA-01](#wa-01) | Passageiro | Ofertas em lista estruturada, não em mensagens soltas | Formulário | Grupos de WhatsApp |
| **Must** | [WA-02](#wa-02) | Passageiro | Lista de espera em carona lotada | Formulário | Grupos de WhatsApp |
| **Must** | [WA-03](#wa-03) | Passageiro e Motorista | Repetir com um toque carona oferecida ou pedida | Formulário | Grupos de WhatsApp |
| **Should** | [SD-04](#sd-04) | Motorista | Carona recorrente que pula feriados e recesso | Hipótese | Servidores/Docentes |
| **Should** | [WA-04](#wa-04) | Motorista | Link da carona para postar no grupo | Formulário | Grupos de WhatsApp |
| **Could** | [SD-03](#sd-03) | Passageiro e Motorista | Ver km e CO₂ evitados pelas próprias caronas | T1 | Servidores/Docentes |
| **Won't** | [PE-05](#pe-05) | Passageiro | Ver a placa antes de o motorista aceitar | Formulário | Passageiro Estudante |
| **Won't** | [ME-05](#me-05) | Motorista | Cobrar multa de quem cancela em cima da hora | Formulário | Motorista Estudante |
| **Won't** | [SD-05](#sd-05) | Motorista | Dar carona a quem trabalha no Fundão sem e-mail UFRJ | Formulário | Servidores/Docentes |
| **Won't** | [WA-05](#wa-05) | Motorista | Robô que replica ofertas nos grupos | Hipótese | Grupos de WhatsApp |

Desejos de outras partes que mudam a experiência dos usuários (por exemplo, DC-01 só mulheres, DS-02 SOS, DS-03 compartilhar viagem e acompanhar ao vivo, LG-02 excluir a conta, RG-01 teto da contribuição) estão nas seções dessas partes e entram no [escopo Must consolidado](#must).

<a id="desejos"></a>
## 6. Desejos por parte interessada

<a id="pe"></a>
### PE — Passageiro Estudante

**T1:** necessidade "Obter carona"; motivação "Reduzir o tempo e custo do deslocamento diário (beneficiário direto)". Poder baixo; engajamento: desconhece. **Papel no sistema:** Passageiro.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="pe-01"></a>PE-01 | Como **Passageiro Estudante**, desejo buscar caronas por sentido (ida ou volta), ponto do campus, bairro ou endereço e dia, vendo em cada uma o horário, o ponto de encontro, as vagas e a contribuição, para achar uma que encaixe no meu horário sem rolar mensagens de grupo. | **Must** | T1 | É a 1ª história da aba TX da T1 ("ver os motoristas disponíveis no meu trajeto"). No formulário, "horário que encaixa" é a prioridade nº 1 de quem pegaria carona (73,9%, [F2][form]). A busca é Must ([04 §3, §4.4][s04]). |
| <a id="pe-02"></a>PE-02 | Como **Passageiro Estudante**, desejo pedir uma vaga e ser avisado quando o motorista aceitar ou recusar, com o chat da carona abrindo quando a vaga for confirmada, para saber com antecedência se tenho como chegar. | **Must** | T1 | Aba TX: "solicitar uma carona de forma segura e rápida". Pedido com consentimento das duas partes, push e chat da carona são Must ([04 §3][s04]). |
| <a id="pe-03"></a>PE-03 | Como **Passageiro Estudante**, desejo ver, antes de pedir a vaga, o perfil público do motorista (foto, primeiro nome, unidade, selos de e-mail UFRJ e de motorista verificado, avaliação como motorista, modelo e cor do carro), para saber com quem vou viajar. | **Must** | Formulário | Cerca de 14 comentários pedem prova de vínculo, motorista verificado e ver quem oferece a carona ([F6][form]); "segurança" é a 2ª prioridade de quem pegaria carona (42,0%). Perfil público e avaliação separada por papel: [04 §4.10, §5][s04]. |
| <a id="pe-04"></a>PE-04 | Como **Passageiro Estudante**, desejo salvar meu trajeto (onde, dias e faixa de horário) e ser avisado quando publicarem uma carona que sirva, podendo deixar o app pedir a vaga sozinho, para não ficar vigiando o app nem o grupo. | **Must** | Formulário | Pedido de aviso quando aparece carona ([F7][form]), que virou o item B1, aceito em 02/12/2026 ([11 §1, parte 2][s11-1b]). Trajetos salvos, "Avise-me" e pedido automático são Must ([04 §3, §4.8][s04]). |
| <a id="pe-05"></a>PE-05 | Como **Passageiro Estudante**, desejo ver a placa do carro antes de o motorista aceitar meu pedido, para conferir o veículo com antecedência. | **Won't** | Formulário | Pedido de um respondente ([D3][s11-1b]). Conflita com a regra de que placa, nome completo, WhatsApp e chave Pix só aparecem com a vaga confirmada ([05 §6.5][s05-6]). Modelo e cor do carro já são públicos. |

<a id="me"></a>
### ME — Motorista Estudante

**T1:** necessidade "Fornecer carona"; motivação "Rateio de custos de deslocamento (carona solidária - Lei 12.587/2012)". Poder baixo; engajamento: desconhece. **Papel no sistema:** Motorista.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="me-01"></a>ME-01 | Como **Motorista Estudante**, desejo publicar uma carona avulsa ou recorrente (dias da semana até o fim do semestre), com sentido, ponto do campus, bairro e horário, para oferecer as vagas do trajeto que já faço sem repostar todo dia. | **Must** | T1 | Necessidade da T1 ("Fornecer carona"). A persona Bia quer publicar uma vez só ([04 §2][s04]). Publicação avulsa e recorrente é Must ([04 §3, §4.3][s04]). |
| <a id="me-02"></a>ME-02 | Como **Motorista Estudante**, desejo definir o número exato de vagas no meu carro (de 1 a 4) e ver a carona fechar sozinha quando lotar, para não exceder a capacidade permitida e manter o rateio justo. | **Must** | T1 | É a 2ª história da aba TX da T1, com o mesmo *para*. Vagas de 1 a 4 e fechamento automático: [04 §3, §4.3][s04]; no máximo 4 passageiros: [05 §1, regra 3][s05-1]. |
| <a id="me-03"></a>ME-03 | Como **Motorista Estudante**, desejo aceitar ou recusar cada pedido vendo o perfil do passageiro, a avaliação dele como passageiro e os contadores de faltas e cancelamentos tardios, para decidir quem entra no meu carro. | **Must** | Formulário | Quem só daria carona pede regras de cancelamento e o direito de recusar passageiro ([F3][form]). Consentimento das duas partes, regras mostradas na hora da decisão e avaliação por papel: [04 §3, §4.4, §4.6, §5][s04]. |
| <a id="me-04"></a>ME-04 | Como **Motorista Estudante**, desejo que o app sugira a contribuição pelo custo real (combustível e pedágio divididos pelas pessoas no carro, com teto), mostre a conta ao passageiro antes do pedido e gere o Pix copia-e-cola e o comprovante de rateio, para dividir o custo sem negociar dinheiro. | **Must** | T1 | Motivação da T1 (rateio de custos). Entre quem só daria carona, "gastar menos" lidera (59,1%, [F3][form]). Calculadora com teto, "Ver a conta", Pix fora do app e comprovante são Must ([04 §3][s04], [05 §3][s05-3]). |
| <a id="me-05"></a>ME-05 | Como **Motorista Estudante**, desejo cobrar uma multa de quem cancela em cima da hora, para não ficar no prejuízo com a vaga vazia. | **Won't** | Formulário | Pedido de um motorista ([D1][s11-1b]). O app nunca guarda dinheiro, então não há o que reter, e uma multa faria a plataforma cobrar pela carona ([04 §4.6][s04]). A resposta são os contadores com suspensão, a confirmação de presença 60 min antes e a lista de espera, todos Must. |

<a id="sd"></a>
### SD — Servidores/Docentes

**T1:** necessidade "Obter/fornecer carona"; motivação "Opção alternativa de mobilidade sustentável para o campus". Poder médio; engajamento: apoia. **Papel no sistema:** Passageiro e Motorista.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="sd-01"></a>SD-01 | Como **Servidores/Docentes**, desejo entrar com o e-mail da minha unidade (por exemplo, `@poli.ufrj.br` ou `@coppe.ufrj.br`) e me declarar Docente ou Técnico, para usar o app como os alunos usam. | **Must** | Documental | Servidores e docentes são admitidos, como eram no Caronaê; o domínio aceito é `ufrj.br` ou `*.ufrj.br`, checado no servidor ([02 §2][s02]). O papel é autodeclarado no cadastro ([04 §4.1][s04]). |
| <a id="sd-02"></a>SD-02 | Como **Servidores/Docentes**, desejo publicar uma vez a carona que faço todo dia e aceitar os pedidos com um toque, para levar alunos sem ter que organizar nada. | **Must** | Documental | Persona Prof. Marcos ([04 §2][s04]) e modo de motorista passivo do plano de lançamento ([10 §2][s10-1]). Atendido pela carona recorrente e pelo aceite a partir do push, ambos Must. |
| <a id="sd-03"></a>SD-03 | Como **Servidores/Docentes**, desejo ver quantos quilômetros e quanto CO₂ minhas caronas evitaram, para acompanhar minha contribuição para a mobilidade sustentável. | **Could** | T1 | Motivação da T1 ("mobilidade sustentável"). O spec prevê o número agregado num painel público mensal (≈0,12 kg de CO₂ por km de carro evitado, [10 §6][s10-6]), não por pessoa. Não bloqueia o uso. |
| <a id="sd-04"></a>SD-04 | Como **Servidores/Docentes**, desejo que minha carona recorrente pule os feriados e o recesso do calendário acadêmico, para não receber pedidos em dias em que não vou ao campus. | **Should** | Hipótese | É o item "Should have (v1.1)" de modelos de carona cientes do calendário de feriados ([04 §3][s04]). No MVP o motorista cancela a carona do dia; sem passageiro aceito, isso não conta como cancelamento ([04 §4.6][s04]). |
| <a id="sd-05"></a>SD-05 | Como **Servidores/Docentes**, desejo dar carona a colegas que trabalham no Fundão sem e-mail da UFRJ (terceirizados, empresas do Parque Tecnológico), para aproveitar as vagas do carro. | **Won't** | Formulário | Pedido de um respondente ([D4][s11-1b]), registrado como questão aberta Q16 ([11 §3][s11-q]). Usuários sem vínculo UFRJ estão fora de escopo ([04 §3][s04]). |

<a id="mv"></a>
### MV — Moradores da Vila Residencial do Fundão

**T1:** necessidade "Redução do tráfego local"; motivação "Redução do tráfego local (impacto indireto)". Poder baixo; engajamento: neutro. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="mv-01"></a>MV-01 | Como **Moradores da Vila Residencial do Fundão**, desejo que o app reduza os carros que circulam com uma pessoa só e que esse efeito seja medido, para ter menos tráfego no bairro. | **Could** | T1 | Necessidade da T1. A redução é consequência do uso; a medida é a ocupação média (meta de pelo menos 2,5 pessoas por carro, [10 §6][s10-6]), calculada com eventos que o MVP já registra. Não é função nova. |
| <a id="mv-02"></a>MV-02 | Como **Moradores da Vila Residencial do Fundão**, desejo que os pontos de embarque no campus fiquem fora das ruas internas da Vila, para não ter carros parados na porta de casa. | **Could** | Hipótese | Hipótese a validar. A ponta da carona no campus é sempre um ponto curado e editável pela administração; nenhum dos pontos semeados fica na Vila ([09 §3][s09-3]). Vira regra de curadoria, sem código. |
| <a id="mv-03"></a>MV-03 | Como **Moradores da Vila Residencial do Fundão** que também são da comunidade UFRJ, desejo um ponto de encontro na entrada da Vila, para pegar carona perto de casa. | **Could** | Hipótese | Hipótese, em tensão com MV-02 (ver [Conflitos](#conflitos)). Depende só de a administração cadastrar o ponto, função que já é Must. |
| <a id="mv-04"></a>MV-04 | Como **Moradores da Vila Residencial do Fundão**, desejo um canal público de contato para relatar embarque ou estacionamento irregular, para avisar os responsáveis sem precisar ter conta no app. | **Could** | Hipótese | Hipótese. A denúncia dentro do app é só para usuários ([04 §4.7][s04]). Um contato na página pública resolve; o endereço de contato previsto ainda depende de um domínio próprio, que não foi comprado ([06 §5.2][s06-5]). |
| <a id="mv-05"></a>MV-05 | Como **Moradores da Vila Residencial do Fundão**, desejo usar o app como passageiro mesmo sem vínculo com a UFRJ, para pegar carona para a cidade. | **Won't** | Documental | Usuários sem vínculo UFRJ estão fora de escopo ([04 §3][s04]). Conflita com o portão institucional (TI-01) e com o princípio de que uma ponta da carona é sempre um campus ([04 §1][s04]). |

<a id="re"></a>
### RE — Reitoria UFRJ

**T1:** necessidade "Garantir blindagem jurídica (proibido sugerir endosso da UFRJ sem convênio assinado)"; motivação "Blindagem jurídica da UFRJ; evitar endosso do app sem convênio". Poder alto; engajamento: neutro. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="re-01"></a>RE-01 | Como **Reitoria UFRJ**, desejo que o app não use a Minerva, a sigla oficial nem qualquer sinal de endosso da UFRJ, e que se apresente como projeto independente, para preservar a blindagem jurídica da universidade. | **Must** | T1 | Restrição declarada na T1. Regra de comunicação do projeto: nunca sugerir que a UFRJ opera ou endossa o app sem parceria assinada ([10 §7][s10-7]). O nome do produto contém "UFRJ": a autorização de uso do nome está na questão aberta Q15 ([11 §3][s11-q]). |
| <a id="re-02"></a>RE-02 | Como **Reitoria UFRJ**, desejo que os termos de uso digam que a UFRJ não é parte da carona e não opera nem endossa o app, para não responder por incidentes entre usuários. | **Must** | Documental | Cláusula prevista nos termos ([05 §8][s05-8]) e já presente no rascunho ([termos][terms]). O aceite dos termos no cadastro é Must ([04 §4.1][s04]). |
| <a id="re-03"></a>RE-03 | Como **Reitoria UFRJ**, desejo receber indicadores agregados e anônimos de uso (caronas, km, ocupação), para avaliar um eventual convênio. | **Could** | Hipótese | Hipótese. O painel público mensal do plano de lançamento já daria esses números ([10 §6][s10-6]); só faz sentido depois de haver uso real. |
| <a id="re-04"></a>RE-04 | Como **Reitoria UFRJ**, desejo ser notificada de incidentes graves com os dados dos envolvidos, para agir institucionalmente. | **Won't** | Hipótese | Passar dados pessoais à UFRJ exige consentimento ou obrigação legal ([05 §4][s05-4]); a autoridades, só por ordem judicial ([05 §8][s05-8]). Fora desta versão. |
| <a id="re-05"></a>RE-05 | Como **Reitoria UFRJ**, desejo um convênio assinado que regule o uso do nome e a integração do app aos sistemas da universidade, para oficializar a carona no campus. | **Won't** | T1 | A T1 condiciona o endosso a convênio. É processo administrativo fora do semestre; a verificação por CAS/SIGA que dependeria dele está em *Later* ([04 §3][s04], [02 §3][s02]). |

<a id="ds"></a>
### DS — DISEG - UFRJ

**T1:** necessidade "Pontos de embarque monitorados"; motivação "Remover alunos de áreas de risco internas". Poder médio; engajamento: apoia. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="ds-01"></a>DS-01 | Como **DISEG - UFRJ**, desejo que embarque e desembarque no campus aconteçam só em pontos pré-definidos, de preferência iluminados, para tirar os alunos de áreas de risco internas. | **Must** | T1 | Necessidade declarada na T1. Pontos curados com o atributo "iluminado" são Must ([04 §3, §5][s04]); na pesquisa do Caronaê, 76% queriam um ponto físico de encontro ([01 §4][s01]). Monitorar o ponto com câmeras não é função do app (DS-05). |
| <a id="ds-02"></a>DS-02 | Como **DISEG - UFRJ**, desejo que o app tenha um botão de SOS que ligue para o 190 e um diretório de emergência com os telefones da DISEG do Fundão e da Praia Vermelha, para acelerar o atendimento em caso de ocorrência. | **Must** | Documental | SOS (190 primeiro, com registro da posição) e diretório com os números da DISEG fazem parte do conjunto de segurança obrigatório do MVP ([05 §5][s05-5], [04 §3][s04]). |
| <a id="ds-03"></a>DS-03 | Como **DISEG - UFRJ**, desejo que o passageiro possa compartilhar a viagem com um contato de confiança, que acompanha a posição do motorista ao vivo, para que alguém saiba onde a carona está até o destino. | **Must** | Documental | Compartilhar viagem e "Acompanhar ao vivo" (decidido em 06/12/2026) são Must ([04 §3, §4.5][s04]). Só em primeiro plano e só a posição do motorista, o que respeita LG-04. |
| <a id="ds-04"></a>DS-04 | Como **DISEG - UFRJ**, desejo que o app detecte desvio de rota durante a carona, para alertar antes que algo aconteça. | **Could** | Documental | Previsto como *Later* ([05 §5][s05-5]). Não depende de terceiros, por isso Could e não Won't, mas exige mais dados de localização e precisa passar pela régua de LG-04. |
| <a id="ds-05"></a>DS-05 | Como **DISEG - UFRJ**, desejo acesso direto aos registros de viagens e à localização dos usuários, integrado às câmeras do campus, para investigar e monitorar ocorrências. | **Won't** | Hipótese | Dados de usuários para um órgão público exigem consentimento, obrigação legal ou convênio ([05 §4][s05-4]), e não há integração prevista com sistemas da DISEG. Fora desta versão. |

<a id="ed"></a>
### ED — Equipe de Desenvolvimento

**T1:** necessidade "Infraestrutura de nuvem, tempo de desenvolvimento"; motivação "Enriquecer portfólio, impacto social". Poder alto; engajamento: lidera. **Papel no sistema:** Administrador (ED-03, ED-04).

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="ed-01"></a>ED-01 | Como **Equipe de Desenvolvimento**, desejo operar a infraestrutura em planos gratuitos ou baratos, abaixo de US$ 50 por mês, para o app não parar por falta de dinheiro de servidor. | **Must** | T1 | Necessidade da T1 (infraestrutura de nuvem) e lição do Caronaê, que saiu do ar por falta de recursos para servidor e lojas ([12 §1][s12]). Meta de custo de infraestrutura: [10 §6][s10-6]. |
| <a id="ed-02"></a>ED-02 | Como **Equipe de Desenvolvimento**, desejo uma só base de código em TypeScript para Android, iOS e backend (Expo e Supabase), para entregar no prazo com três pessoas. | **Must** | T1 | Necessidade da T1 (tempo de desenvolvimento). Decisão de arquitetura já tomada ([06 §1][s06-1]); é restrição de projeto, por isso Must. |
| <a id="ed-03"></a>ED-03 | Como **Equipe de Desenvolvimento**, no papel de **Administrador** do piloto, desejo uma fila de revisão dos documentos do motorista (CNH-e, CRLV-e e selfie), com aprovação ou reprovação com motivo e as imagens apagadas após a decisão, para conceder o selo "Motorista verificado". | **Must** | Documental | Fila de revisão de documentos é Must ([04 §3][s04]); verificação Tier 1 com leitura do QR da CNH no app Vio ([05 §2][s05-2]). É requisito custodial do selo de motorista e herda a prioridade dele (deck 11, slide 14). |
| <a id="ed-04"></a>ED-04 | Como **Equipe de Desenvolvimento**, no papel de **Administrador**, desejo cadastrar e editar os pontos de encontro e ver métricas básicas de uso, para manter a lista de pontos certa e acompanhar o piloto. | **Must** | Documental | Gestão de pontos e métricas básicas estão no admin web, Must ([04 §3][s04]). O spec registra que essas telas ainda não foram construídas ([06 §1][s06-1]); isso não muda a prioridade. |
| <a id="ed-05"></a>ED-05 | Como **Equipe de Desenvolvimento**, desejo integrar com o sistema da TIC/UFRJ, para verificar ativamente o vínculo do aluno matriculado. | **Won't** | T1 | É a 3ª história da aba TX da T1. Não há API pública da UFRJ, e CAS/SIGA exige parceria com a TIC ([02 §1, §3][s02]); está em *Later* ([04 §3][s04]). A própria história da T1 vira Won't nesta versão: prioridades mudam (deck 11, slide 26). |

<a id="rg"></a>
### RG — SMTR e DETRO-RJ

**T1:** necessidade "Regulação do transporte de passageiros"; motivação "Regulação legal de transporte de passageiros (municipal e intermunicipal)". Poder alto; engajamento: desconhece. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="rg-01"></a>RG-01 | Como **SMTR e DETRO-RJ**, desejo que a contribuição de cada passageiro tenha teto no custo real da viagem, com o motorista pagando a sua parte e sem comissão da plataforma, para que a carona não vire transporte remunerado. | **Must** | Documental | Regras 1 e 4 da linha legal ([05 §1][s05-1]); teto calculado no servidor ([05 §3][s05-3]). O que o app não pode virar é o transporte remunerado privado individual da Lei 12.587/2012 (art. 4º, X, e arts. 11-A e 11-B). |
| <a id="rg-02"></a>RG-02 | Como **SMTR e DETRO-RJ**, desejo que o motorista só publique viagens que já faria, sem chamada sob demanda nem despacho de motoristas, para não haver serviço de transporte por aplicativo. | **Must** | Documental | Regra 2 da linha legal ([05 §1][s05-1]); chamada sob demanda, despacho e mapa de motoristas próximos estão fora de escopo ([04 §3][s04]). |
| <a id="rg-03"></a>RG-03 | Como **SMTR e DETRO-RJ**, desejo que cada carona leve no máximo 4 passageiros, em carro de passeio, e só pessoas maiores de 18 anos, para que a carona fique dentro da linha legal. | **Must** | Documental | Regras 3 e 6 da linha legal ([05 §1][s05-1]); vagas de 1 a 4 e confirmação de 18+ no cadastro ([04 §4.1, §4.3][s04]). |
| <a id="rg-04"></a>RG-04 | Como **SMTR e DETRO-RJ**, desejo que o motorista tenha um comprovante de rateio com a conta por passageiro, para mostrar numa fiscalização em trecho intermunicipal que se trata de divisão de custos. | **Must** | Documental | Regra 7 da linha legal ([05 §1][s05-1]); o comprovante de rateio é Must ([04 §3][s04]). |
| <a id="rg-05"></a>RG-05 | Como **SMTR e DETRO-RJ**, desejo que haja limite de caronas por motorista por dia, para que oferecer carona não vire atividade habitual de renda. | **Must** | Documental | Sinal de habitualidade (regra 8, [05 §1][s05-1]); o MVP limita a 4 caronas por dia e 6 recorrentes por motorista ([04 §4.3][s04]). |

<a id="px"></a>
### PX — Prof. Xexéo (Avaliador)

**T1:** necessidade "Avaliação do projeto de acordo com a especificação"; motivação "Garantir a qualidade do aprendizado de Eng de Software". Poder alto; engajamento: apoia. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="px-01"></a>PX-01 | Como **Prof. Xexéo (Avaliador)**, desejo rastrear cada requisito até a parte interessada que o originou, para avaliar o projeto de acordo com a especificação. | **Must** | T1 | Necessidade da T1. Este documento dá um ID `SIGLA-NN` a cada desejo e liga os Must aos requisitos do spec ([§8](#must)). |
| <a id="px-02"></a>PX-02 | Como **Prof. Xexéo (Avaliador)**, desejo encontrar os trabalhos e a especificação versionados no GitHub, para acompanhar a evolução do projeto. | **Must** | Documental | Exigido no enunciado deste trabalho ("Isso deve estar no GitHub"). |
| <a id="px-03"></a>PX-03 | Como **Prof. Xexéo (Avaliador)**, desejo que os trabalhos da disciplina (partes interessadas, desejos, histórias do usuário, casos de uso) descrevam o mesmo produto, para avaliar a aplicação das técnicas a um caso real. | **Must** | Documental | Os trabalhos avulsos são parte do projeto final, segundo os enunciados do Moodle. Aqui o escopo é o MVP de [04 §3][s04]. |
| <a id="px-04"></a>PX-04 | Como **Prof. Xexéo (Avaliador)**, desejo ver um plano de custos e capacidade com uma meta de resultado financeiro, para avaliar se o produto se sustenta. | **Should** | Documental | Pedido do professor registrado no spec ([11 §1][s11-1a]); a meta ainda depende da questão Q13 ([11 §3][s11-q]). Não bloqueia o MVP. |
| <a id="px-05"></a>PX-05 | Como **Prof. Xexéo (Avaliador)**, desejo ver evidência de interesse de usuários potenciais, para decidir os próximos passos do projeto. | **Should** | Documental | Próximo passo pedido pelo professor ([10 §8][s10-8b]). A 1ª rodada do formulário teve 146 respostas ([análise][form]); a versão 3, com dias, horários e gênero opcional, é o item A1 ([11 §1, parte 2][s11-1b]). |

<a id="ti"></a>
### TI — TIC / UFRJ

**T1:** necessidade "Verificação forte de vínculo ativo (e-mail @ufrj.br não é suficiente, é só alias)"; motivação "Proteger sistemas da UFRJ e garantir autenticidade". Poder alto; engajamento: desconhece. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="ti-01"></a>TI-01 | Como **TIC / UFRJ**, desejo que só entre quem prova controlar um e-mail `@ufrj.br` ou `*.ufrj.br`, com o domínio checado no servidor, para que o app fique restrito à comunidade. | **Must** | Documental | Tier A do spec, o único possível sem parceria ([02 §1, §2][s02]); a regra é aplicada no servidor. Na pesquisa do Caronaê, 81% confiariam num app restrito à comunidade UFRJ ([01 §4][s01]). |
| <a id="ti-02"></a>TI-02 | Como **TIC / UFRJ**, desejo que o vínculo ativo seja comprovado além do e-mail, que é só um redirecionador, para garantir que a pessoa ainda é aluno ou servidor. | **Should** | T1 | Necessidade literal da T1; o alias não prova matrícula atual ([02 §2][s02]). O selo "Matrícula verificada" pela declaração do SIGA (item B7) é Should, com Q20 e Q21 em aberto ([11 §1, parte 2][s11-1b]). No MVP valem a verificação de documentos do motorista, a reputação e a denúncia. |
| <a id="ti-03"></a>TI-03 | Como **TIC / UFRJ**, desejo que o app nunca peça a senha da Intranet ou do CAS, para não expor as credenciais institucionais. | **Must** | Documental | O login do MVP é por código enviado ao e-mail ou pela conta Google ([04 §4.1][s04]); login por senha é recusado no servidor ([13 §1][s13-1]). |
| <a id="ti-04"></a>TI-04 | Como **TIC / UFRJ**, desejo que o app siga práticas básicas de segurança (controle de acesso por linha em todas as tabelas, nenhuma chave de serviço no app, limite de tentativas no código e nos pedidos), para não virar porta de ataque a dados da comunidade. | **Must** | Documental | Requisitos não funcionais de segurança do spec ([06 §7][s06-7]). |
| <a id="ti-05"></a>TI-05 | Como **TIC / UFRJ**, desejo que o login use o CAS da UFRJ ou a federação CAFe, para centralizar a autenticação nos sistemas oficiais. | **Won't** | Documental | Tiers B e C do spec, ambos com dependência institucional ([02 §3, §5][s02]); estão em *Later* ([04 §3][s04]). |

<a id="ca"></a>
### CA — DCC-IM / Caronaê

**T1:** necessidade "Risco nº 1 do roadmap. Relançamento do app próprio."; motivação "Já possuem experiência com 70 mil caronas na UFRJ". Poder médio; engajamento: neutro. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="ca-01"></a>CA-01 | Como **DCC-IM / Caronaê**, desejo que o UFRJway tenha custo de operação sustentável, para não repetir o fim do Caronaê por falta de dinheiro de servidor. | **Must** | Documental | O Caronaê saiu do ar em 2020 por falta de recursos para servidor e lojas ([12 §1][s12]). Coincide com ED-01. |
| <a id="ca-02"></a>CA-02 | Como **DCC-IM / Caronaê**, desejo que o UFRJway mantenha o modelo de domínio que funcionou no Caronaê (zonas, bairros, pontos no campus, ida e volta, caronas recorrentes), para não jogar fora o que a experiência de 70 mil caronas ensinou. | **Must** | Hipótese | A T1 cita a experiência de 70 mil caronas. O spec reaproveita esse modelo ([02 §7][s02], [12 §1][s12]), e ele está todo no Must ([04 §3][s04]). |
| <a id="ca-03"></a>CA-03 | Como **DCC-IM / Caronaê**, desejo que os pontos de encontro do UFRJway usem os mesmos nomes dos "Pontos de Carona" físicos do Caronaê, para que os dois apps não confundam quem espera no campus. | **Should** | Hipótese | O spec manda espelhar os 10 pontos coloridos do Caronaê e perguntar à Prefeitura se as placas ainda existem ([09 §3][s09-3]); pontos interoperáveis mitigam o risco de relançamento simultâneo ([11 §2][s11-2]). Should porque depende de conferência em campo. |
| <a id="ca-04"></a>CA-04 | Como **DCC-IM / Caronaê**, desejo receber dados agregados de demanda por corredor e horário, para planejar o relançamento do próprio app. | **Could** | Hipótese | O MVP já conta a demanda por corredor para os motoristas, só em números agregados ([04 §3][s04]). Entregar a terceiros é extra. |
| <a id="ca-05"></a>CA-05 | Como **DCC-IM / Caronaê**, desejo que o UFRJway seja o app do relançamento do Caronaê, com base de usuários unificada, para somar as comunidades em vez de dividi-las. | **Won't** | Documental | Opção "parceria" do spec ([02 §7][s02]). A recomendação atual é diferenciar o produto e conversar cedo; unificar depende de decisão do DCC-IM e de um app que ainda não voltou ([12 §1, §4][s12]). |

<a id="pu"></a>
### PU — Prefeitura Universitária

**T1:** necessidade "Controle sobre as vias e os pontos físicos de ônibus/embarque no campus"; motivação "Regulação de vias, segurança (DISEG) e gestão de pontos físicos no campus". Poder alto; engajamento: apoia. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="pu-01"></a>PU-01 | Como **Prefeitura Universitária**, desejo que os pontos de embarque do app coincidam com pontos físicos que a Prefeitura administra e possam ser corrigidos pela administração do app, para manter o controle sobre as vias do campus. | **Must** | T1 | Necessidade declarada na T1. Pontos semeados em paradas oficiais ([02 §6][s02]), com coordenadas a conferir em campo ([09 §3][s09-3]), e gestão de pontos no admin, Must ([04 §3][s04]). Validar a lista com a Prefeitura é atividade, não função. |
| <a id="pu-02"></a>PU-02 | Como **Prefeitura Universitária**, desejo que o app mostre o próximo BRT, ônibus interno ou Intercampi quando não houver carona, para integrar a carona ao transporte do campus. | **Should** | Documental | A alternativa de transporte público ("transit fallback") é Should (v1.1) ([04 §3][s04], [09 §6][s09-6]). |
| <a id="pu-03"></a>PU-03 | Como **Prefeitura Universitária**, desejo receber dados agregados de fluxo por horário e por ponto, para planejar vias e estacionamentos. | **Could** | Hipótese | Hipótese. Depende de volume de uso e tem de sair agregado ([05 §4][s05-4]). |
| <a id="pu-04"></a>PU-04 | Como **Prefeitura Universitária**, desejo reservar vagas de estacionamento para carros com carona, conferidas pelo app, para incentivar a ocupação dos carros. | **Won't** | Documental | Benefício de estacionamento com a Prefeitura está em *Later* e depende de acordo com ela ([04 §3][s04], [10 §4][s10-1]). |
| <a id="pu-05"></a>PU-05 | Como **Prefeitura Universitária**, desejo publicar interdições e eventos nas vias do campus dentro do app, para avisar os motoristas em tempo real. | **Won't** | Hipótese | Exige integração operacional com a Prefeitura, que não existe. Fora desta versão. |

<a id="lg"></a>
### LG — Encarregado de LGPD

**T1:** necessidade "Garantir conformidade com a LGPD no tratamento de dados"; motivação "Evitar passivos de privacidade". Poder alto; engajamento: desconhece. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="lg-01"></a>LG-01 | Como **Encarregado de LGPD**, desejo que o app tenha política de privacidade e termos em português, aceitos no cadastro, com o encarregado e o contato publicados, para cumprir a LGPD (Lei 13.709/2018). | **Must** | Documental | Obrigação legal; política e termos em pt-BR são Must ([04 §3, §4.1][s04]); conteúdo mínimo da política e encarregado: [05 §4][s05-4]. |
| <a id="lg-02"></a>LG-02 | Como **Encarregado de LGPD**, desejo que o titular consiga excluir a conta e os dados pelo próprio app, para garantir o direito do titular. | **Must** | Documental | Direito do titular (LGPD, art. 18); exclusão de conta no app é Must ([04 §3][s04]) e também exigida pelas lojas (LA-02). |
| <a id="lg-03"></a>LG-03 | Como **Encarregado de LGPD**, desejo que o app trate só os dados necessários (perfil público com primeiro nome e inicial, contatos só com a vaga confirmada, imagens de documentos apagadas após a revisão), para reduzir o risco em caso de vazamento. | **Must** | Documental | Minimização: [04 §5][s04] (perfil e portão de contato), [05 §2][s05-2] (só hash do número da CNH, imagens apagadas) e [05 §6.5][s05-6]. |
| <a id="lg-04"></a>LG-04 | Como **Encarregado de LGPD**, desejo que a localização só seja coletada com o app aberto, só a do motorista e só o último ponto, apagado ao fim da carona, para limitar o tratamento de dados de deslocamento. | **Must** | Documental | Rastreamento em segundo plano está fora de escopo ([04 §3][s04]); "Acompanhar ao vivo" guarda só o último ponto e o apaga no fim, na parada ou em no máximo 2 h ([04 §4.5][s04]). |
| <a id="lg-05"></a>LG-05 | Como **Encarregado de LGPD**, desejo que o titular possa exportar e corrigir seus dados pelo app, para atender os demais direitos do art. 18 sem atendimento manual. | **Should** | Documental | O spec prevê a tela de direitos com exportação em JSON ([05 §4][s05-4]), mas ela não está na lista Must de [04 §3][s04]. No piloto, o pedido pode ser atendido pelo contato do encarregado. |

<a id="fv"></a>
### FV — Fundo Verde

**T1:** necessidade "Prover financiamento / viabilidade"; motivação "Caronaê anterior morreu por falta de dinheiro de servidor". Poder médio; engajamento: desconhece. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="fv-01"></a>FV-01 | Como **Fundo Verde**, desejo ver métricas de impacto (caronas, km compartilhados, CO₂ evitado, ocupação média), para justificar o apoio ao projeto. | **Should** | Documental | Painel público mensal do plano de lançamento ([10 §6][s10-6]); os eventos que o alimentam são Must ([04 §5][s04]). Should porque o painel não está no escopo do app. |
| <a id="fv-02"></a>FV-02 | Como **Fundo Verde**, desejo saber quanto o app custa por mês e quantos usuários a infraestrutura aguenta, para decidir o valor do apoio. | **Should** | T1 | Necessidade da T1 (viabilidade). O modelo de custos está no spec ([06 §6][s06-6]) e no plano de custos e capacidade do site interno; falta uma versão para mostrar ao financiador. |
| <a id="fv-03"></a>FV-03 | Como **Fundo Verde**, desejo receber relatórios periódicos de uso, para acompanhar o retorno do apoio. | **Could** | Hipótese | Hipótese. Só faz sentido depois de haver apoio e uso. |
| <a id="fv-04"></a>FV-04 | Como **Fundo Verde**, desejo um ranking semestral de caronas concluídas por unidade, para engajar os centros na mobilidade sustentável. | **Should** | Hipótese | Ranking por unidade e link de indicação são Should (v1.1) ([04 §3][s04]; incentivos não monetários em [10 §5][s10-1]). |
| <a id="fv-05"></a>FV-05 | Como **Fundo Verde**, desejo que a marca do Fundo Verde apareça no app, para dar visibilidade ao apoio. | **Won't** | Hipótese | Só com apoio formalizado: o Fundo Verde é da UFRJ, e mostrar a marca sem convênio conflita com RE-01. |

<a id="dc"></a>
### DC — DCE/CAs

**T1:** necessidade "Defender os interesses e segurança dos estudantes"; motivação "Representação estudantil". Poder baixo; engajamento: apoia. **Papel no sistema:** Administrador (DC-03).

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="dc-01"></a>DC-01 | Como **DCE/CAs**, desejo que motoristas mulheres possam restringir a carona a mulheres e que passageiras possam filtrar por motorista mulher, para que as estudantes se sintam seguras. | **Must** | Documental | Opção "só mulheres" é Must ([04 §3, §4.4][s04], [05 §5][s05-5]). No formulário, 17,0% de quem só pegaria carona a marcou entre suas três prioridades ([§2][form]). |
| <a id="dc-02"></a>DC-02 | Como **DCE/CAs**, desejo que qualquer usuário possa denunciar e bloquear outro, com um código de conduta aceito no cadastro, para proteger os estudantes de assédio e abuso. | **Must** | Documental | Denúncia com categorias, bloqueio e código de conduta são Must ([04 §3, §4.7][s04]); também exigidos pelas lojas (LA-03). |
| <a id="dc-03"></a>DC-03 | Como **DCE/CAs**, com voluntários atuando como **Administrador** no lançamento, desejo uma fila de denúncias com prazo de 48 h e as ações de advertir, suspender e banir com texto de devido processo, para tratar as denúncias com rapidez e justiça. | **Must** | Documental | Persona Ana, voluntária do DCE que opera o painel ([04 §2][s04]); fila de denúncias e suspensão de usuário são Must ([04 §3, §4.7][s04]). |
| <a id="dc-04"></a>DC-04 | Como **DCE/CAs**, desejo que o app funcione com fonte ampliada, bom contraste e leitor de tela, para incluir estudantes com deficiência. | **Must** | Documental | Requisito de acessibilidade do spec ([04 §5][s04]). Indicar necessidade de espaço para cadeira de rodas não está no spec e fica como hipótese a validar. |
| <a id="dc-05"></a>DC-05 | Como **DCE/CAs**, desejo que calouros de 17 anos possam usar o app, para não excluir quem entra na universidade antes da maioridade. | **Won't** | Documental | Menores de 18 estão fora de escopo ([04 §3][s04]); admiti-los exigiria consentimento dos responsáveis e avaliação de melhor interesse ([05 §4][s05-4]). |

<a id="la"></a>
### LA — Lojas de App (Apple/Google)

**T1:** necessidade "Publicação do aplicativo mediante cumprimento de regras"; motivação "Manter a segurança e qualidade das lojas". Poder baixo; engajamento: desconhece. **Papel no sistema:** —.

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="la-01"></a>LA-01 | Como **Lojas de App (Apple/Google)**, desejo que o app tenha política de privacidade publicada e coerente com as declarações de dados das lojas, para aprovar o app na revisão. | **Must** | Documental | A política tem de bater com os rótulos de privacidade da Apple e o Data safety do Google ([05 §4, §9][s05-4]). Coincide com LG-01. |
| <a id="la-02"></a>LA-02 | Como **Lojas de App (Apple/Google)**, desejo que a exclusão de conta possa ser feita dentro do app, para cumprir as regras de publicação. | **Must** | Documental | Apple 5.1.1(v) e URL de exclusão de conta no Google Play ([05 §9][s05-9]). Coincide com LG-02. |
| <a id="la-03"></a>LA-03 | Como **Lojas de App (Apple/Google)**, desejo que o conteúdo gerado por usuários tenha filtro, denúncia, bloqueio e contato, para manter a segurança da plataforma. | **Must** | Documental | Apple 1.2 e política de UGC do Google Play ([05 §9][s05-9]); filtro do chat e denúncia com prazo ([05 §5][s05-5]). Coincide com DC-02. |
| <a id="la-04"></a>LA-04 | Como **Lojas de App (Apple/Google)**, desejo que o app não peça localização em segundo plano, apresente o SOS como atalho e não como serviço de emergência e tenha classificação etária honesta, para passar na revisão. | **Must** | Documental | Apple 5.1.5, nenhuma permissão de localização em segundo plano no Google Play, classificação etária com portão 18+ no app ([05 §5, §9][s05-9]). |
| <a id="la-05"></a>LA-05 | Como **Lojas de App (Apple/Google)**, desejo que o app ofereça "Iniciar sessão com a Apple", para cumprir a regra 4.8 de login. | **Won't** | Documental | O spec reivindica a exceção da regra 4.8 para apps que exigem conta institucional, e o e-mail privado da Apple esconderia o endereço de que o portão institucional precisa ([05 §9][s05-9]). Se a revisão da Apple aceita a exceção ainda não foi verificado. |

<a id="wa"></a>
### WA — Grupos de WhatsApp

**T1:** necessidade "Concorrência direta e base de usuários"; motivação "Alternativa informal e consolidada de caronas". Poder baixo; engajamento: neutro. **Papel no sistema:** Passageiro e Motorista (quem hoje usa os grupos).

| ID | História do usuário | MoSCoW | Origem | Justificativa |
|---|---|:-:|:-:|---|
| <a id="wa-01"></a>WA-01 | Como **participante dos Grupos de WhatsApp** de carona, desejo ver as ofertas numa lista estruturada (de onde, para onde, horário, vagas, valor), em vez de mensagens soltas, para não perder carona no meio da conversa. | **Must** | Formulário | Queixa dos grupos no formulário ([F7][form]); 47 respondentes (32,2%) já vão de carona. O card de resultado traz esses campos ([04 §4.4][s04]). Coincide com PE-01. |
| <a id="wa-02"></a>WA-02 | Como **participante dos Grupos de WhatsApp** de carona, desejo entrar numa lista de espera quando a carona estiver lotada e ser chamado se abrir vaga, para não perder a vaga por ter visto a mensagem tarde. | **Must** | Formulário | F7 ("mensagem perdida, carro já cheio"); item B4, aceito em 02/12/2026 ([11 §1, parte 2][s11-1b]). A lista de espera é Must ([04 §3, §4.4][s04]). |
| <a id="wa-03"></a>WA-03 | Como **participante dos Grupos de WhatsApp** de carona, desejo repetir com um toque uma carona que já ofereci ou pedi, para combinar a semana tão rápido quanto no grupo. | **Must** | Formulário | Oferecer com um toque ([F7][form]) e facilidade como condição de uso ([F9][form]); "Publicar de novo" e "Pedir de novo" são Must ([04 §3, §4.9][s04]). |
| <a id="wa-04"></a>WA-04 | Como **participante dos Grupos de WhatsApp** de carona, desejo postar no grupo um link da carona publicada no app, que mostra o anúncio e leva ao app para pedir a vaga, para usar os dois canais sem duplicar trabalho. | **Should** | Formulário | Item C1, Should, depois do beta ([11 §1, parte 2][s11-1b]); o plano de lançamento manda complementar os grupos, não atacá-los ([10 §4][s10-1]). Hoje só existe o link de compartilhar viagem. |
| <a id="wa-05"></a>WA-05 | Como **participante dos Grupos de WhatsApp** de carona, desejo que um robô replique automaticamente as ofertas do app nos grupos, para manter os grupos atualizados sem esforço. | **Won't** | Hipótese | Levaria dados das caronas a pessoas fora do portão institucional e contornaria a regra de que pedir vaga e ver contatos só acontece no app ([05 §6.5][s05-6]). WA-04 atende a intenção. |

<a id="conflitos"></a>
## 7. Conflitos e como a priorização os trata

| Conflito | Tratamento |
|---|---|
| Verificação forte de vínculo (TI-02, T1) × entrada fácil, tão simples quanto um grupo de WhatsApp ([F9][form]; 20 dos 76 e-mails deixados no formulário não são da UFRJ, [F12][form]) | No MVP vale o e-mail institucional checado no servidor (TI-01, Must) mais documentos do motorista (ED-03). O selo de matrícula pela declaração do SIGA fica Should; CAS/SIGA fica Won't (TI-05, ED-05), por depender da TIC. |
| Ver a placa antes do aceite (PE-05) × contatos só com vaga confirmada (LG-03) | Won't. Modelo e cor do carro são públicos; placa, nome completo, WhatsApp e Pix abrem com a vaga confirmada ([05 §6.5][s05-6]). |
| Multa por cancelamento tardio (ME-05) × o app nunca guarda dinheiro (RG-01) | Won't. Contadores de faltas com suspensão, confirmação de presença e lista de espera (WA-02) tratam a falta de confiabilidade sem dinheiro ([04 §4.6][s04]). |
| Ponto de encontro na entrada da Vila (MV-03) × nenhum carro nas ruas internas da Vila (MV-02) | Os dois são Could e compatíveis: se a Prefeitura aprovar (PU-01), o ponto fica na entrada, nunca nas ruas internas. |
| Acompanhar a viagem ao vivo (DS-03) × minimizar dados de localização (LG-04) | Os dois são Must porque o spec já os conciliou: só em primeiro plano, só a posição do motorista, só o último ponto, apagado em até 2 h ([04 §4.5][s04]). Desvio de rota (DS-04) fica Could até passar pela mesma régua. |
| Acesso de DISEG e Reitoria a dados de viagens (DS-05, RE-04) × LGPD | Won't. Dados de usuários a órgão público só com consentimento, obrigação legal ou convênio ([05 §4][s05-4]). Números agregados e anônimos ficam Could (RE-03). |
| Marca do Fundo Verde no app (FV-05) × nenhum sinal de endosso da UFRJ sem convênio (RE-01) | Won't até o apoio ser formalizado. As métricas de impacto que o Fundo Verde quer (FV-01) seguem como Should. |
| Admitir quem não tem e-mail UFRJ ou é menor de 18 (SD-05, MV-05, DC-05) × portão institucional e regra de idade | Won't: fora de escopo em [04 §3][s04]. Admitir quem trabalha no Fundão sem e-mail UFRJ fica registrado como Q16 ([11 §3][s11-q]). |
| Robô que replica ofertas nos grupos (WA-05) × pedir vaga e ver contatos só dentro do app | Won't. O link da carona para postar no grupo (WA-04, Should) atende a intenção sem tirar o pedido do app. |
| A 3ª história da aba TX da T1 (integrar com a TIC) × ausência de API pública da UFRJ | Won't nesta versão (ED-05). O grupo mantém a história no backlog para quando houver parceria. |

<a id="must"></a>
## 8. Escopo Must consolidado do MVP

Os 48 desejos Must, agrupados pelo requisito que os atende. Os requisitos de produto estão em [04 §3][s04], em [04 §5][s04] ou nas obrigações do spec 05 para o MVP; a linha 15 é restrição de projeto ([06][s06-1]) e a linha 17, da disciplina. Nenhum Must ficou de fora desta tabela.

| # | Requisito do MVP | Desejos de origem | Onde está no spec |
|:-:|---|---|---|
| 1 | Cadastro com e-mail institucional (código ou conta Google), domínio checado no servidor, sem senha; papel e unidade autodeclarados; 18+ | [SD-01](#sd-01), [TI-01](#ti-01), [TI-03](#ti-03), [RG-03](#rg-03) | [04 §3, §4.1][s04], [02 §2][s02] |
| 2 | Verificação do motorista (CNH-e, CRLV-e, selfie) com revisão manual e selo "Motorista verificado" | [ED-03](#ed-03) | [04 §3, §4.2][s04], [05 §2][s05-2] |
| 3 | Pontos de encontro curados no campus e zonas/bairros, editáveis pela administração | [DS-01](#ds-01), [PU-01](#pu-01), [CA-02](#ca-02), [ED-04](#ed-04) | [04 §3][s04], [09 §3][s09-3] |
| 4 | Publicar carona avulsa ou recorrente, com 1 a 4 vagas e fechamento ao lotar; limite de caronas por dia | [ME-01](#me-01), [ME-02](#me-02), [SD-02](#sd-02), [RG-03](#rg-03), [RG-05](#rg-05) | [04 §3, §4.3][s04] |
| 5 | Buscar carona com card estruturado e perfil público do motorista | [PE-01](#pe-01), [PE-03](#pe-03), [WA-01](#wa-01) | [04 §3, §4.4, §4.10][s04] |
| 6 | Pedir vaga, aceitar ou recusar, push e chat com a vaga confirmada; contadores de confiabilidade | [PE-02](#pe-02), [ME-03](#me-03), [SD-02](#sd-02) | [04 §3, §4.4, §4.6][s04] |
| 7 | Lista de espera em carona lotada | [WA-02](#wa-02) | [04 §3, §4.4][s04] |
| 8 | Trajetos salvos, "Avise-me" e pedido automático | [PE-04](#pe-04) | [04 §3, §4.8][s04] |
| 9 | Repetir com um toque ("Publicar de novo", "Pedir de novo") | [WA-03](#wa-03) | [04 §3, §4.9][s04] |
| 10 | Contribuição com teto e sem comissão, "Ver a conta", Pix fora do app, comprovante de rateio; só viagens que o motorista já faria | [ME-04](#me-04), [RG-01](#rg-01), [RG-02](#rg-02), [RG-04](#rg-04) | [04 §3][s04], [05 §1, §3][s05-1] |
| 11 | Segurança: só mulheres, compartilhar viagem, "Acompanhar ao vivo", SOS e diretório, denúncia e bloqueio, código de conduta | [DC-01](#dc-01), [DC-02](#dc-02), [DS-02](#ds-02), [DS-03](#ds-03), [LA-03](#la-03) | [04 §3, §4.5, §4.7][s04], [05 §5][s05-5] |
| 12 | Admin: fila de denúncias e suspensão de usuários | [DC-03](#dc-03) | [04 §3, §4.7][s04] |
| 13 | Privacidade: política e termos aceitos no cadastro, dados mínimos, contato só com vaga confirmada, exclusão de conta, localização só em primeiro plano | [LG-01](#lg-01), [LG-02](#lg-02), [LG-03](#lg-03), [LG-04](#lg-04), [LA-01](#la-01), [LA-02](#la-02), [LA-04](#la-04) | [04 §3, §4.5][s04], [05 §4, §6.5, §9][s05-4] |
| 14 | Sem sinais de endosso da UFRJ; termos dizem que a UFRJ não é parte | [RE-01](#re-01), [RE-02](#re-02) | [10 §7][s10-7], [05 §8][s05-8] |
| 15 | Infraestrutura barata, base única em TypeScript, segurança básica (controle de acesso por linha, sem chave de serviço no app) | [ED-01](#ed-01), [ED-02](#ed-02), [CA-01](#ca-01), [TI-04](#ti-04) | [06 §1, §7][s06-1], [10 §6][s10-6] |
| 16 | Acessibilidade (fonte ampliada, contraste, leitor de tela) | [DC-04](#dc-04) | [04 §5][s04] |
| 17 | Documentação rastreável, coerente entre os trabalhos e versionada no GitHub (processo, não produto) | [PX-01](#px-01), [PX-02](#px-02), [PX-03](#px-03) | enunciados da disciplina |

<a id="referencias"></a>
## 9. Referências

**Material da disciplina** (slides do Prof. Geraldo Xexéo, EEL873, 2026/2; citados como deck e slide):

- Deck 11, *Valor 04: Valor por Priorização*: slide 10 (MoSCoW, IIBA 2011), slide 11 (MoSCoW e timeboxes), slide 14 (outros stakeholders, dependências, requisitos fundamentais e custodiais), slide 26 (prioridades mudam).
- Deck 13, *Partes Interessadas*: slide 8 (definição), slide 15 (objetivos e interesses).
- Deck 29, *Requisitos de Software*: slide 46 (técnicas de elicitação).
- Deck 30, *Histórias do Usuário*: slide 13 (formato), slide 39 (INVEST).

**Trabalhos do grupo:** planilha T1 — Partes Interessadas, Grupo P (`EEL873_2026-2_Partes-Interessadas_Grupo-P.xlsx`, abas "T1 Partes Interessadas" e "TX Histórias do Usuário").

**Legislação:**

- Lei nº 13.709/2018, Lei Geral de Proteção de Dados Pessoais (LGPD): arts. 7º, 11, 18, 26 e 27, conforme aplicados em [05 §4][s05-4].
- Lei nº 12.587/2012, Política Nacional de Mobilidade Urbana, citada na T1: art. 4º, X, e arts. 11-A e 11-B (incluídos pela Lei nº 13.640/2018), que definem o transporte remunerado privado individual que a carona do UFRJway não pode virar ([05 §1][s05-1]).

**Especificação do repositório** (caminhos relativos a este arquivo):

- [`spec/04-product-spec.md`][s04]: princípios, personas, escopo do MVP (§3), fluxos e requisitos.
- [`spec/01-problem-and-context.md`][s01]: problema e pesquisa do Caronaê.
- [`spec/02-ufrj-ecosystem-integration.md`][s02]: verificação de vínculo e ecossistema UFRJ.
- [`spec/05-legal-safety-privacy/`][s05-1]: linha legal, verificação, teto, LGPD, segurança, pagamentos, lojas.
- [`spec/06-architecture-and-stack/`][s06-1]: arquitetura, custos e requisitos não funcionais.
- [`spec/09-transit-data-and-hubs/`][s09-3]: pontos de encontro e transporte público.
- [`spec/10-growth-and-launch/`][s10-1]: lançamento, métricas e regras de comunicação.
- [`spec/11-roadmap-and-open-questions/`][s11-1a]: fases, mudanças a partir do formulário, riscos e questões abertas.
- [`spec/12-differentiation-from-caronae.md`][s12]: diferenças em relação ao Caronaê.
- [`spec/13-mvp-api-contract/`][s13-1]: contrato da API do MVP.
- [`spec/research/landing-opinions.md`][form]: análise das 146 respostas ao formulário de opinião.
- [`docs/terms.pt-BR.md`][terms]: rascunho dos termos de uso.

[s01]: ../../spec/01-problem-and-context.md
[s02]: ../../spec/02-ufrj-ecosystem-integration.md
[s04]: ../../spec/04-product-spec.md
[s05-1]: ../../spec/05-legal-safety-privacy/01-cost-sharing-line.md
[s05-2]: ../../spec/05-legal-safety-privacy/02-driver-verification.md
[s05-3]: ../../spec/05-legal-safety-privacy/03-contribution-cap.md
[s05-4]: ../../spec/05-legal-safety-privacy/04-lgpd.md
[s05-5]: ../../spec/05-legal-safety-privacy/05-safety-features.md
[s05-6]: ../../spec/05-legal-safety-privacy/06-payments-and-monetization.md
[s05-8]: ../../spec/05-legal-safety-privacy/07-08-insurance-and-terms.md
[s05-9]: ../../spec/05-legal-safety-privacy/09-10-store-readiness-and-mvp-checklist.md
[s06-1]: ../../spec/06-architecture-and-stack/01-decision.md
[s06-5]: ../../spec/06-architecture-and-stack/05-environments.md
[s06-6]: ../../spec/06-architecture-and-stack/06-cost-model.md
[s06-7]: ../../spec/06-architecture-and-stack/07-non-functional-requirements.md
[s09-3]: ../../spec/09-transit-data-and-hubs/03-04-hubs-and-zones.md
[s09-6]: ../../spec/09-transit-data-and-hubs/06-transit-fallback.md
[s10-1]: ../../spec/10-growth-and-launch/01-05-launch-plan.md
[s10-6]: ../../spec/10-growth-and-launch/06-metrics.md
[s10-7]: ../../spec/10-growth-and-launch/07-communication-rules.md
[s10-8b]: ../../spec/10-growth-and-launch/08b-opinion-form.md
[s11-1a]: ../../spec/11-roadmap-and-open-questions/01a-phases.md
[s11-1b]: ../../spec/11-roadmap-and-open-questions/01b-changes-from-landing-opinions.md
[s11-2]: ../../spec/11-roadmap-and-open-questions/02-risks.md
[s11-q]: ../../spec/11-roadmap-and-open-questions/03-04-open-questions-and-definition-of-done.md
[s12]: ../../spec/12-differentiation-from-caronae.md
[s13-1]: ../../spec/13-mvp-api-contract/01-03-auth-storage-and-enums.md
[form]: ../../spec/research/landing-opinions.md
[terms]: ../../docs/terms.pt-BR.md
