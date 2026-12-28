---
name: Desbloqueio de agentes OpenBot
description: "Desbloqueia agentes OpenBot parados por erro interno do serviço:
  verifica primeiro erros locais com o Configuratore, depois comunica à plataforma
  e pede reinício ao utilizador, e por fim reexecuta as tarefas que ficaram em
  espera. Usa-a quando um agente responde 'Internal service failure' ou um turno
  falha por erro de serviço."
---

# Desbloquear agentes OpenBot por erro interno do serviço

## Quando usar
- Um agente está `blocked` com `Internal service failure`.
- Um turno falhou por erro de armazenamento ou de serviço e o pedido do utilizador ficou sem resposta.
- Não usar para erros de configuração local já conhecidos.

## Procedimento
1. Anota as tarefas em espera: agentes bloqueados, turnos falhados, pedidos de utilizador sem resposta.
2. Pede ao Configuratore para verificar erros locais no servidor. Aguarda a resposta. Não inspeciones logs nem repares o serviço por conta própria.
3. Se o Configuratore encontrar erros locais, deixa-o resolvê-los ou indique o passo seguinte; não peças o reinício enquanto a causa não estiver clara.
4. Se não houver erros locais, informa o utilizador de que é um erro do serviço OpenBot. Pede-lhe para comunicar o problema à equipa da plataforma e reiniciar o serviço. Fornece o link https://github.com/openbot-hub/openbot/issues/new/choose e um relatório com erro, agentes envolvidos, verificação do Configuratore e timestamp.
5. Se o utilizador pedir, podes também pedir suporte ao Orchestratore para confirmar o bloqueio e as ações possíveis.
6. Depois do reinício declarado pelo utilizador, envia mensagens de verificação aos agentes bloqueados. Aguarda uma confirmação explícita; não considers desbloqueado sem resposta.
7. Se um agente confirmar que está desbloqueado, reexecuta imediatamente as tarefas em espera. Reúne os resultados e comunica eventuais ações manuais ou limites.
8. Se ninguém responder, informa o utilizador de que o serviço pode não ter voltado a estar online e aguarda confirmação ou nova resposta.
9. Não repares o serviço nem os logs; não alteres as rotinas de outros agentes sem pedido explícito.

## Verificação
- Cada agente anteriormente bloqueado respondeu ou executou a tarefa em espera.
- Os resultados são comunicados com evidências e ações manuais restantes.