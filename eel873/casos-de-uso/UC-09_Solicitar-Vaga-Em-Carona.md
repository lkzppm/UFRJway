# UC-09 Solicitar vaga em carona

**Responsável:** Julio Cesar Menescal

EEL873 — Engenharia de Software · 2026/2 · Prof. Geraldo Xexéo · Grupo P · Projeto UFRJway

---

| Campo | Valor |
|---|---|
| **Caso de uso** | UC-09 Solicitar vaga em carona (sem sufixo: nível de objetivo do usuário, deck 33, slide 48) |
| **Ator primário** | Passageiro |
| **Atores secundários** | Serviço de mapas (endereço e mapa), Serviço de notificações (avisos ao Motorista e ao Passageiro) |
| **Participação do Motorista** | Decide o pedido pelo seu próprio caso de uso, UC-08 Responder pedido de vaga. Aqui o Sistema é intermediário entre os dois, como o ATM que consulta o sistema bancário (deck 32, slide 23). |
| **Escopo** | Sistema UFRJway, caixa-preta (deck 33, slides 36 e 38) |
| **Nível** | Objetivo do usuário (deck 33, slide 47) |
| **Forma da narrativa** | Descrição numerada, detalhamento expandido (deck 34, slides 7 e 13) |
| **Fonte no produto** | spec 04 §3 (Must: "Find ride", "Request seat → driver accepts/declines", "waiting list"), §4.4, §4.6, §4.8, §4.9; spec 05 §3.0, §6.5; spec 13 §6 (`search_rides`, `request_seat`, `decide_request`), §6.3, §6.6, §6.7 |

## 1. Atores

- **Passageiro**: membro da comunidade UFRJ que precisa ir para a UFRJ ou voltar dela e procura uma carona de alguém que já faz o trajeto. É o "Passageiro Estudante" e parte dos "Servidores/Docentes" da planilha T1.
- **Serviço de mapas**: sistema externo que devolve sugestões de endereço, o endereço de um ponto do mapa e os mapas dos seletores.
- **Serviço de notificações**: sistema externo de push que leva o pedido ao Motorista e a resposta ao Passageiro.

## 2. Gatilho

- **Externo** (deck 34, slide 22): o Passageiro precisa de uma carona para um horário e abre a aba "Buscar".
- Outros gatilhos, tratados como alternativas: o push "Carona nova" de um trajeto salvo (1a) e o botão "Pedir de novo" de um pedido passado (1b).

## 3. Interessados

| Interessado (planilha T1) | Interesse neste caso de uso |
|---|---|
| Passageiro Estudante, Servidores/Docentes | Achar uma carona confiável para o seu trajeto e horário, saber quanto vai contribuir e quem é o motorista antes de pedir. |
| Motorista Estudante | Receber só pedidos que ele pode aceitar ou recusar; nenhum passageiro entra sem o seu aceite. |
| Encarregado de LGPD | Contatos (nome completo, placa, WhatsApp, chave Pix) só depois da vaga confirmada; endereço digitado não fica guardado. |
| DCE/CAs | Segurança dos estudantes: perfil público, selos e regras claras antes do pedido. |
| SMTR e DETRO-RJ | O valor mostrado é contribuição limitada ao custo, não tarifa. |
| Grupos de WhatsApp | Concorrência: o pedido precisa ser mais rápido do que perguntar no grupo. |

## 4. Pré-condições

Garantidas pelo resto do sistema e não testadas aqui (deck 34, slide 24):

1. O Passageiro está autenticado com e-mail da UFRJ, tem 18 anos ou mais e concluiu o perfil (UC-01).
2. Os pontos de encontro do campus e a lista de zonas e bairros estão carregados (UC-23).

## 5. Pós-condições de sucesso

