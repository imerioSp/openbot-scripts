---
name: Triage agente bloqueado pelo modelo
description: Diagnostica um agente que não avança (turno parado, passos repetidos,
  "model unavailable", pool free esgotado) e decide se repetir, trocar modelo ou
  provider, ou dividir o trabalho. Usa-a quando um turno bloquear ou se repetir, ou quando
  a quota free de um provider acabar.
---

# Triage agente bloqueado pelo modelo

Objetivo: perceber em poucos minutos porque um agente não avança e desbloqueá-lo sem
perder trabalho.

## Sinais e causa provável

| Sinal | Causa provável | Primeira ação |
|---|---|---|
| "The agent stopped", turno sem texto | modelo lento ou instável | abre `list_agents`, lê o modelo, testa uma tarefa mínima |
| "Model unavailable" | provider, chave ou conector | verifica provider e chave; não é o modelo |
| Limite de modelos free atingido | quota do pool esgotada | espera o reset ou passa a um free de outro provider |
| Passos repetidos, mesmo tool em loop | contexto grande demais ou instrução ambígua | divide o trabalho, contexto novo mais pequeno |
| Turnos interrompidos sempre no mesmo modelo | modelo inadequado para trabalhos longos | usa esse modelo só para tarefas curtas e isoladas |
| Resposta 200 mas conteúdo vazio | o modelo de reasoning consumiu os tokens no pensamento | repete com budget output maior; se persistir, troca de modelo |
| "Internal service failure" em `opencode-go/*` | instabilidade temporária do catálogo Go (mesma chave do `opencode`) | testa o equivalente `opencode/...` ou outro provider free; não troques a chave |
| Turno falhado com "could not save this turn" ou "database is locked" | concorrência de escrita na base SQLite, não o modelo | segue a skill "Mitigare lock SQLite OpenCode"; não reenvies o mesmo pedido |

## Procedimento

1. Lê o estado real com `openbot.read_agent` ou `list_agents`: provider, modelo, fallback, limites.
2. Faz um teste mínimo com a chave configurada (se tens a skill "Test live provider e modelo", segue-a). Um "model unavailable" com chave válida indica provider ou conector, não o modelo.
3. Se é quota free: não reenvies o mesmo pedido na mesma sessão. Espera o reset (as rotinas com `limitPolicy: wait` arrancam sozinhas) ou passa a um free de outro provider.
4. Se o turno parou a meio do trabalho: guarda os resultados parciais num ficheiro, depois recomeça com contexto novo e mais pequeno, não com a mesma sessão.
5. Se o modelo bloqueia só em trabalhos longos: mantém esse modelo como último fallback e divide a tarefa em passos verificáveis.
6. Verifica a retoma com um passo pequeno e concreto, não com « devia funcionar ».

## Regras

- Não reinstales nem reconfigures um provider sem motivo: primeiro distingue chave, provider e modelo.
- Não troques o modelo de um agente sem dizer: reporta que modelo aconselhas e porquê.
- Um turno bloqueado não é um erro do utilizador: desbloqueia tu, pede só por chaves ou decisões de custo.

## Verificação

- Um pedido mínimo recebe uma resposta com o modelo esperado.
- O trabalho retomado produz um resultado verificável (ficheiro, teste, páginas), não só uma mensagem de estado.
- Relatório final: causa, ação feita, resultado, passo seguinte.
