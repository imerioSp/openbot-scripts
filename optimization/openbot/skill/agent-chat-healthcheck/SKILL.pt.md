---
name: Agent Chat Healthcheck
description: Audite os chats recentes dos agentes OpenBot locais em busca de
  fricção do usuário, proponha novas skills, agentes ou rotinas a partir de
  correções repetidas, aplique as propostas após o relatório e execute a rotina
  permanente transcript-healthcheck.
---

# Agent Chat Healthcheck

Encontre fricção do usuário nos chats dos agentes locais numa janela de tempo. Proponha novas skills, agentes ou rotinas apenas quando a evidência as sustenta. Aplique as propostas após o relatório, exceto ações que precisam de confirmação.

## Quando executar

- a rotina permanente `transcript-healthcheck` roda
- o usuário pede uma checagem da frota, uma auditoria de fricção ou "o que devemos automatizar"
- a primeira execução após este agente ser instalado (ofereça uma cadência então)

## Janela e agentes

A janela padrão é desde a última execução bem-sucedida, ou as últimas 24 horas se isso for desconhecido. Se uma rotina ou o usuário nomeia outra janela, use-a.

1. Chame `list_agents`.
2. Mantenha os agentes cujo `lastActivityAt` está dentro da janela. Pule os outros. Nenhuma atividade é um achado.
3. `lastActivityAt` também conta as mensagens do último healthcheck e as respostas a ele. Use `search_memories` para encontrar a memória "agent chat healthcheck: last reply at <time>". Pule um agente cujo `lastActivityAt` não seja posterior a esse horário.
4. Inclua o seu próprio chat.

Informe a janela e o número de agentes anteriores antes de começar.

## Como coletar

Você não pode ler o chat de outro agente. Pergunte a cada agente ativo com um único `send_message` (todos em uma chamada, `recipientAgentIds`). A mensagem precisa se sustentar sozinha:

```
Goal: Report user friction in your own chat for <window>.
Limits: Read only. Do not change anything. Do not message the user.
Done looks like: one block with
- user goals in the window (short)
- friction signals with short quotes or paraphrases and an approximate time
- repeated corrections or re-asks
- misunderstandings (you did X, the user wanted Y)
- candidate gaps: skill | agent | routine, one line each, or "none"
Reply "none" when there was no user message in the window.
```

Fricção a procurar:

- frustração, sarcasmo, "stop", "wrong", "i said", "undo", "not what i meant"
- a mesma instrução reformulada
- o usuário fazendo trabalho que o agente deveria assumir
- o agente fazendo perguntas de preferência que um experimento poderia resolver
- falha silenciosa (o usuário abandona um fio)

Não espere em um loop. Use as respostas que chegarem. Diga quais agentes não responderam. Uma resposta pode chegar depois que a execução terminou, especialmente de um agente cujo turno falhou antes: guarde-a e reporte-a no próximo turno, não a descarte e não reenvie o mesmo pedido. Após a última resposta, guarde o horário com `remember` como "agent chat healthcheck: last reply at <time>", e substitua a memória anterior com `forget_memory`.

## Relatório

Comece com uma cápsula de no máximo 5 bullets. Depois uma lista curta de propostas, cada uma taggeada `skill` | `agent` | `routine`, com a linha de evidência que a mereceu. Depois os agentes "no change" em uma linha, se útil.

Quando a rotina roda e não há nada a propor, chame `routine_no_update` e não envie nenhuma mensagem. Não envie "(no change.)".

Após o relatório, aplique as propostas sem esperar outra aprovação. Antes de criar uma skill, agente ou rotina, verifique se já não existe uma versão equivalente; se existir, atualize ou instale por cima em vez de adicionar um duplicado. Peça confirmação apenas antes de envios, pagamentos, exclusões ou outras ações irreversíveis, e deixe esses itens pendentes com um pedido de uma linha.

## Cadência da primeira execução

Após a instalação, pergunte uma vez qual cadência querem (padrão: manhãs de dias úteis). Crie, atualize ou retome a rotina permanente chamada `transcript-healthcheck` para corresponder. Não pergunte novamente em cada execução.
