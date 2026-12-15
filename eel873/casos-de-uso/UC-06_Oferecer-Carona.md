# UC-06 Oferecer carona

**Responsável:** Lucas Pereira Pacheco de Medeiros

EEL873 — Engenharia de Software · 2026/2 · Prof. Geraldo Xexéo · Grupo P · Projeto UFRJway

---

| Campo | Valor |
|---|---|
| **Caso de uso** | UC-06 Oferecer carona (sem sufixo: nível de objetivo do usuário, deck 33, slide 48) |
| **Ator primário** | Motorista |
| **Atores secundários** | Serviço de mapas (sugestões de endereço), Serviço de notificações (aviso aos passageiros com trajeto salvo) |
| **Escopo** | Sistema UFRJway, caixa-preta (deck 33, slides 36 e 38) |
| **Nível** | Objetivo do usuário: uma pessoa, uma sessão (deck 33, slide 47) |
| **Forma da narrativa** | Descrição numerada, detalhamento expandido (deck 34, slides 7 e 13) |
| **Relações no diagrama** | «include» UC-25 Calcular contribuição- (passo 11) |
| **Fonte no produto** | spec 04 §3 (Must: "Publish ride"), §4.3, §4.9; spec 05 §3; spec 13 §6 (`publish_ride`, `publish_template`), §6.3, §6.5 |

## 1. Atores

- **Motorista**: membro da comunidade UFRJ (estudante, servidor ou docente) que já faz o trajeto e quer dividir os custos com quem vai junto. É o "Motorista Estudante" e parte dos "Servidores/Docentes" da planilha T1.
- **Serviço de mapas**: sistema externo que transforma o texto digitado em sugestões de endereço com coordenadas e, no "usar minha localização", transforma a posição em endereço.
- **Serviço de notificações**: sistema externo de push que entrega o aviso "Carona nova" aos passageiros cujo trajeto salvo combina com a carona.

## 2. Gatilho

Externo (deck 34, slide 22): o Motorista decide oferecer as vagas livres de um trajeto que já vai fazer e abre a aba "Oferecer" do aplicativo.

## 3. Interessados

| Interessado (planilha T1) | Interesse neste caso de uso |
|---|---|
| Motorista Estudante, Servidores/Docentes | Publicar uma vez (ou para o semestre inteiro) e receber pedidos sem combinar dinheiro por mensagem. |
| Passageiro Estudante | Encontrar a carona na busca e ser avisado se ela combina com um trajeto salvo. |
| SMTR e DETRO-RJ | A contribuição não pode passar do custo real: é rateio, não transporte remunerado (spec 05 §1, §3). |
| DISEG - UFRJ, Prefeitura Universitária | O embarque no campus acontece em pontos de encontro conhecidos (hubs). |
| Encarregado de LGPD | Endereço e pino guardados só o necessário; textos públicos sem dados de contato. |
| Grupos de WhatsApp | Concorrência: o caso de uso precisa ser mais simples do que postar no grupo. |

## 4. Pré-condições

Garantidas pelo resto do sistema e não testadas aqui (deck 34, slide 24):

1. O Motorista está autenticado com e-mail da UFRJ e aceitou os termos e o código de conduta (UC-01).
2. O Motorista concluiu UC-04 Cadastrar-se como motorista: tem um carro ativo (modelo, cor, placa, até 4 lugares) e cadastro "em análise" ou "verificado".
3. Os pontos de encontro do campus (hubs) e a lista de zonas e bairros estão carregados (UC-23).

## 5. Pós-condições de sucesso

1. Existe uma carona com status **aberta** e `vagas livres = vagas oferecidas`, visível na busca dos outros membros conforme as regras de visibilidade (RN-11). Numa carona recorrente, existe a série e as caronas das próximas datas.
2. O cálculo da contribuição (distância, preço do combustível, consumo, pedágios, teto) fica guardado na carona para o "Ver a conta" e o comprovante de rateio.
3. Os passageiros com trajeto salvo que combina foram avisados ou receberam um pedido automático, conforme a configuração de cada trajeto (RN-12).
4. Nenhum dado de contato do Motorista (nome completo, placa, WhatsApp, chave Pix) ficou visível: só aparece para quem tiver vaga confirmada (RN-10).

## 6. Cenário principal de sucesso (fluxo principal)

