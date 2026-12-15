# UC-13 Realizar carona

**Responsável:** Eduardo Martins

EEL873 — Engenharia de Software · 2026/2 · Prof. Geraldo Xexéo · Grupo P · Projeto UFRJway

---

| Campo | Valor |
|---|---|
| **Caso de uso** | UC-13 Realizar carona (sem sufixo: nível de objetivo do usuário, deck 33, slide 48) |
| **Ator primário** | Motorista (conduz a carona e muda o seu estado: saindo, no ponto, concluída) |
| **Outro ator primário participante** | Passageiro com vaga aceita (confirma presença, avisa que está no ponto, informa falta do motorista) |
| **Ator secundário** | Serviço de notificações (lembretes e avisos do dia da carona) |
| **Escopo** | Sistema UFRJway, caixa-preta (deck 33, slides 36 e 38) |
| **Nível** | Objetivo do usuário: um episódio, a carona do começo ao fim (deck 33, slide 47; ver Questão em aberto 4) |
| **Forma da narrativa** | Descrição numerada, detalhamento expandido (deck 34, slides 7 e 13) |
| **Pontos de extensão** (deck 33, slide 25) | **acompanhamento** (passos 2 a 11) ← «extend» UC-14 Acompanhar carona ao vivo; **compartilhamento** (passos 2 a 11) ← «extend» UC-15 Compartilhar viagem; **emergência** (passos 2 a 11) ← «extend» UC-16 Acionar SOS |
| **Fonte no produto** | spec 04 §3 (Must: "Ride-day flow", "Acompanhar ao vivo", Safety), §4.5, §4.6; spec 05 §5; spec 13 §6 (`ride_day_presence`, `confirm_presence`, `start_ride`, `complete_ride`, `mark_no_show`, `report_driver_no_show`), §6.8 |

## 1. Atores

- **Motorista**: quem oferece a carona; no dia, avisa que saiu, que chegou ao ponto de encontro e que a carona terminou.
- **Passageiro**: quem tem vaga aceita nesta carona; confirma que vai, avisa que está no ponto e pode informar que o motorista não apareceu.
- **Serviço de notificações**: sistema externo de push que leva os lembretes e avisos do dia a cada participante.

## 2. Gatilho

**Temporal, relativo** (deck 34, slide 22): 60 minutos antes do horário de partida de uma carona aberta ou cheia com pelo menos um passageiro aceito. A rotina que dispara o lembrete roda a cada 5 minutos.

## 3. Interessados

| Interessado (planilha T1) | Interesse neste caso de uso |
|---|---|
| Passageiro Estudante, Servidores/Docentes | Saber que o motorista vem e quando; não perder a vaga sem aviso; viajar com segurança. |
| Motorista Estudante | Saber quem vem de fato; não esperar quem não aparece; vagas de quem desistiu voltarem para a lista de espera. |
| DISEG - UFRJ | Embarque em pontos de encontro conhecidos e iluminados; botão de SOS e diretório com os telefones da segurança do campus. |
| DCE/CAs | Segurança dos estudantes, principalmente nas caronas da noite. |
| Encarregado de LGPD | Posição só em primeiro plano, só o último ponto, apagado no fim da carona. |
| Lojas de App (Apple/Google) | Sem localização em segundo plano; SOS apresentado como atalho, não como serviço de emergência. |
| SMTR e DETRO-RJ | Nada de corrida sob demanda: só a carona combinada, entre membros, com rateio. |

## 4. Pré-condições

Garantidas pelo resto do sistema e não testadas aqui (deck 34, slide 24):

1. Existe uma carona publicada (UC-06), aberta ou cheia, com pelo menos um pedido aceito (UC-09 e UC-08).
2. Motorista e Passageiros estão autenticados e têm o aplicativo com notificações cadastradas.

## 5. Pós-condições de sucesso

1. A carona está **concluída**, com a data de conclusão; os pedidos que ficaram pendentes ou na lista de espera foram recusados e seus autores avisados.
2. A carona conta em "caronas concluídas" do Motorista e de cada Passageiro que viajou (não conta para quem faltou nem para quem informou falta do motorista).
3. A última posição compartilhada do Motorista foi apagada; o link de compartilhamento expira 6 h depois do fim da carona.
4. O chat continua acessível e fica só de leitura 24 h depois da carona.
5. Cada participante tem disponíveis a contribuição com "Pagar via Pix" (UC-17) e a avaliação dos outros (UC-19).