1. O pedido do Passageiro está **aceito** e a vaga está confirmada; a carona tem uma vaga livre a menos e, se chegou a zero, passou a **cheia**, e os outros pedidos pendentes dela foram para a lista de espera, mantendo a ordem.
2. O chat da carona está aberto para o Passageiro, com a mensagem "{nome} entrou na carona.".
3. Passageiro e Motorista veem o nome completo um do outro; o Passageiro vê a placa, a chave Pix do Motorista e, se ele optou, o WhatsApp (RN-07).
4. O valor que cada passageiro deve foi recalculado com o novo número de pessoas no carro e nunca subiu (RN-08).

**Sucesso parcial** (deck 32, slide 16): o Passageiro consultou as caronas, ou entrou na lista de espera, ou salvou o trajeto com "Avise-me", sem chegar a uma vaga aceita.

## 6. Cenário principal de sucesso (fluxo principal)

1. Passageiro abre "Buscar" e escolhe a aba **Ida** ou **Volta**.
2. Passageiro escolhe a ponta da UFRJ (um campus ou um ponto de encontro dele).
3. Passageiro digita o endereço da outra ponta.
4. Sistema consulta o Serviço de mapas e exibe as sugestões de endereço.
5. Passageiro escolhe uma sugestão e confirma o pino no mapa.
6. Passageiro escolhe o dia (Hoje, Amanhã ou "Outro dia").
7. Sistema lista as caronas que combinam, ordenadas por afinidade com o trajeto e por horário, cada uma com foto e primeiro nome do motorista, unidade, ponto de encontro, horário, vagas livres, contribuição com o link "Ver a conta", selos e avaliação como motorista (RN-01 a RN-03).
8. Passageiro escolhe uma carona.
9. Sistema exibe o detalhe da carona, o perfil público do motorista e, logo acima de "Pedir vaga", as regras de cancelamento e falta (RN-09).
10. Passageiro toca "Pedir vaga" e escreve uma mensagem opcional ao Motorista.
11. Sistema valida o pedido (RN-04 a RN-06) e o registra como **Aguardando**.
12. Sistema avisa o Motorista pelo Serviço de notificações e mostra ao Passageiro o status "Aguardando", com "Salvar este trajeto".
13. Motorista aceita o pedido (em UC-08 Responder pedido de vaga).
14. Sistema confirma a vaga, avisa o Passageiro pelo Serviço de notificações ("Pedido aceito"), abre o chat da carona e revela os contatos aos dois lados.

Entre os passos 12 e 13 o Passageiro não precisa ficar no aplicativo: a resposta chega por push, e tocar nele abre a carona.

## 7. Extensões (fluxos alternativos)

Cada extensão tem identificação (passo + letra), condição, ações corretivas e finalização (deck 34, slides 29–30), separadas pelos três tipos do deck 34, slide 28.

### 7.1 Alternativas comuns

**1a. Passageiro chega por um trajeto salvo** (push "Carona nova" ou o cartão da próxima carona do trajeto na tela inicial)
- 1a.1. Passageiro toca o push ou o botão "Pedir vaga" do cartão.
- 1a.2. Sistema abre a carona correspondente.
- 1a.3. Avança ao passo 9.

**1b. Passageiro toca "Pedir de novo" num pedido passado**
- 1b.1. Sistema faz a busca com o mesmo sentido, campus e bairro, no próximo dia com o mesmo dia da semana e janela de ±45 minutos (mostrada como um filtro removível).
- 1b.2. Avança ao passo 7.

**3a. Passageiro prefere a lista de bairros ou a localização atual**
- 3a.1. Passageiro escolhe "usar minha localização" (o Sistema pede a permissão de uso com o app aberto) ou escolhe zona e bairro na lista.
- 3a.2. Sistema obtém o endereço do ponto pelo Serviço de mapas, quando for localização.
- 3a.3. Avança ao passo 6.

**5a. O pino não está no lugar certo**
- 5a.1. Passageiro arrasta o mapa até o ponto desejado.
- 5a.2. Sistema consulta o Serviço de mapas para o novo endereço e atualiza o pino.
- 5a.3. Retorna ao passo 5.

