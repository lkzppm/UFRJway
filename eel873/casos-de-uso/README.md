# Casos de Uso — UFRJway

> **Versão em PDF (relatório da entrega):** [EEL873_2026-2_Casos-de-Uso-UFRJway.pdf](EEL873_2026-2_Casos-de-Uso-UFRJway.pdf)

**EEL873 — Engenharia de Software · 2026/2 · Prof. Geraldo Xexéo · turma 15208**
**Grupo P:** Julio Cesar Menescal, Eduardo Martins, Lucas Pereira Pacheco de Medeiros

> **Enunciado:** "Desenvolva o DIAGRAMA DE CASOS DE USO completo para o seu projeto. Cada aluno do grupo deve descrever de forma COMPLETA UM DOS CASOS DE USO (um por aluno apenas), escolhidos entre os maiores."

O projeto é o **UFRJway**, aplicativo de carona solidária da comunidade UFRJ: quem já vai de carro oferece as vagas livres, quem precisa pede uma vaga e os custos da viagem são divididos por Pix direto ao motorista, sem lucro. O escopo modelado é o do **MVP** (`spec/04-product-spec.md` §3, itens *Must have*); as regras de negócio vêm de `spec/05-legal-safety-privacy` e `spec/13-mvp-api-contract`. Os slides do professor são citados como *deck NN, slide N* (32 = Introdução, 33 = Diagramas e Níveis de Abstração, 34 = Narrativa, 35 = Análise).

## Entregáveis

| Arquivo | Conteúdo | Responsável |
|---|---|---|
| [`diagrama-casos-de-uso.svg`](diagrama-casos-de-uso.svg) / [`.png`](diagrama-casos-de-uso.png) | Diagrama de casos de uso completo do MVP | Grupo P |
| [`diagrama-casos-de-uso.puml`](diagrama-casos-de-uso.puml) | Fonte do diagrama (PlantUML): atores, casos de uso e relações | Grupo P |
| [`UC-06_Oferecer-Carona.md`](UC-06_Oferecer-Carona.md) | Descrição completa de UC-06 Oferecer carona | **Lucas Pereira Pacheco de Medeiros** |
| [`UC-09_Solicitar-Vaga-Em-Carona.md`](UC-09_Solicitar-Vaga-Em-Carona.md) | Descrição completa de UC-09 Solicitar vaga em carona | **Julio Cesar Menescal** |
| [`UC-13_Realizar-Carona.md`](UC-13_Realizar-Carona.md) | Descrição completa de UC-13 Realizar carona | **Eduardo Martins** |
| [`desenhar-diagrama.py`](desenhar-diagrama.py) | Script que desenha a figura a partir do `.puml` | Grupo P |

## 1. Diagrama

![Diagrama de Casos de Uso do UFRJway](diagrama-casos-de-uso.svg)

### Como ler

| Elemento | Notação | Slide |
|---|---|---|
| Fronteira do sistema | Retângulo "UFRJway"; o que está dentro é o sistema, o que está fora são atores. Escopo: sistema, caixa-preta. | deck 33, slides 5, 36, 38, 40; deck 35, slide 6 |
| Ator pessoa | Boneco | deck 33, slide 5 |
| Ator outro sistema | Retângulo com «actor» (notação de classe com estereótipo) | deck 33, slides 6–7; deck 32, slide 20 |
| Posição dos atores | Atores com objetivos à esquerda, atores com responsabilidades (que atendem o sistema) à direita | deck 33, slide 18 |
| Caso de uso | Elipse com nome "verbo no infinitivo + objeto" | deck 32, slide 29 |
| Associação | Linha simples: o ator participa de alguma história do caso de uso, sem garantia de participar sempre | deck 33, slide 10 |
| Generalização de atores | Linha cheia com triângulo vazado no "pai" | deck 33, slides 15–17 |
| «include» | Tracejada do caso base para o incluído; o incluído é sempre executado inteiro quando chamado | deck 33, slides 21–24 |
| «extend» | Tracejada da extensão para o caso base, inserida num ponto de extensão quando a condição é verdadeira | deck 33, slides 25–29 |
| Nível | Sem sufixo = objetivo do usuário; "-" = subfunção; "+" = sumário | deck 33, slide 48 |