## 6. Cenário principal de sucesso (fluxo principal)

1. Sistema, 60 minutos antes da partida, avisa pelo Serviço de notificações cada Passageiro com vaga aceita ("Confirma que você vai?") e o Motorista ("Sua carona sai em breve").
2. Passageiro confirma a presença.
3. Sistema registra a confirmação do Passageiro.
4. Motorista toca "Saindo" quando sai para o ponto de encontro.
5. Sistema informa ao Motorista quantos pedidos ainda pendentes serão recusados e pede confirmação.
6. Motorista confirma a saída.
7. Sistema marca a carona como **em andamento**, recusa os pedidos pendentes e os da lista de espera (cada autor recebe "Pedido não aceito") e avisa os Passageiros que o Motorista saiu.
8. Passageiro informa "Estou no ponto".
9. Motorista informa "Cheguei no ponto".
10. Sistema avisa os Passageiros pelo Serviço de notificações que o Motorista chegou ao ponto de encontro.
11. Motorista toca "Concluída" ao chegar ao destino.
12. Sistema marca a carona como **concluída** e atualiza os contadores de caronas concluídas.
13. Sistema mostra a cada participante a tela de carona concluída, com a contribuição e "Pagar via Pix" (UC-17), o convite para avaliar os outros participantes (UC-19) e o "Apoie o UFRJway" (UC-18).

## 7. Pontos de extensão

Comportamento opcional ou excepcional que fica em casos de uso separados e é inserido aqui quando a condição ocorre (deck 33, slides 25 e 29). O caso base não muda; ele só oferece o ponto.

| Ponto | Onde | Condição de extensão | Caso de uso que estende |
|---|---|---|---|
| acompanhamento | passos 2 a 11 | A partir de 30 min antes da partida, o Motorista ou um Passageiro com vaga aceita abre "Acompanhar ao vivo" | UC-14 Acompanhar carona ao vivo |
| compartilhamento | passos 2 a 11 | Um participante toca "Compartilhar viagem", ou a carona começa entre 20:00 e 05:59 com o compartilhamento automático ligado | UC-15 Compartilhar viagem |
| emergência | passos 2 a 11 | Um participante toca SOS (o botão fica sempre visível durante a carona) | UC-16 Acionar SOS |

## 8. Extensões (fluxos alternativos)

Cada extensão tem identificação (passo + letra), condição, ações corretivas e finalização (deck 34, slides 29–30), separadas pelos três tipos do deck 34, slide 28.

### 8.1 Alternativas comuns

**2a. Passageiro não confirma a presença até 15 minutos antes da partida**
- 2a.1. Sistema libera a vaga do Passageiro (só se ele tiver sido avisado pelo menos 30 minutos antes da partida).
- 2a.2. Sistema devolve a vaga à carona (de cheia volta a aberta), envia o primeiro da lista de espera ao Motorista e escreve no chat "{nome} saiu da carona.".
- 2a.3. Sistema avisa o Passageiro e o Motorista ("Vaga liberada") e aplica o contador (RN-03).
- 2a.4. Para esse Passageiro o caso de uso termina com falha; para os demais, retorna ao passo 4.

**2b. Passageiro desiste da carona**
- 2b.1. Passageiro cancela a vaga (UC-10 Cancelar pedido de vaga).
- 2b.2. Sistema devolve a vaga, avança a lista de espera e, se faltarem menos de 2 h para a partida, soma um "cancelamento tardio" (RN-04).
- 2b.3. Para esse Passageiro o caso de uso termina; para os demais, retorna ao passo 4.

**2c. Motorista desiste da carona**
- 2c.1. Motorista cancela a carona (UC-07 Cancelar carona oferecida).
- 2c.2. Sistema cancela a carona e todos os pedidos e avisa os Passageiros; como havia passageiro aceito, soma um cancelamento do motorista (RN-06).
- 2c.3. O caso de uso termina com falha.

