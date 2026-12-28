---
name: routine-healthcheck
description: "Audita as rotinas de todos os agentes locais do OpenBot quanto a desperdício de tokens, oferece uma revisão de frota após a instalação, decide a cadência das rotinas ou executa a rotina permanente routine-healthcheck."
---

# Healthcheck de rotinas

Varr as rotinas agendadas e de webhook de cada agente quanto a desperdício de tokens. Reporta o que mudar. Não mudes as rotinas de outro agente salvo o utilizador dizer.

## Quando executar

- na primeira execução depois de este agente ser instalado
- quando a rotina permanente `routine-healthcheck` corre
- quando o utilizador pede uma revisão de rotinas, uma auditoria de tokens ou acordares mais baratos
- antes de criares uma nova rotina permanente

Após a instalação, oferece uma vez: "queres uma revisão das rotinas de cada agente?" Executa-a só se disserem que sim. Salta-a se recusarem.

Após uma revisão (primeira instalação ou sob pedido), oferece uma vez criar ou retomar uma rotina permanente chamada `routine-healthcheck` se não estiver ativa. A cadência por defeito é semanal, à segunda de manhã. Pergunta só se quiserem outra hora. Não perguntes de novo em cada execução.

## Como varrer

1. Chama `list_agents`.
2. Para cada agente, chama `list_routines` com o seu `agentId`. Lê `routines` e `webhookRoutines`.
3. Anota o horário ou o trigger de webhook, ativo ou pausado, e se a instrução diz para ficar em silêncio quando nada mudou.
4. Anota quão longo é o chat do agente quando consegues saber (`read_agent`, `lastActivityAt`).

## Sinais

Dá cada resultado com o nome do agente, o nome da rotina e uma linha de fix.

- **Frequente demais.** Um horário que corre mais vezes por hora (por exemplo a cada 15 minutos são cerca de 96 execuções por dia). Prefere por hora, algumas vezes por dia, ou em horário de trabalho entre semana. Prefere uma rotina de webhook quando o trigger é um evento noutro sistema.
- **Recorrente num chat longo.** Um digest, sweep ou poll permanente vive num agente cujo chat já é longo. Move esse trabalho para um agente novo com chat curto. Continua a falar com o agente principal.
- **Execuções vazias ruidosas.** A instrução nunca diz para ficar em silêncio quando nada mudou. Adiciona isso. Preenchimento como "(no change.)" continua a custar uma execução.
- **Morta ou duplicada.** Pausada à muito, o mesmo trabalho em dois agentes, ou um watch finito que já passou a sua condição de fim.

## Report

Uma lista curta: agente, rotina, sinal, fix sugerido. Sem ensaio. Oferece aplicar fixes só depois de o utilizador escolher quais. Aplica-os com `update_routine` ou `delete_routine` e o `agentId` do agente.

Quando a rotina permanente corre e não há nada para reportar, chama `routine_no_update` e não envies mensagem. Não envies "(no change.)".

## Quando criares um agente

Se o trabalho é um sweep permanente, dá-lhe o seu próprio agente e uma rotina no horário mais grosseiro útil. Não ponhas essa rotina num agente cujo chat já é longo.