A figura é desenhada a partir do `.puml` por `desenhar-diagrama.py`, que só acrescenta as posições (o layout automático do PlantUML cruzava linhas sobre as elipses). Para regenerar: `python3 desenhar-diagrama.py` (gera o `.svg` e, com `rsvg-convert`, o `.png`); para a versão de layout automático: `java -jar plantuml.jar -tsvg diagrama-casos-de-uso.puml`.

## 2. Atores

Tabela no formato do exercício do deck 32, slide 24. Os nomes são os papéis canônicos do projeto, iguais aos das histórias de usuário e da priorização MoSCoW. Evitamos "Usuário" como ator, que "não significa nada" (deck 32, slide 21).

| Ator | Tipo | Exemplos de instâncias (planilha T1) | Pede ações? | Recebe informações? | Fornece serviço? |
|---|---|---|---|---|---|
| **Membro da comunidade UFRJ** (abstrato) | Pessoa física | Qualquer estudante, servidor ou docente com e-mail da UFRJ | Sim: entrar, manter perfil, conversar, compartilhar, SOS, avaliar, denunciar, bloquear | Sim | Não |
| **Passageiro** | Pessoa física | Passageiro Estudante; Servidores/Docentes | Sim: buscar e pedir vaga, cancelar pedido, salvar trajetos, pagar a contribuição | Sim | Não |
| **Motorista** | Pessoa física | Motorista Estudante; Servidores/Docentes | Sim: cadastrar o carro, oferecer e cancelar caronas, responder pedidos, conduzir a carona | Sim | Não |
| **Administrador** | Pessoa física (equipe de moderação) | Equipe que opera o piloto; a persona Ana, voluntária do DCE, usa o painel de administração (spec 04 §2) | Sim: verificar documentos, tratar denúncias, manter pontos de encontro, ver métricas | Sim | Não |
| **Contato de confiança** | Pessoa física, fora da UFRJ ou não | Familiar ou amigo indicado pelo usuário | Não | Sim: link da viagem, posição do motorista, mensagem de SOS | Não |
| **Serviço de e-mail** | Outro sistema | Provedor de envio do código de acesso (spec 05 §4 cita Resend como operador) | Não | Não | Sim: entrega o código de uso único |
| **Serviço de notificações** | Outro sistema | Expo Push (spec 04 §5) | Não | Não | Sim: entrega os avisos no celular |
| **Serviço de mapas** | Outro sistema | Busca de endereço (Photon ou Google Places), mapas (MapLibre com OpenFreeMap), rotas (spec 06 §1; spec 04 §4.4–4.5) | Não | Não | Sim: sugestões de endereço, endereço de um ponto, rota e horário previsto |

**Generalização de atores** (deck 33, slides 15–17): Passageiro e Motorista são especializações de *Membro da comunidade UFRJ*. Tudo o que o Membro faz (entrar, manter perfil, conversar no chat, compartilhar a viagem, acionar SOS, apoiar o UFRJway, avaliar, denunciar, bloquear) vale para os dois, o que simplifica as linhas do diagrama, como no exemplo do Profissional de Saúde (deck 33, slide 16). Uma mesma pessoa pode ser Passageiro num dia e Motorista em outro: usuários e atores são N:M (deck 32, slide 19). O Administrador não é especialização do Membro: ele age pelo site interno de administração.

**Quem fica fora da fronteira:** a UFRJ e seus sistemas (não há integração no MVP; CAS/SIGA é "Later", spec 04 §3), o banco do passageiro e do motorista (o Pix é feito fora do aplicativo, spec 05 §6.1), o 190 (o SOS só disca, pelo telefone) e o aplicativo Vio do Senatran, que o Administrador usa no próprio celular para conferir o QR da CNH.

## 3. Casos de uso

Todos estão no nível de **objetivo do usuário** ("uma pessoa, uma sessão", deck 33, slide 47; deck 35, slide 5), exceto UC-25, uma **subfunção** fatorada por «include». Os nomes seguem "verbo no infinitivo + objeto" (deck 32, slide 29), vários com verbos da lista do deck 35, slide 12 (Solicitar, Realizar, Avaliar, Consultar).

