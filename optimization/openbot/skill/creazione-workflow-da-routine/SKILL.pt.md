---
name: criação-de-workflow-a-partir-de-rotina
description: "Converte as rotinas ativas em workflows do OpenBot: lista routine_id, título,
  hora/fuso, agentId e instrução de cada rotina ativa, pede ao usuário criar o workflow no
  chat (trigger, nó agent, nó output notify, arestas) e depois colocar as rotinas originais
  em pausa. Use para migrar rotinas sem duplicar as execuções."
---

# Criação de workflow a partir de rotina

## Procedimento

1. Leia suas próprias rotinas
   - Execute `openbot.list_routines` sem `agentId`.

2. Leia as rotinas dos outros agentes
   - Para cada agente proprietário, obtenha o `agentId` com `openbot.list_agents`.
   - Execute `openbot.list_routines agentId=<id>` para cada agente.

3. Leia as rotinas de canal
   - Abra o banco de dados somente leitura `/data/.config/OpenBot/openbot.db`, tabelas `projection_channel_routines` e `projection_agent_routines`.
   - Se não estiver acessível, sinalize no relatório.

4. Verifique os workflows existentes
   - Para cada rotina encontrada, execute `openbot.read_workflow` com o título da rotina.
   - Se já existir um workflow com o mesmo título, salte a conversão.

5. Converta as rotinas ainda não convertidas
   - Para cada uma, liste ao usuário: `routine_id`, título, hora, fuso, `agentId`, instrução completa.
   - Peça ao usuário para criar o workflow no chat do OpenBot com `openbot.edit_workflow` sem `workflowId`, passando:
     - `title` = nome da rotina
     - `trigger` = mesma hora e mesmo fuso da rotina
     - nó `agent` = mesmo `agentId` e mesma instrução da rotina
     - nó `output` = `target: notify`
     - `edges`: trigger → agent → output
   - Após a criação do workflow, coloque a rotina original em pausa:
     - própria → `openbot.update_routine active:false`
     - de outro agente → `openbot.send_message` ao proprietário pedindo para definir `active:false`, sem outras alterações
     - de canal → anotar «a fazer por uma pessoa no canal» (alterações de rotinas de canal exigem pedido humano direto no canal).

6. Reporte o resultado
   - Liste os workflows criados, as rotinas pausadas, os pedidos de pausa enviados aos proprietários e as rotinas de canal bloqueadas aguardando ação humana.

## Regras

- Não use `openbot.edit_workflow` a partir de um agente: apenas uma pessoa diretamente no chat do OpenBot pode criar, excluir ou executar um workflow. Não tente de novo, a operação permanece negada.
- Não delegue ao Configuratore: ele também é um agente e encontra o mesmo bloqueio.
- Liste todas as rotinas ao usuário antes de pedir a criação dos workflows, para não saltar conversões.
- Crie o workflow antes de pausar a rotina original, para não deixar a execução descoberta.
- Não modifique as rotinas de canal a partir de um agente: elas exigem pedidos humanos diretos no canal.
- Não inclua datas, números de PR ou de issue, citações do usuário, segredos ou dados pessoais no relatório.

## Resultado esperado e verificação

- Cada rotina ativa tem um workflow correspondente com o mesmo título, trigger, agente, instrução e nó output notify.
- As rotinas originais convertidas estão em pausa (`active:false`).
- O relatório lista os workflows criados, as pausas feitas, os pedidos enviados aos proprietários e as rotinas de canal aguardando ação humana.