**7a. Carona noturna com compartilhamento automático** (partida entre 20:00 e 05:59, horário do Rio)
- 7a.1. Quando o aparelho de um participante com a opção ligada vê a carona em andamento, o aplicativo abre o WhatsApp (ou SMS) dirigido ao contato de confiança, com o texto e um link novo, uma vez por carona (ponto de extensão "compartilhamento", UC-15).
- 7a.2. O participante toca enviar; o caso de uso retorna ao passo 8.

**8a. Passageiro não aparece no ponto**
- 8a.1. Passada a tolerância de horário da carona, o Motorista toca "Marcar falta" no Passageiro.
- 8a.2. Sistema registra a falta, soma 1 às faltas do Passageiro e, na terceira do semestre, suspende a conta dele automaticamente (RN-05).
- 8a.3. Esse Passageiro não conta como "viajou", não avalia nem é avaliado nesta carona.
- 8a.4. Retorna ao passo 9 com os demais Passageiros (ou ao passo 11, se não houver mais nenhum).

**9a. O Motorista não aparece**
- 9a.1. Passada a tolerância de horário (ou depois de o Motorista sair ou concluir), o Passageiro com vaga aceita toca "O motorista não apareceu".
- 9a.2. Sistema registra a falta do motorista, avisa o Motorista pelo Serviço de notificações ("Falta informada", com prazo de 24 h para contestar) e conta a carona uma única vez nas faltas do motorista, mesmo que vários passageiros informem (RN-06).
- 9a.3. Entre os dois deixam de existir "Marcar falta", avaliação e pagamento; o Passageiro não conta como "viajou".
- 9a.4. Para esse Passageiro o caso de uso termina com falha. Se o Motorista contestar, o Sistema abre uma denúncia para a moderação (UC-22, prazo de 48 h); a contestação sozinha não muda nada.

**11a. Motorista não toca "Saindo"** (esqueceu)
- 11a.1. Motorista toca "Concluída" diretamente, a partir do horário de partida.
- 11a.2. Sistema recusa os pedidos pendentes e os da lista de espera, como no passo 7.
- 11a.3. Avança ao passo 12.

**11b. Motorista não toca "Concluída"**
- 11b.1. Sistema conclui a carona automaticamente 3 h depois do horário de partida.
- 11b.2. Avança ao passo 12.

**12a. Ninguém viajou** (todos os Passageiros faltaram ou informaram a falta do motorista)
- 12a.1. Sistema fecha a carona sem contar "carona concluída" para ninguém.
- 12a.2. O caso de uso termina; o passo 13 não é oferecido.

### 8.2 Alternativas causadas por erro nos dados

**4a. "Saindo" cedo demais** (mais de 1 h antes da partida, `ride_too_early`)
- 4a.1. Sistema recusa e informa a partir de quando o botão vale.
- 4a.2. Retorna ao passo 4.

**8b. "Marcar falta" antes da hora** (a tolerância de horário ainda não passou, `no_show_too_early`)
- 8b.1. Sistema recusa, porque o Passageiro ainda tem até o fim da tolerância para chegar ao ponto.
- 8b.2. Retorna ao passo 8.

**8c. Falta marcada fora do prazo** (mais de 24 h depois da conclusão, `no_show_window_closed`)
- 8c.1. Sistema recusa; o aplicativo esconde o botão fora do prazo e depois que o Motorista marcou "Recebi" a contribuição.
- 8c.2. O caso de uso segue sem a falta.

**9b. Falta do motorista informada cedo demais** (`driver_no_show_too_early`) **ou já informada pelo outro lado** (`no_show_already_reported`)
- 9b.1. Sistema recusa: antes da tolerância o Motorista ainda pode chegar; se o Passageiro já informou a falta do motorista, o Motorista não pode marcar falta do Passageiro e só pode contestar.
- 9b.2. Retorna ao passo em que estava.

**11c. "Concluída" antes do horário de partida** (`ride_too_early`)
- 11c.1. Sistema recusa e informa a partir de quando vale.
- 11c.2. Retorna ao passo 11.

### 8.3 Alternativas causadas por erro de processamento ou do sistema