1. Motorista abre "Oferecer carona".
2. Sistema exibe a página de publicação, com o atalho da última carona do Motorista e o quadro de demanda por corredor (quantas pessoas salvaram trajetos por corredor e hora).
3. Motorista escolhe o sentido: **Ida (pra UFRJ)** ou **Volta (da UFRJ)**.
4. Motorista escolhe o ponto de encontro do campus (padrão: Fundão).
5. Motorista digita o endereço da outra ponta da carona.
6. Sistema consulta o Serviço de mapas e exibe as sugestões de endereço.
7. Motorista escolhe uma sugestão.
8. Sistema identifica a zona e o bairro do endereço, preenche o texto do ponto de encontro e guarda o pino.
9. Motorista escolhe o dia (Hoje, Amanhã ou "Outro dia"), o horário de saída e a tolerância.
10. Motorista informa quantas vagas oferece.
11. Sistema executa **UC-25 Calcular contribuição-** e exibe "custo estimado R$ Y, sugerido R$ X por pessoa", com a distância e os pedágios usados.
12. Motorista mantém o valor sugerido ou ajusta a contribuição entre "Grátis" e o teto.
13. Motorista confirma em "Publicar carona".
14. Sistema valida a carona (RN-01 a RN-09) e a registra como **aberta**.
15. Sistema compara a carona com os trajetos salvos ativos e, pelo Serviço de notificações, avisa cada Passageiro cujo trajeto combina; nos trajetos com "Pedir vaga automaticamente", registra o pedido em nome do Passageiro (RN-12).
16. Sistema exibe a carona publicada ao Motorista, com o valor por pessoa.

## 7. Extensões (fluxos alternativos)

Cada extensão tem identificação (passo + letra), condição, ações corretivas e finalização (deck 34, slides 29–30). Estão separadas pelos três tipos do deck 34, slide 28.

### 7.1 Alternativas comuns

**2a. Motorista quer repetir a última carona** (ou toca "Publicar de novo" numa carona passada)
- 2a.1. Motorista toca o ícone "Repetir a última carona".
- 2a.2. Sistema preenche a página com o sentido, o ponto do campus, a outra ponta (bairro, texto e pino), o horário, as vagas, a opção só mulheres, as observações e a contribuição, na próxima data com o mesmo dia da semana; a contribuição é recalculada com o preço de combustível de hoje.
- 2a.3. Sistema informa de onde veio o preenchimento e oferece "Começar do zero".
- 2a.4. Retorna ao passo 9 (o Motorista revisa o que quiser e segue).

**5a. Motorista prefere escolher o bairro numa lista**
- 5a.1. Motorista toca "Não achou? Escolher o bairro na lista".
- 5a.2. Sistema exibe as zonas e, escolhida a zona, os bairros.
- 5a.3. Motorista escolhe a zona e o bairro e, se quiser, escreve o ponto de encontro.
- 5a.4. Avança ao passo 9.

**5b. Motorista usa "usar minha localização"**
- 5b.1. Sistema pede a permissão de localização em primeiro plano (nunca "Sempre", RNF-02).
- 5b.2. Sistema obtém a posição do aparelho e consulta o Serviço de mapas para obter o endereço.
- 5b.3. Avança ao passo 8.

**8a. Motorista quer ajustar o ponto de encontro**
- 8a.1. Motorista edita o texto do ponto de encontro (uma linha opcional, com dica).
- 8a.2. Retorna ao passo 9. O texto é checado no passo 14 (RN-07).

**9a. Carona recorrente**
- 9a.1. Motorista liga "Repetir toda semana".
- 9a.2. Sistema troca a escolha de dia pelos dias da semana (Seg…Sex) e pela data final (padrão: fim do semestre).
- 9a.3. Motorista escolhe os dias, o horário, a tolerância e a data final no calendário.
- 9a.4. Retorna ao passo 10. No passo 14 o Sistema registra a série e gera as caronas das próximas datas; no passo 15 envia um único aviso por trajeto salvo para todas elas.

**9b. Carona em outro dia**
- 9b.1. Motorista toca "Outro dia".
- 9b.2. Sistema abre o calendário, até 60 dias à frente (RN-05).
- 9b.3. Motorista toca o dia.
- 9b.4. Retorna ao passo 9 para escolher o horário.

**10a. Motorista mulher quer uma carona só para mulheres**
- 10a.1. Motorista liga "Só mulheres" (a opção só aparece se o gênero do perfil for Mulher, RN-04).
- 10a.2. Retorna ao passo 11.