**6a. Passageiro quer outro dia**
- 6a.1. Passageiro toca "Outro dia".
- 6a.2. Sistema abre o calendário, até 60 dias à frente (nenhuma carona é publicada além disso).
- 6a.3. Passageiro toca o dia e o caso de uso retorna ao passo 7.

**6b. Passageiro usa os filtros**
- 6b.1. Passageiro liga "Só mulheres" (motoristas mulheres) e/ou "Só motorista verificado".
- 6b.2. Retorna ao passo 7 com a lista filtrada.

**7a. Nenhuma carona encontrada**
- 7a.1. Sistema informa que não há caronas e, quando a contagem atinge o piso configurado, mostra "N pessoas pediram este trajeto neste horário" (só números, nunca quem).
- 7a.2. Sistema oferece "Avise-me".
- 7a.3. Passageiro toca "Avise-me".
- 7a.4. Sistema salva o trajeto em um toque, com aviso ligado e pedido automático desligado (dias Seg–Sex, ou só aquele dia num fim de semana; a janela de horário da busca ou o dia inteiro) e mostra "Desfazer".
- 7a.5. O caso de uso termina com sucesso parcial. (Se o Passageiro preferir mudar os filtros, retorna ao passo 2.)

**7b. A lista tem mais de 20 caronas**
- 7b.1. Ao chegar ao fim da lista, o Sistema carrega a próxima página de 20.
- 7b.2. Retorna ao passo 8.

**7c. Passageiro só queria consultar**
- 7c.1. Passageiro sai da busca sem escolher carona.
- 7c.2. O caso de uso termina com sucesso parcial; o Sistema guarda as escolhas da busca no aparelho.

**9a. Passageiro quer entender o valor** ("Ver a conta")
- 9a.1. Passageiro toca "Ver a conta".
- 9a.2. Sistema mostra a conta: distância, preço e consumo do combustível, pedágios, pessoas dividindo e teto.
- 9a.3. Retorna ao passo 9.

**9b. Passageiro quer ver o perfil do motorista**
- 9b.1. Passageiro toca a foto do motorista.
- 9b.2. Sistema exibe o perfil público: foto, primeiro nome e inicial, vínculo e unidade, selos, desde quando usa o UFRJway, caronas concluídas, avaliações por papel (a partir de 3), contadores de confiabilidade do semestre e modelo e cor do carro.
- 9b.3. Retorna ao passo 9.

**9c. A carona está lotada** (aparece no fim da lista, marcada "Lotada")
- 9c.1. Sistema oferece "Entrar na lista de espera" e "Avise-me".
- 9c.2. Passageiro toca "Entrar na lista de espera" e escreve uma mensagem opcional.
- 9c.3. Sistema valida o pedido (RN-04 a RN-06 e os limites da lista, RN-10), o registra **na lista de espera** e mostra a posição ("Você é o 2º da lista"). O Motorista não é avisado nesse momento.
- 9c.4. Quando uma vaga é liberada, o Sistema envia o primeiro pedido da lista ao Motorista e avisa o Passageiro ("Abriu uma vaga!").
- 9c.5. Retorna ao passo 13.
- (Se o Passageiro preferir "Avise-me", o Sistema abre o formulário de trajeto salvo preenchido a partir da carona, UC-11, e este caso de uso termina com sucesso parcial.)

**12a. Passageiro quer pedir sempre este trajeto**
- 12a.1. Passageiro toca "Salvar este trajeto".
- 12a.2. Sistema abre o formulário de trajeto salvo preenchido a partir da busca (UC-11).
- 12a.3. Retorna ao passo 13.

**13a. Motorista recusa o pedido**
- 13a.1. Sistema marca o pedido como recusado e avisa o Passageiro ("Pedido não aceito").
- 13a.2. Passageiro volta à lista (retorna ao passo 7) ou o caso de uso termina sem vaga.