**1a. Falha na entrega do lembrete**
- 1a.1. Sistema tenta de novo três vezes, com intervalo crescente, e depois por uma rotina a cada 10 minutos.
- 1a.2. O Passageiro também pode confirmar pela tela da carona; o caso de uso segue no passo 2.

**11d. A rotina de conclusão automática não consegue travar a carona**
- 11d.1. Sistema pula essa carona nessa execução (cada carona é fechada isoladamente) e tenta de novo na próxima.
- 11d.2. Avança ao passo 12 quando conseguir.

**\*a. Falha de rede em qualquer passo** (o `*` marca "qualquer passo", convenção de Cockburn, 2001, citado no deck 34, slide 35; não aparece no texto dos slides)
- \*a.1. Sistema informa o erro e mantém o último estado conhecido da carona.
- \*a.2. O participante toca "Tentar de novo" e o caso de uso volta ao passo em que estava. O SOS (UC-16) disca 190 pelo telefone e não depende da rede de dados.

## 9. Regras de negócio

Registradas à parte da narrativa, como pede o deck 35, slide 23.

| ID | Regra | Fonte |
|---|---|---|
| RN-01 | **Janelas de tempo:** lembrete em T−60 min; "Saindo" aceito a partir de T−60 min; "Concluída" a partir de T (horário de partida); conclusão automática em T+3 h. | spec 04 §4.5; spec 13 `ride_day_presence`, `start_ride`, `complete_ride` |
| RN-02 | **Pedidos que não foram decididos** são recusados quando a carona começa ou termina, com o aviso "Pedido não aceito"; a confirmação de "Saindo" diz quantos. | spec 04 §4.5; spec 13 `start_ride` |
| RN-03 | **Liberação automática:** o Passageiro aceito que não confirmou até T−15 min perde a vaga, desde que tenha sido avisado até T−30 min (quem foi aceito depois disso nunca é liberado pela rotina). As duas primeiras liberações do semestre não contam; a partir da terceira, cada uma soma 1 cancelamento tardio. | spec 04 §4.5; spec 13 `ride_day_presence` |
| RN-04 | **Cancelamento do Passageiro:** até 2 h antes é livre; depois conta "cancelamento tardio". Não há multa nem taxa de cancelamento: o aplicativo nunca segura dinheiro. | spec 04 §4.6 |
| RN-05 | **Falta do Passageiro:** marcada pelo Motorista depois da tolerância de horário e até 24 h após a conclusão; 3 faltas no semestre suspendem a conta automaticamente, com recurso pelo canal de denúncia. | spec 04 §4.6; spec 13 `mark_no_show` |
| RN-06 | **Confiabilidade do Motorista:** a falta do motorista conta uma vez por carona; 2 no semestre suspendem a publicação por 14 dias; o Motorista contesta em até 24 h e a moderação corrige os contadores. Cancelamento do motorista conta só se deixou alguém sem vaga aceita; 3 no semestre suspendem a publicação por 14 dias. | spec 04 §4.6; spec 13 `report_driver_no_show`, `driver_cancel_ride` |
| RN-07 | **Quem conta como "viajou":** só o Passageiro aceito que não faltou e não informou falta do motorista. Carona em que ninguém viajou não conta para ninguém. | spec 04 §4.6; spec 13 `complete_ride` |
| RN-08 | **Contribuição fora do app:** o Passageiro paga por Pix direto ao Motorista (copia-e-cola), 100% para o Motorista; "Paguei" e "Recebi" não têm prazo, porque o Pix muitas vezes chega depois. | spec 05 §6.1; spec 13 `mark_paid` / `mark_received` |
| RN-09 | **Posição ao vivo:** só a do Motorista, só com o app aberto, de 30 min antes da partida até o fim da carona; guarda-se só o último ponto, apagado na conclusão, no cancelamento, quando o Motorista para e no máximo 2 h depois. | spec 04 §4.5; spec 05 §5 |
| RN-10 | **Link de compartilhamento:** mostra primeiro nome do motorista, carro, placa mascarada, ponto de encontro e horário previsto; expira 6 h depois do fim da carona. | spec 05 §5; spec 13 §6.3, `create_trip_share` |
| RN-11 | **Chat:** só motorista e passageiros com vaga confirmada; fica só de leitura 24 h depois da carona; mensagens guardadas 90 dias. | spec 04 §3, §5 |
| RN-12 | **Contadores** valem para o semestre corrente e aparecem na página "Suas métricas", cada um contra o seu limite ("1 de 3"). | spec 04 §4.6 |