**11a. Distância sugerida maior que a real, ou há pedágio**
- 11a.1. Motorista abre a linha "≈ 12,4 km · sem pedágio · Ajustar".
- 11a.2. Motorista diminui a distância e/ou marca os pedágios do trajeto (só os da tabela oficial).
- 11a.3. Sistema recalcula o custo, a sugestão e o teto (UC-25).
- 11a.4. Retorna ao passo 12.

**12a. Motorista oferece a carona de graça**
- 12a.1. Motorista toca "Grátis".
- 12a.2. Sistema registra contribuição zero.
- 12a.3. Avança ao passo 13.

**13a. Motorista quer deixar observações** (bagagem, mochila, silêncio, música…)
- 13a.1. Motorista toca "Adicionar observações" e escreve.
- 13a.2. Retorna ao passo 13. O texto é checado no passo 14 (RN-07).

**16a. Motorista quer encerrar uma carona recorrente** (lista "Suas caronas recorrentes" na mesma página)
- 16a.1. Motorista toca "Encerrar" numa série.
- 16a.2. Sistema encerra a série: não gera novas datas, cancela as próximas caronas sem passageiro aceito, sem contar como cancelamento do motorista, e mantém as que têm passageiro.
- 16a.3. O caso de uso termina normalmente. (Cancelar uma carona com passageiro aceito é UC-07.)

### 7.2 Alternativas causadas por erro nos dados

**8b. O endereço escolhido não corresponde a um bairro conhecido**
- 8b.1. Sistema abre sozinho a escolha de zona e bairro.
- 8b.2. Motorista escolhe a zona e o bairro.
- 8b.3. Retorna ao passo 9.

**11b. Distância ausente ou inválida**
- 11b.1. Sistema abre sozinho o ajuste da distância e pede o valor em km.
- 11b.2. Motorista informa a distância (entre 0,5 e 300 km).
- 11b.3. Retorna ao passo 11.

**12b. Valor acima do teto**
- 12b.1. O controle de valor não passa do teto; se um valor acima chegar ao servidor, o Sistema recusa (`over_cap`) e mostra o teto.
- 12b.2. Retorna ao passo 12.

**14a. Texto com dado de contato** (telefone, e-mail, @, link ou chave Pix nas observações ou no ponto de encontro)
- 14a.1. Sistema recusa a publicação (`contact_in_text`), vibra, rola até o bloco com erro e explica que contato só é trocado depois da vaga confirmada.
- 14a.2. Motorista corrige o texto.
- 14a.3. Retorna ao passo 13.

**14b. Vagas acima da capacidade do carro**
- 14b.1. Sistema recusa e mostra o máximo de vagas do carro cadastrado (até 4, RN-03).
- 14b.2. Retorna ao passo 10.

**14c. Carona idêntica já publicada** (mesmo horário, sentido, ponto do campus e zona, ainda aberta ou cheia)
- 14c.1. Sistema não cria uma segunda carona e devolve a existente.
- 14c.2. Avança ao passo 16.

**14d. Limite de caronas atingido** (4 no mesmo dia, ou 6 séries recorrentes ativas, RN-08)
- 14d.1. Sistema recusa (`daily_limit` ou `template_limit`) e informa o limite.
- 14d.2. Motorista escolhe outra data (retorna ao passo 9) ou encerra uma série (16a); se não quiser, o caso de uso termina sem publicar.

**14e. Publicação suspensa** (3 cancelamentos do motorista ou 2 faltas como motorista no semestre, RN-09)
- 14e.1. Sistema recusa e informa que a publicação está suspensa e por quê.
- 14e.2. O caso de uso termina com falha, sem publicar.

### 7.3 Alternativas causadas por erro de processamento ou do sistema

**6a. Serviço de mapas indisponível ou sem resultado**
- 6a.1. Sistema informa que não encontrou o endereço.
- 6a.2. Segue como em 5a (lista de bairros). *(Inferido: a lista de bairros é o caminho de reserva previsto no spec 04 §4.3; o spec não descreve a falha do provedor.)*

**11c. Preço do combustível indisponível** (dado de referência não carregado)
- 11c.1. Sistema não calcula a sugestão, mostra "Tentar de novo" e não permite publicar (nada de carona de R$ 0 por acidente, RN-02).
- 11c.2. Motorista toca "Tentar de novo": se o preço carregar, retorna ao passo 11; se não, o caso de uso termina com falha.