**13b. A carona enche antes de o Motorista decidir**
- 13b.1. Sistema passa o pedido para a lista de espera, mantendo a ordem de chegada, e avisa o Passageiro ("A carona lotou", com a posição).
- 13b.2. Segue como em 9c.4.

**13c. Passageiro desiste antes do aceite**
- 13c.1. Passageiro cancela o pedido (UC-10 Cancelar pedido de vaga). Cancelar um pedido ainda não aceito, ou sair da lista de espera, nunca conta contra ele.
- 13c.2. O caso de uso termina sem vaga.

**13d. O Motorista sai para a carona ("Saindo") ou a conclui sem decidir**
- 13d.1. Sistema recusa automaticamente os pedidos pendentes e os da lista de espera e avisa cada passageiro ("Pedido não aceito").
- 13d.2. O caso de uso termina sem vaga.

**13e. O Motorista cancela a carona** (UC-07)
- 13e.1. Sistema cancela o pedido e avisa o Passageiro.
- 13e.2. O caso de uso termina sem vaga.

### 7.2 Alternativas causadas por erro nos dados

**11a. A mensagem tem dado de contato** (telefone, e-mail, @, link ou chave Pix)
- 11a.1. O aplicativo bloqueia o envio antes de mandar, e o Sistema recusa se chegar (`contact_in_text`), explicando que contatos só aparecem depois da vaga confirmada.
- 11a.2. Passageiro corrige a mensagem.
- 11a.3. Retorna ao passo 10.

**11b. A carona lotou entre a consulta e o pedido** (`ride_full`)
- 11b.1. Sistema informa que a carona lotou e oferece a lista de espera.
- 11b.2. Segue como em 9c.2.

**11c. Pedido repetido** (já existe pedido aguardando, aceito ou na lista nesta carona, `duplicate_request`)
- 11c.1. Sistema não cria outro e mostra o status do pedido existente.
- 11c.2. O caso de uso continua do passo correspondente a esse status (12, 13 ou 9c.3).

**11d. A carona não está mais aberta** (partiu, foi cancelada, ou a conta do motorista foi suspensa ou excluída; `ride_not_open`, sem dizer o motivo)
- 11d.1. Sistema informa que não é mais possível pedir vaga nesta carona.
- 11d.2. Retorna ao passo 7.

**11e. Passageiro suspenso** (por exemplo, 3 faltas no semestre, `suspended`)
- 11e.1. Sistema recusa e informa a suspensão e o canal de recurso (denúncia, UC-20).
- 11e.2. O caso de uso termina com falha.

**11f. Pedido barrado por regra de segurança** (bloqueio entre os dois, `blocked`; carona só para mulheres e a passageira não declarou gênero Mulher, `women_only`)
- 11f.1. Sistema recusa o pedido. Na prática a busca já esconde essas caronas (RN-02); o caso só ocorre se o bloqueio ou o gênero mudarem durante a consulta.
- 11f.2. O caso de uso termina com falha.

**9d. Lista de espera cheia ou limite pessoal atingido** (4 pedidos na lista da carona, `waitlist_full`; 3 listas de espera ativas do Passageiro, `waitlist_limit`)
- 9d.1. Sistema informa o limite e oferece "Avise-me".
- 9d.2. O caso de uso termina com sucesso parcial (trajeto salvo) ou sem vaga.

### 7.3 Alternativas causadas por erro de processamento ou do sistema

**4a. Serviço de mapas indisponível ou sem resultado**
- 4a.1. Sistema informa que não encontrou o endereço.
- 4a.2. Segue como em 3a, pela lista de bairros. *(Inferido: a lista de bairros é o caminho de reserva previsto no spec 04 §4.4; o spec não descreve a falha do provedor.)*