## 10. Requisitos especiais (não funcionais)

(deck 34, slide 31)

- **RNF-01 Sem localização em segundo plano:** o aplicativo só envia a posição do Motorista com o app aberto, no máximo a cada 10 s ou 25 m; nunca pede a permissão "Sempre" (spec 04 §1, princípio 6, e §4.5; spec 05 §5).
- **RNF-02 Push rápido:** entrega em menos de 10 s para os avisos de pedido e aceite; avisos de trajeto não saem entre 22:00 e 07:00 (spec 06 §7; spec 13 §6.8). *Os lembretes do dia da carona não estão na lista do horário de silêncio.*
- **RNF-03 Horário do Rio:** todas as janelas (T−60, T−15, T+3 h, 20:00–05:59) no fuso do Rio (UTC−3), independentemente do aparelho (spec 13 `publish_ride`).
- **RNF-04 Concorrência:** as rotinas e as ações que mudam a carona travam a carona antes dos pedidos e dos perfis, para que uma vaga nunca volte duas vezes (spec 13 §6, "Concurrency").
- **RNF-05 Privacidade:** o contato de confiança recebe o mínimo; o número dele nunca sai do aparelho, a não ser na mensagem que a própria pessoa envia (spec 05 §4, §5).
- **RNF-06 Acessibilidade e idioma:** escala de fonte, contraste, rótulos para leitor de tela; textos em pt-BR; tom calmo nos textos de segurança, com o diretório de emergência a um toque (spec 04 §5, §6).

## 11. Variações tecnológicas e de dados

(deck 34, slide 32)

- **Confirmação de presença:** pelo push ou pela tela da carona.
- **Fim da carona:** "Concluída" tocado pelo Motorista ou conclusão automática em T+3 h.
- **Mapa ao vivo** (extensão UC-14): rota, horário previsto e próxima curva vêm do provedor de rotas por uma função do servidor; mapa em 3D para o Motorista e em 2D para o Passageiro antes da partida.
- **Contato de confiança** (extensões UC-15 e UC-16): mensagem por WhatsApp ou, sem WhatsApp, por SMS, sempre enviada pela própria pessoa.
- **Com taxa por vaga (versão futura, fora do MVP):** nada muda no dia da carona; compartilhamento e SOS nunca esperam pagamento (spec 13 §6.3).

## 12. Frequência

*Hipótese de elicitação, não medida:* uma vez por carona publicada com passageiro aceito; em dias letivos, até duas por motorista (ida e volta). A métrica `ride_completed` (spec 04 §5, Analytics) vai medir o número real no piloto.

## 13. Questões em aberto

(deck 34, slide 33)

1. **"Estou no ponto" e "Cheguei no ponto"** estão no escopo Must (spec 04 §3) e "Cheguei no ponto" gera avisos (spec 04 §4.5), mas o contrato do MVP (spec 13 §6 e §6.8) não traz função nem tipo de push para eles. Os passos 8 a 10 descrevem o comportamento pedido no spec 04; como o Sistema registra e entrega esses avisos é **hipótese** a confirmar com a equipe de desenvolvimento.
2. **Cancelamento do motorista sem passageiro aceito** não conta: decisão "por padrão" registrada em 06/12/2026, que o dono do produto ainda pode mudar (spec 04 §4.6).
3. **"Depois da segunda vez"** da liberação automática foi lido como "da terceira em diante no semestre" (spec 04 §4.5); confirmar com o dono do produto.
4. **Nível do caso de uso:** a carona dura de 1 a 4 horas e envolve várias pessoas, o que fica no limite do critério "uma pessoa, uma sessão" (deck 35, slide 5). O grupo a tratou como um único objetivo de usuário (fazer a carona acontecer) e deixou fora dela o que pode ser feito depois e separadamente: pagamento (UC-17) e avaliação (UC-19).
5. **Desvio de rota e gravação de áudio** ficaram para depois do MVP (spec 05 §5, "Later").