**15a. Horário de silêncio (22:00–07:00) ou partida em menos de 30 minutos**
- 15a.1. Sistema não avisa ninguém agora. No horário de silêncio, a carona é comparada depois, pela rotina que roda a cada 15 minutos; com partida em menos de 30 minutos, não é comparada.
- 15a.2. Avança ao passo 16.

**15b. Falha na comparação com os trajetos salvos**
- 15b.1. Sistema registra o erro e publica mesmo assim; a rotina de 15 minutos tenta de novo.
- 15b.2. Avança ao passo 16.

**\*a. Falha de rede em qualquer passo** (o `*` marca "qualquer passo", convenção de Cockburn, 2001, citado no deck 34, slide 35; não aparece no texto dos slides)
- \*a.1. Sistema informa o erro e mantém o que foi preenchido.
- \*a.2. Motorista toca "Tentar de novo" e o caso de uso volta ao passo em que estava.

## 8. Regras de negócio

Registradas à parte da narrativa, como pede o deck 35, slide 23 (fórmulas, estados e cardinalidades não entram nos passos).

| ID | Regra | Fonte |
|---|---|---|
| RN-01 | **Teto da contribuição.** `custo = distância ÷ consumo × preço do combustível + pedágios`; o teto por pessoa é `custo ÷ 2` (o motorista sempre paga a sua parte); o Motorista escolhe de 0 ao teto. O que cada passageiro deve é `min(valor escolhido, custo ÷ (1 + passageiros aceitos))`, recalculado a cada aceite ou cancelamento, de modo que o Motorista nunca recebe mais que o custo da viagem. Valores por pessoa são arredondados para baixo, no centavo. | spec 05 §3, §3.0 |
| RN-02 | **Entradas do cálculo vêm do servidor.** Preço do combustível e consumo saem da configuração (média mensal da ANP-RJ; 11 km/L por padrão); o que o aparelho mandar é ignorado. Sem preço, nada é publicado. Pedágios só da tabela oficial. A distância é limitada pela estimativa do servidor para o ponto do campus, o bairro e o pino, e só pode diminuir. | spec 05 §3, §3.1 |
| RN-03 | **Vagas:** de 1 a 4, e no máximo a capacidade do carro cadastrado (que também é no máximo 4). | spec 04 §4.3; spec 13 `publish_ride`, `register_vehicle` |
| RN-04 | **Só mulheres:** só uma motorista com gênero Mulher pode restringir a carona; quem vê e pede essas caronas também precisa ter gênero Mulher. | spec 04 §4.3; spec 05 §5; spec 13 `publish_ride`, `search_rides` |
| RN-05 | **Datas:** carona única até 60 dias à frente; data final da série até 365 dias à frente (padrão: fim do semestre). Datas e horas são escolhidas, nunca digitadas; horário em passos de 5 minutos, no fuso do Rio (UTC−3). | spec 04 §4.3; spec 13 `publish_ride` |
| RN-06 | **Uma ponta é sempre um ponto do campus** (hub); a outra é bairro/zona com pino opcional. Sentido Ida (pra UFRJ) ou Volta (da UFRJ). | spec 04 §1 (princípio 3), §4.3 |
| RN-07 | **Textos sem contato antes da vaga confirmada:** observações e ponto de encontro não podem ter telefone (8 ou mais dígitos), e-mail, @, link ou chave Pix. | spec 05 §6.5; spec 13 §6.3 |
| RN-08 | **Limites:** no máximo 4 caronas não canceladas por motorista por dia (horário do Rio) e 6 séries recorrentes ativas. Publicar de novo a mesma carona devolve a existente. | spec 04 §4.3; spec 13 §7 |
| RN-09 | **Suspensão da publicação:** 3 cancelamentos do motorista que deixaram alguém sem vaga, ou 2 caronas com falta do motorista informada, no semestre, suspendem a publicação por 14 dias. | spec 04 §4.6; spec 13 `driver_cancel_ride`, `report_driver_no_show` |
| RN-10 | **Portão de contato:** nome completo, placa, WhatsApp, chave Pix e chat só aparecem para quem tem vaga confirmada; antes disso, só o perfil público (primeiro nome e inicial, foto, vínculo, unidade, selos, avaliação, modelo e cor do carro). | spec 05 §6.5; spec 13 §6.3 |
| RN-11 | **Visibilidade na busca:** a carona não aparece para o próprio motorista, para quem está bloqueado com ele (nos dois sentidos), nem depois da partida; carona "só mulheres" só aparece para mulheres. | spec 13 `search_rides` |
| RN-12 | **Aviso e pedido automático:** a carona combina com um trajeto salvo quando tem o mesmo sentido, o mesmo campus, dia da semana e horário dentro da janela, bairro igual ou vizinho (ou pino a até 4 km) e vaga livre. O pedido automático só é feito se a partida for daqui a 2 h ou mais, a contribuição couber no máximo do trajeto e o passageiro não tiver outro pedido nessa carona. No máximo 3 avisos por dia por pessoa; nenhum aviso de trajeto entre 22:00 e 07:00. O motorista ainda aceita ou recusa cada pedido. | spec 04 §4.8; spec 13 §6.5, §6.8 |
| RN-13 | **Vocabulário:** carona, contribuição, rateio, ponto de encontro; nunca "corrida", "tarifa" ou "preço da corrida". | spec 04 §1 (princípio 1), §6 |