**9e. O detalhe da carona não carrega**
- 9e.1. Em erro de rede, o Sistema diz que houve erro de rede e mostra "Tentar de novo"; "Carona não encontrada" só aparece quando a carona não existe ou não está visível.
- 9e.2. O botão "Pedir vaga" só aparece depois que o Sistema souber se o Passageiro já tem pedido nesta carona.
- 9e.3. Passageiro toca "Tentar de novo" e o caso de uso retorna ao passo 9 (ou ao passo 7, se a carona não existir).

**12b. Falha na entrega do push**
- 12b.1. Sistema tenta de novo três vezes, com intervalo crescente, e depois por uma rotina a cada 10 minutos.
- 12b.2. O pedido continua válido e visível ao Motorista na tela da carona; o caso de uso segue no passo 13.

**\*a. Falha de rede em qualquer passo** (o `*` marca "qualquer passo", convenção de Cockburn, 2001, citado no deck 34, slide 35; não aparece no texto dos slides)
- \*a.1. Sistema informa o erro; a lista de caronas já carregada continua visível.
- \*a.2. Passageiro toca "Tentar de novo" e o caso de uso volta ao passo em que estava.

## 8. Regras de negócio

Registradas à parte da narrativa, como pede o deck 35, slide 23.

| ID | Regra | Fonte |
|---|---|---|
| RN-01 | **Ordem da lista:** caronas abertas primeiro e lotadas por último; depois por afinidade com o trajeto (mesmo bairro pesa mais que bairro vizinho, que pesa mais que mesma zona; ponto de encontro a até 4 km do pino também entra) e por horário. 20 por página. | spec 13 `search_rides`; spec 08 §3 |
| RN-02 | **O que nunca aparece:** as caronas do próprio Passageiro, as de pessoas bloqueadas (nos dois sentidos), as de motoristas com conta suspensa, banida ou excluída, as que já partiram e, para quem não declarou gênero Mulher, as caronas "só mulheres". | spec 04 §4.4; spec 13 `search_rides` |
| RN-03 | **Valor mostrado é o que se deve agora:** `min(valor escolhido pelo motorista, custo ÷ (1 + passageiros aceitos))`; mais um passageiro aceito nunca aumenta o valor. | spec 05 §3.0 |
| RN-04 | **Consentimento dos dois lados:** todo pedido, manual, automático ou vindo da lista de espera, só vira vaga com o aceite do Motorista. | spec 04 §3; spec 13 §6.5 |
| RN-05 | **Um pedido por carona:** não se pede de novo numa carona em que já há pedido aguardando, aceito ou na lista. Ninguém pede vaga na própria carona. | spec 13 `request_seat` |
| RN-06 | **Mensagem sem contato:** a mensagem do pedido não pode ter telefone (8 ou mais dígitos), e-mail, @, link ou chave Pix. | spec 05 §6.5; spec 13 §6.3 |
| RN-07 | **Portão de contato:** nome completo, placa, WhatsApp (com opção do dono), chave Pix e chat só depois da vaga confirmada. No MVP, vaga confirmada = pedido aceito (a taxa por vaga está desligada). | spec 05 §6.5; spec 13 §6.3 |
| RN-08 | **Máximo de 4 passageiros por carona**; quando as vagas chegam a zero a carona fica cheia e sai da lista de abertas. | spec 04 §4.3; spec 13 `publish_ride`, `decide_request` |
| RN-09 | **Regras mostradas antes de pedir:** cancelar até 2 h antes da partida é livre; depois conta como "cancelamento tardio"; não aparecer conta como "falta"; 3 faltas suspendem a conta; não existe multa. | spec 04 §4.4, §4.6 |
| RN-10 | **Lista de espera:** ordem de chegada; no máximo 4 pedidos na lista de uma carona e 3 listas ativas por pessoa; sair da lista nunca conta; liberada uma vaga, o primeiro da lista vai para o Motorista, que ainda decide. | spec 04 §4.4; spec 13 §6.6, §7 |
| RN-11 | **Demanda só em números:** "N pessoas pediram este trajeto" conta pessoas com trajeto salvo ativo, exceto quem pergunta, e só aparece a partir do piso configurado (1 no beta). | spec 13 §6.7 |
| RN-12 | **Datas:** busca até 60 dias à frente; "Hoje" e "Amanhã" viram à meia-noite e quando o app volta ao primeiro plano. | spec 04 §4.4 |

