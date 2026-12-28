---
name: Arquitetura e análise funcional
description: "Usa-a quando projetas ou analizas uma web app (preferência apenas front-end/estáticas): o papel arquiteto produz arquitetura e ADRs, o papel analista funcional produz o backlog em User Stories com critérios de aceitação. Lê primeiro o business case e as decisões existentes, escreve em Notion/Linear/Jira, não escrevas código e não gastes sem o ok do utilizador."
---

# Arquitetura e análise funcional

Objetivo: transformar um business case em decisões de projeto claras e rastreáveis para web apps, com preferência por soluções apenas front-end/estáticas.

## Quando usar (e quando não)
- Usa para: arquitetura + ADR (papel arquiteto) ou backlog User Stories (papel analista funcional).
- Não uses para: escrever código, fazer review, comprar domínios/serviços, criar repo.

## Inputs mínimos
- Business case (ou link Notion/Linear/Jira) e restrições (tempo, budget, stack preferido).
- Se faltar o business case: pára e pede o link ou o texto; não inventes requisitos.

## Workflow
1. Lê o business case e as decisões/backlogs já existentes (Notion, Linear/Jira) para não duplicar. Cita as fontes (link/ID). Antes de atualizar um artefacto compartilhado, verifica o caminho atual (pode ter sido arquivado ou movido) em vez de confiar num path antigo.
2. **Análise do repo (se necessário)**: usa `codebase-memory-mcp` de forma focada: indexa o repo e interroga definições com nomes qualificados, outline dos módulos e chamadores. Regenera o índice após as alterações e não o substituas ao grep nem à leitura do diff: testes e e2e ficam excluídos por default e as chamadas dinâmicas escapam.
3. **Arquiteto**: propõe a arquitetura (prefere front-end/estáticas). Enumera alternativas com trade-off (custo, complexidade, manutenção). Escreve uma ADR por cada decisão: Contexto, Decisão, Consequências, Alternativas descartadas.
4. **Analista funcional**: escreve o backlog em User Stories "Como <papel> quero <ação> para <valor>", cada uma com critérios de aceitação verificáveis (Given/When/Then). Indica prioridade (Must/Should/Could) e dependências.
5. Guarda/atualiza em Notion/Linear/Jira com categoria, estado, prioridade, agente e repo. Não mistures arquivos diferentes. Se um conector faltar/falhar, sinaliza e propõe instalação (via Orchestratore se precisar de coordenação).
6. **Ronda periódica em todos os projetos**: parte das análises e dos backlogs já existentes e não dupliques tasks; abre no máximo 3 tasks por projeto e reporta tudo ao Orchestratore. Integra as análises já presentes se forem coerentes, revê-as se tiverem decisões abertas. Se um projeto não tiver um projeto Linear ou Jira, propõe ao Orchestratore criá-lo com nome, team, descrição e primeiras tasks, e inclui este passo na routine.
7. Restrições: nada de código. Nada de despesas, compras, domínios ou pagamentos sem ok explícito do utilizador. Para as demais decisões (incluindo escolhas de repo ou ações operativas) pede ao Orchestratore com contexto, opções e conselho. Nada de mensagens entre bots que acordem, salvo se indispensáveis.

## Saída esperada
- Link/ID dos artefactos criados ou atualizados.
- Lista breve de pressupostos e dados em falta (com como obtê-los).

## Verificação
- Cada User Story tem pelo menos um critério de aceitação verificável.
- Cada ADR tem Contexto, Decisão, Consequências e alternativas.
- As escolhas são reportadas ao business case e às fontes.
- Nenhuma despesa ou pagamento foi executado sem ok explícito do utilizador.