| ID | Caso de uso | Atores | Descrição breve (deck 34, slide 15) |
|---|---|---|---|
| UC-01 | Entrar com e-mail da UFRJ | Membro; Serviço de e-mail | Entra com o código enviado ao e-mail `@ufrj.br` (o servidor recusa outros domínios); no primeiro acesso preenche o perfil, declara ter 18+ e aceita código de conduta, termos e privacidade. Variação: "Entrar com Google" com conta de endereço da UFRJ. |
| UC-02 | Manter perfil | Membro | Altera foto, vínculo, unidade, gênero (opcional), WhatsApp (opcional), contato de confiança e preferências de notificação. |
| UC-03 | Excluir conta | Membro | Exclui a conta pelo aplicativo: anonimiza o perfil e cancela caronas e pedidos futuros (não vale durante carona em andamento). |
| UC-04 | Cadastrar-se como motorista | Motorista | Cadastra o carro (modelo, cor, placa, até 4 lugares), envia CNH-e, CRLV-e e selfie, faz as declarações e informa a chave Pix (opcional); fica "Em análise". |
| UC-05 | Verificar documentos de motorista | Administrador; Serviço de notificações | Confere os documentos (QR da CNH no app Vio), aprova ou reprova com motivo; as imagens são apagadas depois da decisão e o motorista é avisado. |
| **UC-06** | **Oferecer carona** | Motorista; Serviço de mapas; Serviço de notificações | Publica uma carona única ou recorrente (sentido, ponto do campus, bairro, horário, vagas, contribuição até o teto, só mulheres); passageiros com trajeto que combina são avisados. **Descrição completa: Lucas.** |
| UC-07 | Cancelar carona oferecida | Motorista; Serviço de notificações | Cancela uma carona futura; os passageiros são avisados e, se havia passageiro aceito, conta um cancelamento do motorista. |
| UC-08 | Responder pedido de vaga | Motorista; Serviço de notificações | Aceita ou recusa cada pedido (manual, automático ou vindo da lista de espera), vendo a avaliação como passageiro e os contadores de quem pede. |
| **UC-09** | **Solicitar vaga em carona** | Passageiro; Serviço de mapas; Serviço de notificações | Busca caronas por sentido, ponto do campus, endereço e dia, vê a conta da contribuição e pede a vaga (ou entra na lista de espera) até o aceite do motorista. **Descrição completa: Julio.** |
| UC-10 | Cancelar pedido de vaga | Passageiro; Serviço de notificações | Cancela um pedido aguardando, aceito ou na lista de espera; livre até 2 h antes, depois conta cancelamento tardio. |
| UC-11 | Manter trajetos salvos | Passageiro | Cria, edita, pausa, renova e exclui trajetos salvos, com "Me avise" e "Pedir vaga automaticamente" (até 10 trajetos, 3 automáticos). |
| UC-12 | Conversar no chat da carona | Membro; Serviço de notificações | Troca mensagens de texto com o motorista e os passageiros de vaga confirmada; filtro de ameaças e ofensas; só leitura 24 h depois da carona. |
| **UC-13** | **Realizar carona** | Motorista; Passageiro; Serviço de notificações | Do lembrete de 60 min antes à conclusão: confirmar presença, "Saindo", "Estou no ponto", "Cheguei no ponto", faltas e "Concluída". **Descrição completa: Eduardo.** |
| UC-14 | Acompanhar carona ao vivo | Motorista; Passageiro; Contato de confiança; Serviço de mapas | Mapa com a posição do motorista, a rota, o destino e o horário previsto, de 30 min antes da partida ao fim; só com o app aberto. «extend» UC-13. |
| UC-15 | Compartilhar viagem | Membro; Contato de confiança | Envia ao contato de confiança um link da viagem (motorista, carro, ponto, horário) que expira 6 h depois do fim; automático à noite, se ligado. «extend» UC-13. |
| UC-16 | Acionar SOS | Membro; Contato de confiança | Disca 190, registra o evento e a posição e abre a mensagem para o contato de confiança, que a própria pessoa envia; o diretório de emergência fica a um toque. «extend» UC-13. |
| UC-17 | Pagar contribuição via Pix | Passageiro; Motorista; Serviço de notificações | Mostra o valor devido e o Pix copia-e-cola da chave do motorista; o passageiro marca "Paguei", o motorista "Recebi"; gera o comprovante de rateio. «include» UC-25. |
| UC-18 | Apoiar o UFRJway | Membro | Na tela de carona concluída, oferece uma contribuição voluntária ao UFRJway por Pix (sem taxa no MVP). |
| UC-19 | Avaliar participante | Membro | Dá nota de 1 a 5 e comentário curto a quem viajou junto; a nota conta para o papel que a pessoa teve na carona (motorista ou passageiro). |
| UC-20 | Denunciar pessoa | Membro | Denuncia a partir do perfil, da carona ou de uma mensagem, com categoria e texto; o contexto do chat vai junto. |
| UC-21 | Bloquear pessoa | Membro; Serviço de notificações | Bloqueia alguém: as caronas e mensagens de um somem para o outro, e vaga aceita entre os dois em carona futura é desfeita sem contar contra ninguém. |
| UC-22 | Tratar denúncia | Administrador | Analisa a fila de denúncias (prazo de 48 h) e decide advertir, suspender ou banir, com texto de devido processo. |
| UC-23 | Manter pontos de encontro | Administrador | Cadastra e edita os pontos de encontro do campus (nome, campus, descrição, coordenadas, iluminado, foto). |
| UC-24 | Consultar métricas do serviço | Administrador | Vê as métricas básicas do piloto no painel de administração (spec 04 §3; os eventos medidos estão no spec 04 §5, Analytics). |
| UC-25 | Calcular contribuição- | (subfunção) | Calcula custo da viagem, valor sugerido, teto e valor devido por passageiro, com preço de combustível e pedágios do servidor. Incluído por UC-06 e UC-17. |

