# Histórias do Usuário — UFRJway

**EEL873 — Engenharia de Software · 2026/2 · Prof. Geraldo Xexéo**  
**Grupo P:** Julio Cesar Menescal, Eduardo Martins, Lucas Pacheco

Planilha Google: https://docs.google.com/spreadsheets/d/1NDd0B9fVvSE6UUclrC3XMlhVfflat7feG0TLdciXcMk/edit

## 1. Enunciado

> Escreva as Histórias do Usuário para o seu sistema. Apresente o resultado em uma planilha do Google. Na primeira aba devem estar identificadas as partes interessadas, da tarefa anterior. A segunda aba será das histórias do usuário. Os campos devem ser: Papel (WHO), Requisito (WHAT), MOTIVO (WHY).

## 2. Arquivos

| Arquivo | Conteúdo |
|---|---|
| `EEL873_2026-2_Historias-do-Usuario_Grupo-P.xlsx` | Fonte da planilha Google. Abas: **Partes Interessadas** (cópia da aba T1 entregue em 15/09/2026, 17 partes, sem alteração), **Histórias do Usuário** (formato da planilha exemplo do professor) e **TX Histórias do Usuário** (frase "Como um(a) … desejo … para …"). O formato .xlsx não aceita ":" em nome de aba; no Google Sheets ela pode voltar ao nome da planilha do professor, "TX: Histórias do Usuário". |
| `historias-do-usuario.csv` | Mesmas colunas da aba **Histórias do Usuário**. |
| `README.md` | Este arquivo. |

A aba principal segue a planilha exemplo do professor: título, linha de grupos (**Campos Iniciais Obrigatórios**: Quem, O que, Por que; **Informações Adicionais**: Conversação, Confirmação; **Campos Opcionais**: Quando, Onde, Por Quanto) e linha de cabeçalho. Foram acrescentados **ID** no início e, no fim, o grupo **Organização do backlog**: Prioridade (MoSCoW), Épico e Parte interessada (T1), que liga cada história à primeira aba.

## 3. Método