## 9. Requisitos especiais (não funcionais)

Associados a este caso de uso (deck 34, slide 31):

- **RNF-01 Segurança dos dados:** toda gravação passa por uma função do servidor que confere dono, teto e limites; o aplicativo não escreve direto na tabela de caronas. Todas as tabelas têm política de acesso por linha (RLS). (spec 13, introdução; spec 06 §7)
- **RNF-02 Localização só em primeiro plano:** "usar minha localização" pede a permissão de uso com o app aberto; nunca "Sempre" nem localização em segundo plano. (spec 04 §1, princípio 6; spec 05 §5)
- **RNF-03 Fuso fixo:** horários tratados no horário do Rio, independentemente do fuso do aparelho. (spec 13 `publish_ride`)
- **RNF-04 Acessibilidade:** escala de fonte, contraste e rótulos para leitor de tela (o ícone de repetir é lido como "Repetir a última carona"); textos em pt-BR num único arquivo de tradução. (spec 04 §4.3, §5)
- **RNF-05 Custo de operação baixo:** endereço digitado usa provedor gratuito por padrão; a rota é calculada uma vez, no servidor, na publicação. (spec 06 §1; spec 04 §4.3)
- **RNF-06 Dados no Brasil:** banco na região de São Paulo. (spec 06 §7)

## 10. Variações tecnológicas e de dados

(deck 34, slide 32)

- **Outra ponta:** busca de endereço com autocompletar, posição atual do aparelho, ou lista de zonas e bairros (caminho de reserva).
- **Serviço de mapas:** Photon (instância pública, sem chave) por padrão; Google Places Autocomplete como alternativa configurável. Mapas: MapLibre com OpenFreeMap. (spec 06 §1; spec 04 §4.4)
- **Carona única ou recorrente:** a mesma página publica uma carona (`publish_ride`) ou uma série semanal (`publish_template`), que gera as caronas de cada data.
- **Contribuição:** valor sugerido, valor ajustado até o teto, ou "Grátis" (zero).
- **Origem do preenchimento:** página vazia, "Repetir a última carona" ou "Publicar de novo" numa carona passada.

## 11. Frequência

*Hipótese de elicitação, não medida:* algumas vezes por semana por motorista ativo, menos para quem publica uma série recorrente no início do semestre (a persona Bia, do spec 04 §2, dirige Seg/Qua/Sex). A métrica `ride_published` (spec 04 §5, Analytics) vai medir o número real no piloto.

## 12. Questões em aberto

(deck 34, slide 33)

1. **Motorista "em análise" pode publicar?** Hoje pode, para que os primeiros motoristas entrem antes da primeira revisão; o selo "Motorista verificado" só aparece depois da aprovação. É um risco residual aceito até a decisão (spec 11 Q30).
2. **Limite de distância sem dado do bairro:** sem centroide do bairro e sem pino, o servidor não tem como limitar a distância informada pelo motorista; fecha quando os centroides do data.rio ou o cálculo de rota forem integrados (spec 05 §3.1, caso 3).
3. **Números dos trajetos salvos** (3 avisos por dia, piso de demanda 1 no beta) são primeiras estimativas, a revisar com dados do beta (spec 11 Q23).
4. **Filtro de contato:** quantas vezes ele bloqueia texto legítimo (um CEP no ponto de encontro, por exemplo)? A revisar com os eventos `contact_text_rejected` (spec 11 Q22).
5. **Taxa por vaga** ("Later" no spec 04 §3): fora do MVP. Se for ligada, a vaga só fica confirmada depois do pagamento da taxa, o que muda RN-10.