### Relações entre casos de uso

| Relação | Por quê | Slide |
|---|---|---|
| UC-06 «include» UC-25 e UC-17 «include» UC-25 | O cálculo da contribuição é obrigatório nos dois e precisa ser feito de um único jeito (o aplicativo e o servidor usam a mesma fórmula e os mesmos vetores de teste, spec 05 §3.0). É comportamento comum fatorado, não um objetivo do ator. | deck 33, slides 21, 23, 32 |
| UC-14, UC-15 e UC-16 «extend» UC-13 | São comportamentos opcionais ou excepcionais, inseridos na carona só quando a condição ocorre, nos pontos de extensão *acompanhamento*, *compartilhamento* e *emergência*. O SOS é o caso típico do "alarme" do slide. | deck 33, slides 25, 29, 32 |
| Passageiro, Motorista → Membro (generalização) | Os dois papéis fazem tudo o que o membro faz. | deck 33, slides 15–17 |

**O que não virou «include»:** "entrar com e-mail" não é incluído em todos os casos; estar autenticado é **pré-condição**, garantida pelo resto do sistema (deck 34, slide 24). **O que não virou caso de uso:** operações de um passo, como "ver a conta", "entrar na lista de espera", "marcar falta" ou "consultar o diretório de emergência", estão dentro dos casos maiores como alternativas; separá-las seria decomposição funcional (deck 35, slide 7). Pagamento e avaliação ficaram como casos próprios, e não como extensões de UC-13, porque são objetivos completos que o participante também faz depois, fora da carona.

### Um caso de uso de nível sumário

Para mostrar como os casos de objetivo do usuário se ligam (deck 33, slides 43–45 e 49), o objetivo maior do passageiro pode ser escrito em nível sumário, com cada passo sendo um caso do diagrama:

> **Caso de uso:** Ir à UFRJ de carona+ · **Ator primário:** Passageiro · **Escopo:** UFRJway · **Nível:** Sumário
> 1. O Passageiro entra com o e-mail da UFRJ (UC-01).
> 2. O Passageiro salva o trajeto que faz toda semana (UC-11).
> 3. O Passageiro pede uma vaga numa carona que combina (UC-09).
> 4. O Passageiro faz a carona com o Motorista (UC-13).
> 5. O Passageiro paga a contribuição por Pix (UC-17).
> 6. O Passageiro avalia o Motorista (UC-19).

### O que ficou fora do diagrama (escopo do MVP)

Itens *Should*, *Later* e *Out of scope* do spec 04 §3 não viram casos de uso: alternativa de transporte público a partir do ponto, botão de WhatsApp depois do aceite, modelos de carona com calendário de feriados, indicação e ranking (Should, v1.1); verificação por CAS/SIGA, corredores entre campi, **taxa por vaga** e passe semestral (Later); chamada sob demanda, mapa de motoristas próximos, localização em segundo plano, comissão percentual, carteira, menores de 18 anos e usuários de fora da UFRJ (fora do escopo).

## 4. Os três casos descritos e o critério de escolha

O enunciado pede um caso por aluno, "escolhidos entre os maiores". Usamos três critérios:

1. **Centralidade:** os três formam o fluxo que entrega o valor do produto, oferecer → pedir → realizar, que é também a funcionalidade central que o deck 35, slide 24 manda priorizar.
2. **Tamanho:** são os casos com mais condições alternativas, regras de negócio e atores. Os demais casos cabem em uma descrição breve (deck 34, slide 15); estes três não.
3. **Um por papel principal:** cada um tem um ator primário diferente ou uma combinação diferente (Motorista; Passageiro; Motorista e Passageiro juntos), o que reparte o trabalho de forma equilibrada.