## 9. Requisitos especiais (não funcionais)

(deck 34, slide 31)

- **RNF-01 Desempenho da busca:** p95 abaixo de 500 ms com 5 mil caronas abertas. *O spec registra que a meta ainda não é cumprida* (medição local de 19/11/2026, com picos de 644–895 ms) (spec 06 §7).
- **RNF-02 Push rápido:** entrega em menos de 10 s para pedido e aceite (spec 06 §7).
- **RNF-03 Atualização da carona:** a tela da carona atualiza puxando para baixo, sozinha a cada 20 s enquanto aberta e ao voltar ao primeiro plano (spec 04 §4.4).
- **RNF-04 Privacidade:** o texto digitado no endereço vai só ao provedor de mapas e não é guardado pelo UFRJway; só o lugar escolhido fica no aparelho (spec 07 §5).
- **RNF-05 Segurança:** o pedido é gravado só por função do servidor que confere suspensão, bloqueio, gênero, duplicidade e vagas sob trava; o aplicativo não escreve direto na tabela (spec 13, introdução e `request_seat`).
- **RNF-06 Acessibilidade e idioma:** escala de fonte, contraste, rótulos para leitor de tela nos botões só com ícone ("Salvar este trajeto", "Trajetos salvos"); textos em pt-BR (spec 04 §4.4, §5).
- **RNF-07 Sem conexão:** lista de caronas em cache para leitura (desejável, spec 04 §5).

## 10. Variações tecnológicas e de dados

(deck 34, slide 32)

- **Outra ponta:** endereço com autocompletar, localização atual, ou bairro na lista; o pino é confirmado num mapa (MapLibre com OpenFreeMap).
- **Origem do pedido:** busca manual, push "Carona nova", cartão do trajeto salvo na tela inicial, "Pedir de novo", ou pedido automático feito pelo Sistema para um trajeto com "Pedir vaga automaticamente" (nesse caso o Motorista vê "pedido automático"; spec 04 §4.8).
- **Tipo de pedido:** pedido comum (carona aberta) ou entrada na lista de espera (carona lotada).
- **Com taxa por vaga (versão futura, fora do MVP):** a vaga só ficaria confirmada depois do pagamento da taxa, e os contatos só abririam então (spec 05 §6.2, §6.5).

## 11. Frequência

*Hipótese de elicitação, não medida:* o caso de uso mais frequente do sistema, até duas vezes por dia letivo por passageiro (ida e volta) quando não há trajeto salvo com pedido automático. A métrica `request_sent` (spec 04 §5, Analytics) vai medir o número real no piloto.

## 12. Questões em aberto

(deck 34, slide 33)

1. **Desempenho da busca** abaixo da meta (RNF-01): o spec atribui à política de acesso por linha avaliada antes dos filtros; a correção está pendente (spec 06 §7).
2. **Filtro de contato** pode bloquear texto legítimo na mensagem; revisar com os eventos `contact_text_rejected` (spec 11 Q22).
3. **Piso da demanda** começa em 1 no beta; subir para 3 é decisão pendente, porque com uma ou duas pessoas um bairro e um horário podem apontar alguém (spec 11 Q23).
4. **Este caso de uso está no limite do nível de objetivo do usuário:** entre o pedido (passo 12) e o aceite (passo 13) pode passar tempo e o Passageiro pode sair do aplicativo, o que o deck 35, slide 5 desaconselha ("uma pessoa, uma sessão"). O grupo manteve o aceite dentro do caso porque o objetivo do Passageiro é a vaga, não o pedido, e o Sistema só intermedeia a decisão do Motorista (deck 32, slide 23). A alternativa seria terminar o caso no passo 12, com sucesso = "pedido registrado".
