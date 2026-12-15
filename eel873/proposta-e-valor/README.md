# UFRJway — Proposta inicial e análise de valor (B2C e B2B)

**EEL873 — Engenharia de Software** · Prof. Geraldo Xexéo · turma 15208 · 2026/2
**Trabalho:** Divulgue o seu projeto + Pirâmide do Valor B2B, B2C
**Grupo P:** Julio Cesar Menescal (DRE 124023615), Eduardo Martins (DRE 124163423), Lucas Pereira Pacheco de Medeiros (DRE 126436084)

O UFRJway é um app de **carona solidária para a comunidade UFRJ**: quem já vai dirigir até um campus (ou voltar dele) publica a carona, e quem precisa de carona pede uma vaga e divide o custo real da viagem. O motorista não lucra: a contribuição é limitada ao custo e vai do passageiro para o motorista por Pix, fora do app. O UFRJway **não é um produto oficial da UFRJ**.

## Sumário

1. [Links da entrega](#1-links-da-entrega)
2. [Proposta inicial informal (25/08/2026)](#2-proposta-inicial-informal-25082026)
3. [Como a proposta evoluiu](#3-como-a-proposta-evoluiu)
4. [Método da análise de valor](#4-método-da-análise-de-valor)
5. [Pirâmide B2C — Passageiro](#5-pirâmide-b2c--passageiro)
6. [Pirâmide B2C — Motorista](#6-pirâmide-b2c--motorista)
7. [Elementos B2C que o UFRJway deliberadamente não entrega](#7-elementos-b2c-que-o-ufrjway-deliberadamente-não-entrega)
8. [Pirâmide B2B — cliente institucional (hipótese)](#8-pirâmide-b2b--cliente-institucional-hipótese)
9. [Resumo](#9-resumo)
10. [Referências](#10-referências)

---

## 1. Links da entrega

| O quê | Link |
|---|---|
| Repositório do projeto | https://github.com/lkzppm/UFRJway |
| Página do projeto (GitHub Pages) | https://lkzppm.github.io/UFRJway/ |
| Este documento (proposta + valor) | https://github.com/lkzppm/UFRJway/blob/main/eel873/proposta-e-valor/README.md |
| Proposta inicial original (PDF entregue em 25/08/2026) | [proposta-inicial-grupo-p.pdf](proposta-inicial-grupo-p.pdf) |

Outros trabalhos da disciplina neste repositório:

| Trabalho | Link |
|---|---|
| Desejos — priorização MoSCoW | [../desejos-moscow/README.md](../desejos-moscow/README.md) |
| Histórias do usuário | [../historias-do-usuario/README.md](../historias-do-usuario/README.md) |
| Casos de uso | [../casos-de-uso/README.md](../casos-de-uso/README.md) |

Especificação do produto (fonte de verdade das funcionalidades citadas abaixo):

| Documento | Link |
|---|---|
| Especificação do produto (princípios, personas, escopo do MVP, fluxos) | [../../spec/04-product-spec.md](../../spec/04-product-spec.md) |
| Problema e contexto | [../../spec/01-problem-and-context.md](../../spec/01-problem-and-context.md) |
| Requisitos legais, segurança e privacidade | [../../spec/05-legal-safety-privacy.md](../../spec/05-legal-safety-privacy.md) |
| Diferenças em relação ao Caronaê | [../../spec/12-differentiation-from-caronae.md](../../spec/12-differentiation-from-caronae.md) |
| Modelo de negócio (proposta) | [../../spec/14-business-model.md](../../spec/14-business-model.md) |

---

## 2. Proposta inicial informal (25/08/2026)

Transcrição fiel do documento entregue pelo grupo em 25/08/2026 ([PDF original](proposta-inicial-grupo-p.pdf)). O texto não foi editado; só as quebras de linha do PDF foram juntadas em parágrafos. Nessa época o projeto ainda não tinha nome.

> **DESCRIÇÃO – Software para Caronas Universitárias**
>
> **Grupo P (Julio Cesar Menescal, Eduardo Martins e Lucas Pacheco)**
>
> Atualmente, muitos estudantes universitários se deslocam diariamente para a universidade utilizando veículos próprios, enquanto outros dependem de transporte público, aplicativos de transporte ou caronas de colegas. A oferta e a procura por caronas geralmente ocorre de maneira informal, principalmente por meio de grupos de mensagens. Apesar de facilitarem o contato entre os alunos, a grande quantidade de mensagens faz com que ofertas e pedidos de carona sejam facilmente perdidos entre outras conversas, dificultando o encontro entre pessoas com trajetos e horários compatíveis.
>
> Além da falta de organização, esse modelo apresenta questões relacionadas à segurança. Em grupos de mensagens, nem sempre é possível saber claramente quem está oferecendo ou solicitando uma carona e se a pessoa realmente pertence à comunidade universitária. No sistema proposto, motoristas e passageiros deverão possuir cadastro e identificação, permitindo saber previamente com quem irão compartilhar a viagem. O histórico de caronas e as avaliações de outros usuários também poderão fornecer maior confiança aos participantes.
>
> Existe ainda uma barreira social, principalmente para estudantes recém-ingressados que ainda conhecem poucas pessoas e podem se sentir desconfortáveis em pedir carona publicamente em um grupo. Com uma plataforma própria, será possível consultar as ofertas existentes e solicitar uma vaga diretamente pelo sistema.
>
> A proposta é, portanto, centralizar e organizar o compartilhamento de caronas entre membros da comunidade universitária. O motorista poderá informar origem, destino, data, horário e quantidade de vagas disponíveis. Os passageiros poderão pesquisar caronas compatíveis e solicitar uma vaga, cabendo ao motorista aceitar ou recusar a solicitação. O número de vagas será atualizado conforme as confirmações, e os participantes poderão cancelar sua participação antes da viagem.
>
> Após a realização da carona, motoristas e passageiros poderão avaliar a experiência, contribuindo para a construção de um histórico dos usuários. Dessa forma, pretende-se substituir ou complementar a organização informal dos grupos de mensagens por um ambiente centralizado para ofertar, encontrar e solicitar caronas, tornando o processo mais organizado, acessível e seguro.

---

## 3. Como a proposta evoluiu

A proposta virou o produto **UFRJway**, especificado em [`spec/04-product-spec.md`](../../spec/04-product-spec.md). O núcleo é o mesmo (publicar, buscar, pedir vaga, aceitar ou recusar, cancelar, avaliar); o que mudou foi o detalhamento:

| Na proposta (25/08) | No escopo do MVP (spec/04 §3) |
|---|---|
| "cadastro e identificação" | Cadastro só com e-mail institucional (`@ufrj.br` ou `*.ufrj.br`) e código de uso único (OTP); selo "Motorista verificado" após revisão manual de CNH-e, CRLV-e e selfie |
| motorista informa "origem, destino, data, horário e quantidade de vagas" | Toda carona tem uma ponta num campus: **Ida** (pra UFRJ) ou **Volta** (da UFRJ), ponto do campus + bairro ou endereço, horário com tolerância, de 1 a 4 vagas, e opção **recorrente** (os mesmos dias da semana até uma data final; o padrão é o fim do período) |
| "pesquisar caronas compatíveis" | Busca por sentido, bairro/endereço e dia, com filtros "só mulheres" e "só motorista verificado"; **trajetos salvos** com aviso ("Avise-me") e pedido automático opcional; **lista de espera** em carona lotada |
| "cabendo ao motorista aceitar ou recusar" | Mantido (consentimento dos dois lados). Nome completo, placa, WhatsApp, chave Pix e chat só abrem depois da vaga confirmada |
| (não tratava de dinheiro) | **Contribuição pros custos** calculada pelo app e limitada ao custo real dividido pelos ocupantes; pagamento por Pix copia-e-cola direto ao motorista, fora do app; "Ver a conta" e comprovante de rateio |
| "questões relacionadas à segurança" | Conjunto de segurança no MVP: carona só para mulheres, compartilhar viagem com contato de confiança, SOS, "Acompanhar ao vivo" (posição do motorista só durante a carona, com o app aberto), denúncia e bloqueio, código de conduta |
| "participantes poderão cancelar" | Regras de confiabilidade visíveis: cancelamento grátis até 2 h antes; depois disso conta "cancelamento tardio"; não aparecer conta "falta"; 3 faltas suspendem a conta. Sem multa em dinheiro |
| "avaliar a experiência" | Avaliação mútua de 1 a 5, separada por papel (como motorista e como passageiro), mostrada a partir de 3 avaliações; selos (e-mail verificado, motorista verificado, caronas concluídas) |

---

## 4. Método da análise de valor

Usamos as duas pirâmides da Bain & Company apresentadas no deck 10 do Prof. Xexéo ("Valor em Marketing"):

- **B2C — The Elements of Value** (Almquist, Senior e Bloch, HBR, set. 2016; deck 10, slides 14–16): 30 elementos em quatro níveis — **Funcional** (14), **Emocional** (10), **Muda a vida** (5) e **Impacto social** (1).
- **B2B — The B2B Elements of Value** (Almquist, Cleghorn e Sherer, HBR, mar. 2018; deck 10, slides 19–21): 40 elementos em cinco níveis — **Requisitos básicos** (*table stakes*, 4), **Valor funcional** (5), **Facilidade de fazer negócios** (21), **Valor individual** (7) e **Valor inspiracional** (3).

O deck define valor como "a soma dos benefícios e custos tangíveis e intangíveis" (slide 12) e lembra que "o cliente compra a satisfação de um desejo" (Drucker, slide 9). Na revisão (slide 25), as pirâmides aparecem como modelos que "mostram o que se está entregando em projetos". Foi assim que as usamos: para cada elemento escolhido, apontamos **a funcionalidade do MVP que o entrega**. Elemento sem funcionalidade correspondente não entrou.

Regras que seguimos:

- Nomes oficiais em inglês, com a tradução em português. Nos níveis "Muda a vida" e "Impacto social" usamos os termos do slide 16 do deck (Autotranscendência, Esperança, Autorrealização, Motivação, Tradição, Associação/Pertencimento); os demais são tradução nossa.
- Fizemos uma pirâmide B2C por segmento de usuário (**Passageiro** e **Motorista**), porque o mesmo app entrega valores diferentes para cada lado do carro.
- Números citados vêm da especificação (spec/01 §4 reúne os dados da pesquisa de 2016 do Caronaê, com fontes). O que ainda não foi medido com usuários do UFRJway está marcado como **hipótese**.

Legenda das tabelas: a coluna "Funcionalidade" cita a seção de [`spec/04-product-spec.md`](../../spec/04-product-spec.md) onde ela está descrita.

---

## 5. Pirâmide B2C — Passageiro

Quem é: estudante, servidor ou docente da UFRJ que vai ao campus (ou volta dele) sem carro, ou que prefere não usar o próprio. Na planilha de partes interessadas (T1) corresponde a "Passageiro Estudante" e "Servidores/Docentes". Personas da spec: Caio (Letras, mora em Nova Iguaçu, ônibus longo e cansativo) e Luana (mestrado no CCS, sai depois das aulas das 21h e prefere carona só com mulheres).

### 5.1 Funcional

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Economiza tempo** (*Saves time*) | O passageiro não precisa ler dezenas de mensagens de grupo para achar uma carona compatível (o problema central da proposta). A busca já filtra por sentido, bairro e dia, e o trajeto salvo avisa quando aparece uma carona que serve. | Buscar carona (§4.4), trajetos salvos e "Avise-me" (§4.8), "Pedir de novo" (§4.9) |
| **Reduz custo** (*Reduces cost*) | A contribuição é limitada ao custo real da viagem dividido pelos ocupantes, com o motorista pagando a parte dele; o motorista pode até oferecer "Grátis". Não há taxa no MVP. | Contribuição calculada com teto e "Ver a conta" (§4.3, §4.4; spec/05 §3) |
| **Reduz risco** (*Reduces risk*) | Só entra quem tem e-mail da UFRJ; o motorista pode ter o selo de verificado (CNH-e, CRLV-e e selfie revisados). Quem quer pode filtrar "só motorista verificado". A proposta já apontava que, no grupo, "nem sempre é possível saber [...] se a pessoa realmente pertence à comunidade universitária". | Cadastro com e-mail institucional (§4.1), verificação do motorista (§4.2), filtros (§4.4) |
| **Conecta** (*Connects*) | Liga quem tem banco vazio a quem faz o mesmo trajeto. A spec/01 §4 registra cerca de 1,4 ocupante por carro nos centros do Fundão (dados de 2016): os bancos vazios já existem, falta o encontro. | Publicar carona + buscar carona + pedido de vaga (§4.3, §4.4) |
| **Evita aborrecimentos** (*Avoids hassles*) | Some a negociação constrangedora de dinheiro (o valor sugerido e a conta são do app) e o "ainda tem vaga?" no grupo: carona lotada vai para o fim da lista com fila de espera. | "Ver a conta", Pix copia-e-cola, lista de espera (§4.4) |
| **Informa** (*Informs*) | Antes de pedir a vaga, o passageiro vê quem é o motorista (primeiro nome, unidade, selos, nota como motorista, caronas concluídas, faltas do período) e as regras de cancelamento. No dia, vê onde o carro está e quanto falta. | Card e detalhe da carona, perfil público (§4.4, §4.10), "Acompanhar ao vivo" (§4.5) |

### 5.2 Emocional

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Reduz ansiedade** (*Reduces anxiety*) | É o valor emocional mais forte para o passageiro, principalmente à noite. Saber com quem vai, poder escolher carona só com mulheres, mandar a viagem para alguém de confiança e ter o SOS à mão reduzem a preocupação de entrar no carro de um desconhecido. | Carona só para mulheres, compartilhar viagem, SOS, "Acompanhar ao vivo", denúncia e bloqueio (§3, §4.5, §4.7) |
| **Fornece acesso** (*Provides access*) | Dá acesso a uma opção de transporte onde o transporte público é fraco: a spec/01 §5 descreve o serviço de ônibus do Fundão como muito irregular depois das 20h e os ônibus Intercampi com poucas partidas por dia. A carona recorrente vira uma opção fixa na semana. | Caronas recorrentes (§4.3), trajetos salvos (§4.8) |
| **Bem-estar** (*Wellness*) | Trocar uma viagem longa de ônibus por uma carona tende a reduzir o cansaço do deslocamento (persona Caio, que "chega exausto"). **Hipótese**: o efeito ainda não foi medido com usuários. | Buscar carona e caronas recorrentes (§4.3, §4.4) |

### 5.3 Muda a vida

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Associação/Pertencimento** (*Affiliation and belonging*) | A proposta original aponta a "barreira social" do calouro que conhece pouca gente e tem vergonha de pedir carona em público. No UFRJway o pedido é individual e direto ao motorista, dentro de uma comunidade fechada à UFRJ, com unidade e papel visíveis no perfil. Pedir carona deixa de ser exposição e vira parte da vida no campus. | Comunidade restrita a `*.ufrj.br` (§4.1), pedido de vaga com mensagem opcional (§4.4), perfil público (§4.10) |

### 5.4 Impacto social

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Autotranscendência** (*Self-transcendence*) | Ao ocupar um banco que iria vazio, o passageiro participa de algo maior que a própria viagem: menos carros com uma pessoa só no acesso a uma ilha com poucas vias de entrada (spec/01 §1). A redução de tráfego é um interesse registrado na T1 (Moradores da Vila Residencial). **Hipótese**: o efeito agregado depende da adesão. | Todo o fluxo de carona compartilhada |

---

## 6. Pirâmide B2C — Motorista

Quem é: membro da comunidade UFRJ que já dirige até um campus e tem vagas livres. Na T1, "Motorista Estudante" e "Servidores/Docentes". Personas da spec: Bia (Engenharia/CT, sai às 18:10 três vezes por semana, "odeia spam de WhatsApp") e Prof. Marcos (COPPE, atravessa a Ponte todo dia, levaria alunos mas não quer organizar nada).

### 6.1 Funcional

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Reduz custo** (*Reduces cost*) | O rateio cobre parte do combustível e dos pedágios de uma viagem que o motorista faria de qualquer jeito. É **redução de custo**, não renda: o motorista sempre paga a parte dele. | Contribuição sugerida com teto (§4.3; spec/05 §3) |
| **Reduz esforço** (*Reduces effort*) | Publicar uma vez para o período inteiro: a carona recorrente se repete nos dias escolhidos, e "Publicar de novo" refaz uma carona antiga com um toque. O valor sugerido é calculado pelo app. Atende o caso do Prof. Marcos. | Carona recorrente (§4.3), "Publicar de novo" (§4.9) |
| **Organiza** (*Organizes*) | Os pedidos chegam num só lugar, com aceitar/recusar; as vagas se atualizam sozinhas e a carona fecha quando lota; a fila de espera preenche vaga liberada. Substitui o controle de cabeça em várias conversas. | Pedido → aceitar/recusar, lista de espera, "Minhas caronas" (§4.4, §4.9) |
| **Evita aborrecimentos** (*Avoids hassles*) | Sem spam de grupo e sem a "conversa constrangedora sobre dinheiro" (persona Bia): o valor vem calculado, o passageiro paga por Pix copia-e-cola e marca "paguei"; o motorista marca "recebi". | Pix copia-e-cola, "paguei"/"recebi" (§3) |
| **Reduz risco** (*Reduces risk*) | Passageiros também são da UFRJ, têm nota como passageiro e contadores de faltas visíveis antes do aceite. O comprovante de rateio documenta que o valor é divisão de custo, o que importa nos trechos intermunicipais (spec/05 §1). | Cartão do pedido com nota e contadores (§4.4, §4.6), comprovante de rateio (§3) |
| **Informa** (*Informs*) | O quadro de demanda mostra quantas pessoas salvaram trajetos em cada corredor e horário: o motorista sabe se vale a pena publicar antes de publicar. | Demanda por corredor (§3, §4.4) |

### 6.2 Emocional

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Reduz ansiedade** (*Reduces anxiety*) | O motorista escolhe quem leva (consentimento dos dois lados), a chave Pix e a placa só aparecem para quem teve a vaga confirmada, e há denúncia e bloqueio. As regras de cancelamento e falta valem para os dois lados e aparecem na hora da decisão. | Aceitar/recusar, portão de contato (§4.4; spec/05 §6.5), regras visíveis (§4.6) |
| **Valor de distintivo** (*Badge value*) | Os selos "Motorista verificado", "N caronas" e "0 faltas" mostram reputação construída dentro da comunidade, e é por eles que os passageiros escolhem. | Selos e avaliação por papel (§3, §5) |

### 6.3 Muda a vida

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Associação/Pertencimento** (*Affiliation and belonging*) | O motorista passa a fazer parte de uma rede de colegas que se ajudam no deslocamento; o perfil mostra unidade e papel e a carona recorrente cria um grupo fixo de colegas de trajeto. | Perfil com papel e unidade (§4.1), carona recorrente (§4.3), chat da carona (§3) |

### 6.4 Impacto social

| Elemento | Por que escolhemos | Funcionalidade (spec/04) |
|---|---|---|
| **Autotranscendência** (*Self-transcendence*) | É o motivo de quem dá carona sem precisar do dinheiro: ajudar um colega que mora longe ou sai tarde, a ponto de oferecer de graça. O app aceita contribuição "Grátis" justamente para esse motorista. | Contribuição "Grátis" (§4.3), publicar carona |

---

## 7. Elementos B2C que o UFRJway deliberadamente não entrega

| Elemento | Segmento | Por que não |
|---|---|---|
| **Gera dinheiro** (*Makes money*) | Motorista | O UFRJway é carona solidária, não transporte remunerado. A contribuição por passageiro é limitada ao custo real dividido pelos ocupantes e o motorista sempre paga a parte dele (spec/05 §1 e §3). Prometer renda empurraria o produto para a linha do transporte remunerado de passageiros, regulado por SMTR e DETRO-RJ (partes interessadas da T1). Por isso o app nunca usa "ganhos", "corrida" ou "tarifa". |
| **Recompensa** (*Rewards me*) | Motorista e passageiro | Não há pontos, bônus nem programa de fidelidade. Para o motorista seria remuneração disfarçada: bônus em dinheiro, vale-combustível e pontos resgatáveis estão vetados na proposta de modelo de negócio (spec/14 §2, invariante 3). Os selos são reputação, não prêmio. |
| **Integra** (*Integrates*) | Passageiro | Juntar a carona com o resto do deslocamento (próximo BRT, ônibus ou Intercampi a partir do ponto do campus) está planejado, mas é *Should have* da v1.1, fora do MVP (spec/04 §3). Até lá não afirmamos esse valor. |

---

## 8. Pirâmide B2B — cliente institucional (hipótese)

> **Atenção: o B2B aqui é hipótese de modelo.** O MVP do UFRJway é **B2C**: atende Passageiro e Motorista e não tem cliente institucional nem convênio assinado. A análise abaixo descreve o valor que o UFRJway **ofereceria** a uma instituição que o apoiasse, para orientar a conversa com essas partes interessadas. Nada aqui sugere endosso da UFRJ, que é uma restrição registrada na T1 (Reitoria: "proibido sugerir endosso da UFRJ sem convênio assinado").

**Quem seria o cliente B2B.** Partes interessadas da T1 com poder e interesse para apoiar o projeto:

- **UFRJ — Prefeitura Universitária e DISEG**, com a **Reitoria** como instância que assinaria qualquer convênio. Na T1, a Prefeitura quer "controle sobre as vias e os pontos físicos de ônibus/embarque no campus", e a DISEG quer "pontos de embarque monitorados" para "remover alunos de áreas de risco internas". Forma plausível: projeto de extensão ou convênio, como a spec/02 §3 recomenda.
- **Fundo Verde**, como financiador. A T1 registra que ele pode "prover financiamento / viabilidade" e que o Caronaê anterior "morreu por falta de dinheiro de servidor". A spec/01 §7 registra que o conselho do Fundo Verde foi reativado em fev/2026 citando o Caronaê.

### 8.1 Requisitos básicos (*Table stakes*)

| Elemento | Por que escolhemos | Como o UFRJway entrega |
|---|---|---|
| **Conformidade regulatória** (*Regulatory compliance*) | Nenhuma instância da UFRJ apoiaria um app que exponha a universidade a problema legal. Dois riscos pesam: virar transporte remunerado e tratar dados pessoais sem base legal. | Linha da carona solidária com teto de contribuição, máximo de 4 passageiros, sem comissão e comprovante de rateio (spec/05 §1, §3); LGPD com minimização, retenção definida e exclusão de conta no app (spec/05 §4) |
| **Padrões éticos** (*Ethical standards*) | O cliente precisa confiar que o parceiro não vai explorar a comunidade. | Sem venda de dados, sem anúncios e nenhum recurso de segurança pago (spec/14 §3, rejeitados); código de conduta aceito no cadastro (spec/04 §4.1) |
| **Atendimento às especificações** (*Meeting specifications*) | A necessidade da DISEG na T1 é concreta: pontos de embarque monitorados. | Pontos de encontro no campus curados e administráveis, com campo "iluminado" e foto (spec/04 §5); toda carona tem uma ponta num ponto do campus (spec/04 §1) |

### 8.2 Valor funcional

| Elemento | Por que escolhemos | Como o UFRJway entrega |
|---|---|---|
| **Escalabilidade** (*Scalability*) | Ampliar a oferta de transporte ao Fundão por ônibus exige mais veículos e mais operação. A carona usa uma capacidade que já circula: a spec/01 §4 estima cerca de 10 mil carros por dia nos centros principais, com 1,4 ocupante por carro (dados de 2016). | Software que escala com o número de usuários, sem frota própria nem motorista contratado (spec/04 §1, princípio 1) |
| **Inovação** (*Innovation*) | Um financiador como o Fundo Verde apoia projetos novos de mobilidade e sustentabilidade, não a manutenção de algo que já existe. | Caronas recorrentes, trajetos salvos com pedido automático, lista de espera e demanda por corredor (spec/04 §3), recursos que o Caronaê não tinha (spec/12 §2) |

### 8.3 Facilidade de fazer negócios

| Elemento | Por que escolhemos | Como o UFRJway entrega |
|---|---|---|
| **Redução de risco** (*Risk reduction*) | É o que a DISEG busca: menos gente esperando carona em lugar inseguro e um canal para incidentes. | Embarque em pontos curados, SOS (190) e diretório de emergência com os telefones de segurança do campus (spec/02 §6), denúncia com prazo de 48 h (spec/04 §4.7) |
| **Flexibilidade** (*Flexibility*) | A UFRJ não precisa integrar nada para o app funcionar, nem se comprometer de saída. O Caronaê dependia de um acesso interno ao SIGA (spec/12 §2). | Funciona no primeiro dia só com o e-mail institucional (nível A); login CAS/SIGA fica como melhoria se houver convênio (spec/02 §1) |
| **Estabilidade** (*Stability*) | O financiador quer que o projeto sobreviva à formatura dos fundadores. A causa da morte do Caronaê foi o custo de servidor e de lojas de app (spec/12 §1). | Uma só base de código, piso de infraestrutura de cerca de US$ 46/mês (spec/14 §6), operação documentada e fácil de passar adiante (spec/04 §1, princípio 6) |
| **Informação** (*Information*) | A Prefeitura administra vias e pontos de embarque; saber onde há demanda ajuda a decidir onde investir. | Métricas básicas no painel de administração e contagem de demanda por corredor e horário, só agregada (spec/04 §3, §4.4) |

### 8.4 Valor individual

| Elemento | Por que escolhemos | Como o UFRJway entrega |
|---|---|---|
| **Garantia de reputação** (*Reputational assurance*) | O gestor que apoia o projeto põe o próprio nome nele. A preocupação da Reitoria na T1 ("blindagem jurídica") é exatamente esta. | Produto declaradamente não oficial, sem uso da marca da UFRJ (docs/brand/README.md), regras legais e de privacidade documentadas (spec/05) |

### 8.5 Valor inspiracional

| Elemento | Por que escolhemos | Como o UFRJway entrega |
|---|---|---|
| **Responsabilidade social** (*Social responsibility*) | Mobilidade sustentável e segurança dos alunos são pautas do Fundo Verde e da comunidade (T1: Servidores/Docentes, "opção alternativa de mobilidade sustentável para o campus"). | Mais pessoas por carro, carona só para mulheres, ajuda a quem mora longe (o mesmo impacto social da pirâmide B2C, visto pela instituição) |

### 8.6 Elementos B2B que não entregamos

| Elemento | Por que não |
|---|---|
| **Aumento de receita** (*Improved top line*) | A UFRJ é uma instituição pública e não ganha receita com o app. |
| **Integração** (*Integration*) | No MVP não há integração com sistemas da UFRJ (CAS, SIGA). Ela depende de parceria com a TIC e está em *Later* (spec/04 §3; spec/02 §3). |

Outra hipótese de cliente B2B, registrada no modelo de negócio (spec/14 §3) e fora desta análise: programas pagos por empregadores para os próprios funcionários. Esse modelo ainda é proposta, sem aprovação.

---

## 9. Resumo

| Pirâmide | Nível | Passageiro | Motorista |
|---|---|---|---|
| B2C | Funcional | Economiza tempo, Reduz custo, Reduz risco, Conecta, Evita aborrecimentos, Informa | Reduz custo, Reduz esforço, Organiza, Evita aborrecimentos, Reduz risco, Informa |
| B2C | Emocional | Reduz ansiedade, Fornece acesso, Bem-estar (hipótese) | Reduz ansiedade, Valor de distintivo |
| B2C | Muda a vida | Associação/Pertencimento | Associação/Pertencimento |
| B2C | Impacto social | Autotranscendência | Autotranscendência |
| B2C | Não entrega | Integra (v1.1), Recompensa | Gera dinheiro, Recompensa |

| Pirâmide | Nível | Cliente institucional (hipótese: UFRJ — Prefeitura/DISEG/Reitoria; Fundo Verde) |
|---|---|---|
| B2B | Requisitos básicos | Conformidade regulatória, Padrões éticos, Atendimento às especificações |
| B2B | Valor funcional | Escalabilidade, Inovação |
| B2B | Facilidade de fazer negócios | Redução de risco, Flexibilidade, Estabilidade, Informação |
| B2B | Valor individual | Garantia de reputação |
| B2B | Valor inspiracional | Responsabilidade social |
| B2B | Não entrega | Aumento de receita, Integração |

A leitura geral: o UFRJway concentra valor na base funcional (tempo, custo, risco, organização) e no emocional **Reduz ansiedade**, que é o que diferencia o app do grupo de mensagens. O valor de topo (pertencimento e autotranscendência) vem do recorte de comunidade fechada à UFRJ. O "não entregamos **Gera dinheiro**" é uma escolha de projeto, não uma lacuna.

---

## 10. Referências

- ALMQUIST, Eric; SENIOR, John; BLOCH, Nicolas. **The Elements of Value**. *Harvard Business Review*, set. 2016. Disponível em: <https://hbr.org/2016/09/the-elements-of-value>. Lista dos 30 elementos: <https://media.bain.com/elements-of-value/>.
- ALMQUIST, Eric; CLEGHORN, Jamie; SHERER, Lori. **The B2B Elements of Value**. *Harvard Business Review*, mar. 2018. Disponível em: <https://hbr.org/2018/03/the-b2b-elements-of-value>. Lista dos 40 elementos: <https://media.bain.com/b2b-eov/>.
- XEXÉO, Geraldo. **Valor em Marketing** (deck 10, ESECI202302 0015 0300 Valor 03). EEL873 — Engenharia de Software, UFRJ, 2026/2. Slides 9 e 12 (conceito de valor), 14–16 (Elementos do Valor B2C), 19–21 (Elementos do Valor B2B) e 25 (revisão).
- GRUPO P. **Descrição – Software para Caronas Universitárias** (proposta inicial informal). EEL873, 25 ago. 2026. [PDF](proposta-inicial-grupo-p.pdf).
- GRUPO P. **Partes Interessadas — UFRJway** (planilha T1, 17 partes interessadas). EEL873, set. 2026.
- GRUPO P. **Especificação do UFRJway**: [`spec/01`](../../spec/01-problem-and-context.md), [`spec/02`](../../spec/02-ufrj-ecosystem-integration.md), [`spec/04`](../../spec/04-product-spec.md), [`spec/05`](../../spec/05-legal-safety-privacy.md), [`spec/12`](../../spec/12-differentiation-from-caronae.md), [`spec/14`](../../spec/14-business-model.md).