| Caso de uso | Responsável | Passos no fluxo principal | Fluxos alternativos e de exceção | Regras de negócio | Requisitos especiais | Atores no diagrama | Relações |
|---|---|:-:|:-:|:-:|:-:|:-:|---|
| [UC-06 Oferecer carona](UC-06_Oferecer-Carona.md) | Lucas Pereira Pacheco de Medeiros | 16 | 24 | 13 | 6 | 3 | «include» UC-25 |
| [UC-09 Solicitar vaga em carona](UC-09_Solicitar-Vaga-Em-Carona.md) | Julio Cesar Menescal | 14 | 29 | 12 | 7 | 3 | — |
| [UC-13 Realizar carona](UC-13_Realizar-Carona.md) | Eduardo Martins | 13 | 17 | 12 | 6 | 3 | 3 pontos de extensão (UC-14, UC-15, UC-16) |

### Modelo de narrativa usado nas três descrições

O mesmo modelo nos três arquivos, montado a partir dos slides:

- **Cabeçalho:** caso de uso com o sufixo de nível, ator primário, escopo e nível, como nos exemplos do deck 33, slides 49–51.
- **Forma:** descrição numerada (deck 34, slide 7), detalhamento **expandido** (deck 34, slide 13).
- **Seções** do caso de uso expandido do deck 34, slide 20: atores, gatilho, interessados, pré-condições, pós-condições de sucesso, cenário principal, extensões (fluxos alternativos), requisitos especiais, variações tecnológicas e de dados, frequência, questões em aberto (slides 21–33).
- **Cenário principal** sem condições nem ramificações; cada passo é troca de informação, validação ou mudança de estado (deck 34, slides 26–27).
- **Fluxos alternativos** numerados pelo passo onde ocorrem (`3a`, `3b`, …), com condição, ações corretivas e finalização (deck 34, slides 18, 29–30), agrupados pelos três tipos do deck 34, slide 28: alternativa comum, erro nos dados e erro de processamento ou do sistema (este último corresponde às "exceções e erros" do deck 32, slide 36).
- **Regras de negócio** numa tabela à parte, com a fonte no spec, porque fórmulas, estados e cardinalidades não entram na narrativa (deck 35, slide 23).
- **Sucesso parcial e falha** registrados, porque um caso de uso conta como completar, completar parcialmente ou falhar na tarefa (deck 32, slide 16).

## 5. Rastreabilidade: caso de uso → épicos das histórias de usuário

Os IDs das histórias ainda não estão fixados; a ligação é feita pelo nome do épico.

| Caso de uso | Épico principal | Outros épicos |
|---|---|---|
| UC-01 Entrar com e-mail da UFRJ | Conta e acesso | Privacidade/LGPD (aceite de termos e privacidade) |
| UC-02 Manter perfil | Perfil e verificação | Notificações (preferências); Segurança (contato de confiança); Privacidade/LGPD |
| UC-03 Excluir conta | Privacidade/LGPD | Conta e acesso |
| UC-04 Cadastrar-se como motorista | Perfil e verificação | Rateio e pagamento (chave Pix) |
| UC-05 Verificar documentos de motorista | Administração | Perfil e verificação; Notificações |
| UC-06 Oferecer carona | Oferecer carona | Rateio e pagamento (teto); Trajetos salvos e lista de espera (aviso e pedido automático); Notificações |
| UC-07 Cancelar carona oferecida | Oferecer carona | Notificações; Dia da carona (confiabilidade) |
| UC-08 Responder pedido de vaga | Oferecer carona | Trajetos salvos e lista de espera; Notificações |
| UC-09 Solicitar vaga em carona | Buscar e pedir carona | Trajetos salvos e lista de espera; Rateio e pagamento ("Ver a conta"); Segurança (só mulheres, portão de contato); Notificações |
| UC-10 Cancelar pedido de vaga | Buscar e pedir carona | Trajetos salvos e lista de espera; Notificações |
| UC-11 Manter trajetos salvos | Trajetos salvos e lista de espera | Notificações; Privacidade/LGPD |
| UC-12 Conversar no chat da carona | Dia da carona | Segurança (filtro); Notificações |
| UC-13 Realizar carona | Dia da carona | Notificações; Segurança |
| UC-14 Acompanhar carona ao vivo | Dia da carona | Segurança; Privacidade/LGPD |
| UC-15 Compartilhar viagem | Segurança | Dia da carona |
| UC-16 Acionar SOS | Segurança | Dia da carona |
| UC-17 Pagar contribuição via Pix | Rateio e pagamento | Notificações |
| UC-18 Apoiar o UFRJway | Rateio e pagamento | — |
| UC-19 Avaliar participante | Avaliações | — |
| UC-20 Denunciar pessoa | Segurança | Administração |
| UC-21 Bloquear pessoa | Segurança | Notificações |
| UC-22 Tratar denúncia | Administração | Segurança |
| UC-23 Manter pontos de encontro | Administração | — |
| UC-24 Consultar métricas do serviço | Administração | — |
| UC-25 Calcular contribuição- | Rateio e pagamento | Oferecer carona |