1. **Partes interessadas → quem usa o sistema → o que querem → para quê**, o passo a passo do deck 30, slide 37. A lista de partes interessadas é a da T1, sem acréscimos.
2. **Fonte do escopo:** `spec/04-product-spec.md` §3 (escopo do MVP: *Must have* e *Should have (v1.1)*) e §4 (fluxos), com detalhes de `spec/05` (segurança e LGPD), `spec/09` (pontos de encontro), `spec/10` (crescimento) e `spec/13` (contrato do MVP). Itens *Later* e *Out of scope* do spec ficam fora (Won't nesta versão).
3. **Uma funcionalidade por história**, escrita na linguagem do usuário e testável (INVEST, deck 30, slides 28 e 39). Histórias grandes foram quebradas nas fronteiras CRUD e nos passos do fluxo (deck 31, slides 7 e 8): por exemplo, publicar recorrente e encerrar recorrente; salvar trajeto e pausar/renovar trajeto.
4. **Agrupamento em épicos** por tema, como no story map (deck 31, slides 5, 6 e 12).
5. **Prioridade MoSCoW** (deck 11, slide 10): Must = item *Must have* do spec 04 §3 ou passo de um fluxo do §4 que o realiza; Should = item *Should have (v1.1)*. Uma exceção declarada: a exportação dos dados em JSON (US-67) vem do spec 05 §4 e não está na lista do §3, por isso entrou como Should.

## 4. Regras do deck 30 aplicadas

| Regra (deck 30) | Como foi aplicada |
|---|---|
| Cartão: Papel/Quem, O que/Objetivo, Interesse/Por que (slide 4) e as partes essenciais ator, ação e justificativa (slide 22) | Colunas Quem, O que e Por que preenchidas em todas as histórias. O Por que diz o interesse do ator, não repete a ação. |
| O ator pede algo **para si mesmo** (slides 7 e 12) | Cada história está na voz de quem usa a função. Partes interessadas que não usam o sistema (Reitoria UFRJ, SMTR e DETRO-RJ, Encarregado de LGPD, Lojas de App, TIC / UFRJ, Prefeitura Universitária, Fundo Verde) não ganharam histórias "para os outros": suas exigências são restrições, que o deck manda escrever diretamente e não como histórias (slide 9). Elas aparecem nas confirmações e na coluna *Parte interessada (T1)* das histórias que as atendem. A DISEG - UFRJ ganhou uma história porque pede algo para si: ser acionada pelo diretório de emergência (US-44). |
| Formato "Como um [papel] eu desejo [objetivo] de forma a [razão]" (slide 13) | Aba **TX Histórias do Usuário**, no formato da aba TX do professor (Como um(a) · Papel · desejo · Pedido/Requisito · para · Motivação/Justificativa). |
| 3C: cartão, **conversação** e **confirmação** (slide 15; cartão e verso nos slides 16 e 17) | Conversação e Confirmação preenchidas em todas as histórias, inclusive nas Should. A Confirmação lista critérios numerados, verificáveis por teste. |
| Critérios explícitos, com exemplos, dizendo também o que o sistema **não precisa** fazer (slides 29 e 30) | Confirmações com valores e textos concretos ("1 de 3", "Link expirado ou inválido", 2 h, 48 h) e itens "Não precisa: …" quando o limite do escopo importa (ex.: US-01, US-05, US-28, US-39). |
| Ator específico (slide 22) e histórias que atendem mais de um usuário (slide 23) | "Motorista (mulher)" e "Passageiro (mulher)" nas histórias de só mulheres; "Passageiro ou Motorista" só onde a função e o motivo são os mesmos para os dois (login, chat, denúncia, bloqueio, exclusão de conta). |
| 6W2H: Quando, Onde, Por Quanto (slides 19 e 26) | Quando e Onde preenchidos (momento de uso e tela). **Por Quanto** (tamanho em pontos de história, slide 26) ficou em branco: a estimativa é do grupo e entra no tópico de métricas da disciplina. |
| INVEST (slides 28 e 39) | Histórias pequenas, com valor para o usuário, sem tarefas técnicas, e testáveis pela Confirmação. Restrições não funcionais (LGPD, rateio sem lucro, sem pagamento pelo app) ficaram como critérios de aceitação. |

## 5. Papéis

| Papel | Quem é | Parte interessada da T1 |
|---|---|---|
| Passageiro | Membro da comunidade UFRJ que pede carona | Passageiro Estudante; Servidores/Docentes |
| Motorista | Membro da comunidade UFRJ que oferece a carona que já faria | Motorista Estudante; Servidores/Docentes |
| Administrador | Equipe de moderação: verifica documentos, trata denúncias, gerencia pontos de encontro | Equipe de Desenvolvimento; DCE/CAs (persona Ana, voluntária do DCE, do spec 04 §2) |
| Contato de confiança | Pessoa que recebe o link de compartilhamento da viagem. Ator externo canônico, não é parte interessada da T1 | — |
| DISEG - UFRJ | Segurança do campus, acionada pelo diretório de emergência | DISEG - UFRJ |

## 6. Contagem

**Total: 67 histórias** (61 Must, 6 Should). Ficou acima da meta inicial de cerca de 60 porque o escopo Must do spec 04 §3 é grande (19 itens e 10 fluxos), e juntar histórias deixaria cartões que não se testam em uma iteração.

| Épico | Must | Should | Total | IDs |
|---|:-:|:-:|:-:|---|
| Conta e acesso | 3 | 0 | 3 | US-01 a US-03 |
| Perfil e verificação | 5 | 2 | 7 | US-04 a US-10 |
| Oferecer carona | 9 | 1 | 10 | US-11 a US-20 |
| Buscar e pedir carona | 6 | 1 | 7 | US-21 a US-27 |
| Dia da carona | 7 | 1 | 8 | US-28 a US-35 |
| Rateio e pagamento | 4 | 0 | 4 | US-36 a US-39 |
| Segurança | 8 | 0 | 8 | US-40 a US-47 |
| Avaliações | 2 | 0 | 2 | US-48 a US-49 |
| Notificações | 3 | 0 | 3 | US-50 a US-52 |
| Trajetos salvos e lista de espera | 7 | 0 | 7 | US-53 a US-59 |
| Administração | 4 | 0 | 4 | US-60 a US-63 |
| Privacidade/LGPD | 3 | 1 | 4 | US-64 a US-67 |
| **Total** | **61** | **6** | **67** | |

| Papel | Histórias |
|---|:-:|
| Passageiro | 30 |
| Motorista | 22 |
| Passageiro ou Motorista | 7 |
| Administrador | 4 |
| Motorista (mulher) | 1 |
| Passageiro (mulher) | 1 |
| Contato de confiança | 1 |
| DISEG - UFRJ | 1 |

## 7. Histórias

### Conta e acesso

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-01 | Passageiro ou Motorista | entrar com meu e-mail @ufrj.br recebendo um código de uso único (OTP) | usar o app sem criar senha e mostrar que sou da comunidade UFRJ | Must |
| US-02 | Passageiro | criar meu perfil com nome, vínculo (Graduação, Pós, Docente ou Técnico), unidade e foto opcional | que os motoristas saibam quem eu sou antes de aceitar meu pedido | Must |
| US-03 | Passageiro ou Motorista | ler e aceitar o código de conduta, os termos de uso e a política de privacidade em português | conhecer as regras de convivência e saber como meus dados são usados antes da primeira carona | Must |

### Perfil e verificação

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-04 | Motorista | cadastrar meu carro com modelo, cor, placa e número de vagas | oferecer caronas com dados que o passageiro confira na hora do embarque | Must |
| US-05 | Motorista | enviar a CNH-e, o CRLV-e e uma selfie e declarar CNH válida, seguro RCF em vigor e carro regular | receber o selo "Motorista verificado" e ganhar a confiança dos passageiros | Must |
| US-06 | Motorista | informar, de forma opcional, minha chave Pix e meu WhatsApp | receber a contribuição e combinar detalhes sem ditar meus dados a cada passageiro | Must |
| US-07 | Passageiro | ver o perfil público de quem vai dirigir: foto, primeiro nome e inicial, vínculo e unidade, selos, desde quando usa o app, caronas concluídas, avaliação como motorista, contadores do semestre e o carro | decidir com confiança se peço vaga | Must |
| US-08 | Passageiro | ver minhas métricas do semestre (avaliação, caronas, faltas e cancelamentos tardios em relação ao limite, ex.: "1 de 3") | saber quanto falta para uma suspensão e cuidar da minha reputação | Must |
| US-09 | Passageiro | convidar colegas com um link de indicação | ganhar um destaque no perfil depois que 3 indicados forem verificados | Should |
| US-10 | Motorista | ver o ranking do semestre de caronas concluídas por unidade (ex.: CT x CCMN) | ver minha unidade aparecer entre as que mais oferecem carona | Should |

### Oferecer carona

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-11 | Motorista | publicar uma carona avulsa informando sentido (Ida pra UFRJ ou Volta da UFRJ), ponto do campus, endereço ou bairro do outro lado, dia, horário com tolerância e vagas | encontrar passageiros que fazem o meu trajeto | Must |
| US-12 | Motorista | publicar uma carona recorrente nos dias da semana que eu escolher, até uma data final | não ter que publicar a mesma carona todo dia | Must |
| US-13 | Motorista | encerrar uma carona recorrente | parar de oferecer quando minha rotina muda, sem deixar na mão quem já tem vaga | Must |
| US-14 | Motorista | que minha carona recorrente siga o calendário acadêmico e pule feriados e recessos | não oferecer carona em dia sem aula | Should |
| US-15 | Motorista | ver a contribuição sugerida por pessoa, calculada pelo custo estimado da viagem, e ajustá-la até o teto ou deixar "Grátis" | dividir só o custo, sem precisar negociar e sem ter lucro | Must |
| US-16 | Motorista (mulher) | restringir minha carona a passageiras mulheres | oferecer carona com mais tranquilidade, principalmente à noite | Must |
| US-17 | Motorista | repetir a última carona ou uma carona antiga ("Publicar de novo") com a página já preenchida | publicar em segundos o trajeto que faço sempre | Must |
| US-18 | Motorista | aceitar ou recusar cada pedido vendo o perfil, a avaliação como passageiro e os contadores do semestre de quem pede | decidir quem entra no meu carro | Must |
| US-19 | Motorista | ver quantas pessoas salvaram trajetos em cada corredor e horário | escolher o horário e o trajeto em que minha carona tem mais chance de lotar | Must |
| US-20 | Motorista | cancelar uma carona publicada | avisar os passageiros a tempo quando eu não puder ir | Must |

### Buscar e pedir carona

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-21 | Passageiro | buscar caronas por sentido (Ida/Volta), ponto do campus, endereço ou bairro e dia | achar quem faz o meu trajeto sem rolar mensagens de grupo | Must |
| US-22 | Passageiro (mulher) | filtrar só caronas oferecidas por motoristas mulheres | voltar para casa à noite com mais tranquilidade | Must |
| US-23 | Passageiro | ver como a contribuição foi calculada ("Ver a conta") antes de pedir vaga | ter certeza de que estou pagando só a minha parte do custo | Must |
| US-24 | Passageiro | pedir uma vaga com uma mensagem opcional e acompanhar o status do pedido | saber com antecedência se tenho como chegar | Must |
| US-25 | Passageiro | cancelar meu pedido ou minha vaga | liberar o lugar quando meus planos mudam | Must |
| US-26 | Passageiro | repetir um pedido antigo ("Pedir de novo") | achar de novo, em um toque, a carona que costumo pegar | Must |
| US-27 | Passageiro | ver as próximas saídas de BRT, ônibus e Intercampi a partir do ponto quando não houver carona | ter um plano B para chegar a tempo | Should |

### Dia da carona

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-28 | Passageiro ou Motorista | conversar no chat da carona com o motorista e os passageiros com vaga confirmada | combinar detalhes do encontro sem trocar telefone | Must |
| US-29 | Passageiro | confirmar presença quando o app perguntar, 60 min antes da saída, e avisar "Estou no ponto" | garantir minha vaga e mostrar ao motorista que estou indo | Must |
| US-30 | Motorista | atualizar o andamento da carona com "Saindo", "Cheguei no ponto" e "Concluída" | que os passageiros saibam a hora de ir ao ponto e que a avaliação e o acerto da contribuição sejam liberados no fim | Must |
| US-31 | Motorista | marcar falta de um passageiro que não apareceu | registrar o ocorrido e não ser prejudicado por quem reserva e não vai | Must |
| US-32 | Passageiro | informar que o motorista não apareceu | não ser contado como quem viajou nem pagar por uma carona que não aconteceu | Must |
| US-33 | Motorista | contestar, em até 24 h, uma falta informada contra mim | pedir revisão da equipe quando o registro for injusto | Must |
| US-34 | Passageiro | acompanhar ao vivo a posição do carro no mapa, de 30 min antes da saída até o fim da carona | saber quanto falta para o motorista chegar ao ponto e ao destino | Must |
| US-35 | Passageiro | abrir em um toque uma conversa no WhatsApp com o motorista depois do aceite, quando ele permitir | combinar detalhes pelo aplicativo de mensagens que já uso | Should |

### Rateio e pagamento

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-36 | Passageiro | pagar a contribuição com um Pix copia-e-cola gerado com a chave do motorista e o valor da minha parte, e marcar "Paguei" | acertar o rateio rápido, sem conversa sobre dinheiro | Must |
| US-37 | Motorista | marcar "Recebi" quando a contribuição chegar | controlar quem já acertou comigo, mesmo quando o Pix chega dias depois | Must |
| US-38 | Motorista | obter o comprovante de rateio de cada carona | demonstrar que dividi só os custos da viagem, sem lucro | Must |
| US-39 | Passageiro | apoiar o UFRJway com um Pix voluntário na tela de carona concluída | ajudar a manter o app gratuito e funcionando | Must |

### Segurança

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-40 | Passageiro | compartilhar a viagem com um contato de confiança por um link | que alguém da minha família saiba com quem e para onde estou indo | Must |
| US-41 | Contato de confiança | abrir no navegador, sem login, o link recebido e ver o motorista, o carro, a placa, o ponto e a posição atual do carro | acompanhar a viagem de quem eu cuido até a chegada | Must |
| US-42 | Passageiro | acionar o SOS durante a carona | pedir ajuda rápido numa emergência | Must |
| US-43 | Passageiro | consultar, a um toque, um diretório de telefones de emergência | saber para quem ligar em cada situação | Must |
| US-44 | DISEG - UFRJ | que os telefones da DISEG no Fundão e na Praia Vermelha estejam no diretório de emergência do app | ser acionada direto quando houver ocorrência dentro do campus | Must |
| US-45 | Passageiro | ver no mapa os pontos de encontro do campus, com descrição, foto e indicação de ponto iluminado | escolher um lugar seguro para embarcar, principalmente à noite | Must |
| US-46 | Passageiro ou Motorista | denunciar uma pessoa a partir do perfil, da carona ou de uma mensagem do chat | que a equipe aja contra assédio, direção perigosa ou cobrança acima do combinado | Must |
| US-47 | Passageiro ou Motorista | bloquear uma pessoa | nunca mais cruzar com ela no app | Must |

### Avaliações

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-48 | Passageiro | avaliar o motorista de 1 a 5, com comentário curto opcional, depois da carona | ajudar outros passageiros a escolher com confiança | Must |
| US-49 | Motorista | avaliar cada passageiro de 1 a 5, com comentário curto opcional, depois da carona | que outros motoristas saibam quem é pontual e respeitoso | Must |

### Notificações

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-50 | Motorista | receber notificação quando alguém pedir vaga na minha carona | responder rápido e não perder passageiro | Must |
| US-51 | Passageiro | receber notificação quando meu pedido for aceito ou recusado | me organizar a tempo para ir de carona ou procurar outra opção | Must |
| US-52 | Passageiro | ligar ou desligar as notificações e não receber avisos de trajeto entre 22:00 e 07:00 | não ser incomodado fora de hora | Must |

### Trajetos salvos e lista de espera

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-53 | Passageiro | salvar um trajeto com nome, ícone, Ida/Volta, ponto do campus, outro lado, dias da semana e janela de horário | não precisar refazer a mesma busca toda semana | Must |
| US-54 | Passageiro | ser avisado ("Me avise") quando for publicada uma carona que combina com meu trajeto salvo | pedir a vaga antes de a carona lotar | Must |
| US-55 | Passageiro | deixar o app pedir vaga automaticamente nas caronas que combinam com meu trajeto salvo | garantir a carona da rotina sem ficar olhando o app | Must |
| US-56 | Passageiro | ver na tela inicial a próxima carona de cada trajeto salvo, com um botão "Pedir vaga" | pedir a carona da rotina com um toque | Must |
| US-57 | Passageiro | pausar, retomar e renovar um trajeto salvo | controlar os avisos sem perder um trajeto que ainda uso | Must |
| US-58 | Passageiro | salvar em um toque ("Avise-me") uma busca sem resultado e ver quantas pessoas pediram o mesmo trajeto | ser avisado quando alguém oferecer essa carona | Must |
| US-59 | Passageiro | entrar na lista de espera de uma carona lotada | ficar com a próxima vaga que abrir | Must |

### Administração

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-60 | Administrador | revisar os documentos dos motoristas numa fila e aprovar ou reprovar com motivo | só dar o selo "Motorista verificado" a quem tem CNH e carro regulares | Must |
| US-61 | Administrador | tratar as denúncias numa fila com prazo de 48 h, advertindo, suspendendo, reativando ou banindo contas | resolver conflitos e manter a comunidade segura | Must |
| US-62 | Administrador | cadastrar e editar os pontos de encontro (nome, campus, descrição, coordenadas, indicação de iluminado e foto) | manter os embarques em lugares seguros e bem localizados | Must |
| US-63 | Administrador | ver métricas básicas de uso: cadastros, caronas publicadas, pedidos, aceites, caronas concluídas, avaliações e denúncias | acompanhar o lançamento no campus e decidir ações de divulgação e moderação | Must |

### Privacidade/LGPD

| ID | Papel | Requisito | Motivo | Prioridade |
|---|---|---|---|:-:|
| US-64 | Passageiro ou Motorista | excluir minha conta dentro do app | exercer meu direito de eliminação dos dados sem depender de e-mail | Must |
| US-65 | Motorista | que meu nome completo, placa, WhatsApp e chave Pix só apareçam para passageiros com vaga confirmada | não expor meus dados a quem só está olhando ou pedindo vaga | Must |
| US-66 | Motorista | pausar e retomar o envio da minha posição, que só acontece com o app aberto | controlar quando minha localização é compartilhada | Must |
| US-67 | Passageiro ou Motorista | pedir uma cópia dos meus dados em formato JSON | conferir o que o UFRJway guarda sobre mim e levar meus dados se quiser | Should |

Conversação, Confirmação, Quando, Onde e a parte interessada de cada história estão na planilha e no CSV.

## 8. Fora desta versão (Won't)

Itens *Later* e *Out of scope* do spec 04 §3, sem histórias nesta entrega: verificação de vínculo por CAS/SIGA; corredores intercampi como recurso próprio; taxa fixa da plataforma por vaga e passe semestral; pontos da Praia Vermelha, Caxias e Macaé; benefício de estacionamento com a Prefeitura Universitária; carona sob demanda e mapa de motoristas próximos; localização em segundo plano; comissão percentual, carteira e repasse; menores de 18 anos; usuários de fora da UFRJ.

## 9. Pendências

- Os números da DISEG no diretório (US-44) e os pontos de encontro (US-45, US-62) vêm do spec 05 §5 e do spec 09. São hipóteses de elicitação até a DISEG e a Prefeitura Universitária confirmarem.
- Os critérios de aceitação das histórias Should são proposta do grupo: o spec descreve essas funções só em uma linha.
- Coluna **Por Quanto** em branco, à espera da estimativa em pontos de história.

---
Grupo P · EEL873 · 2026/2