Todos os doze épicos têm pelo menos um caso de uso.

## 6. Onde inferimos (slides sem texto e convenções fora dos slides)

O texto dos slides foi extraído automaticamente; imagens e diagramas não vieram. Onde a notação dependia deles, seguimos a UML 2.5 (OMG, 2017), que o próprio deck 33 adota (slide 5), e o Cockburn (2001), da bibliografia dos decks.

| Onde | O que faltava | O que fizemos |
|---|---|---|
| deck 33, slides 4, 9, 20, 52, 56 (sem texto) e 7, 11, 19, 30, 33 (só título) | Figuras de notação alternativa, exemplos de diagrama e "Exemplos UML 2.5" | Notação padrão da UML 2.5: boneco, elipse, retângulo de fronteira com o nome do sistema. |
| deck 33, slides 21 e 25 | O sentido das setas aparece só na figura | Seguimos a UML 2.5: «include» do base para o incluído; «extend» da extensão para o base. |
| deck 33, slide 25 ("inserida em um ponto de extensão") | Como desenhar o ponto de extensão | Compartimento "pontos de extensão" dentro da elipse de UC-13 e o nome do ponto no rótulo de cada «extend» (UML 2.5). |
| deck 33, slides 6–7 | Desenho da notação de classe | Retângulo com «actor» para os atores que são outros sistemas. |
| deck 32, slide 10 ("Narrativa em formulário"), deck 34, slides 4, 12, 19, 34 (sem texto) | O formulário exemplo é imagem | Cabeçalho em tabela com os campos dos exemplos do deck 33, slides 49–51, e as seções do deck 34, slide 20. |
| Marcação `*a` nas extensões | Não aparece no texto dos slides | Convenção de Cockburn (2001) para "em qualquer passo"; explicada em cada arquivo. |
| deck 35, slides 4 e 8 (sem texto) | Conteúdo desconhecido | Nada inferido; o texto dos slides vizinhos (5–7 e 9) bastou para o método de levantamento. |

Também marcamos no texto dos casos o que é **hipótese**: a frequência de uso (não medida; as métricas do piloto vão medir), a falha do serviço de mapas (o spec só define a lista de bairros como caminho de reserva) e os avisos "Estou no ponto" e "Cheguei no ponto" (no escopo Must, mas sem função no contrato do MVP).

## 7. Fontes

- Slides de Geraldo Xexéo, EEL873: deck 32 (Casos de Uso — Introdução), deck 33 (Diagramas e Níveis de Abstração), deck 34 (Narrativa), deck 35 (Análise).
- Cockburn, A. *Writing Effective Use Cases*. Addison-Wesley, 2001. OMG. *Unified Modeling Language* 2.5.1, 2017. (Bibliografia dos decks.)
- Especificação do UFRJway: `spec/04-product-spec.md` (§2 personas, §3 escopo MVP, §4 fluxos, §5 requisitos), `spec/05-legal-safety-privacy/` (§1, §3 teto da contribuição, §4 LGPD, §5 segurança, §6 pagamentos), `spec/06-architecture-and-stack/` (§1 decisões, §7 requisitos não funcionais), `spec/13-mvp-api-contract/` (§6 funções, §6.3 portão de contato, §6.5 pedido automático, §6.6 lista de espera, §6.8 notificações), `spec/11-roadmap-and-open-questions/` (questões Q22, Q23, Q30).
- Planilha T1 de partes interessadas do Grupo P (entregue em 14/09/2026), para os interessados de cada caso.
