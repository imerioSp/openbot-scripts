name: n8n-workflow-ottimizzazione
description: "Script n8n para otimização de workflow: reduz nodes redundantes e consumo de tokens nas cadeias de automação, com dry-run mode para testar as mudanças antes de aplicá-las."

version: 1

## Procedimento

1. **Executa a rotina** às 19:10 Europe/Rome (ou manualmente: `openbot.run_routine n8n-workflow-ottimizzazione`).
2. **O script carrega** os workflows n8n da pasta `n8n/` e analisa a estrutura dos nodes.
3. **Para cada workflow:**
   - Identifica nodes duplicados ou redundantes (mesmas funções, saídas idênticas)
   - Verifica caminhos de fallback desnecessários
   - Sugere agrupamentos de nodes correlacionados
4. **Saída em dry-run:** imprime a mudança proposta sem aplicá-la (usa a flag `--dry-run`).
5. **Saída final:** imprimir 1 linha com o número de nodes analisados e 1 linha com o número de nodes sugeridos para remoção/agrupamento.
6. **Integração Mem0:** workflows otimizados registrados para tracking (budget 50K add/mês).

## Restrições
- Horário fixo: 19:10 Europe/Rome (após a rotina de modelos das 19:00, antes da langgraph 19:15).
- Saída: máximo 2 linhas (número de nodes analisados + sugeridos).
- Modo dry-run obrigatório para a primeira execução: verificar as mudanças antes de aplicá-las.
- Nenhuma remoção de nodes críticos para a tarefa (ex. nodes de trigger ou finais).
- Ferramentas essenciais: apenas reorganização lógica, nenhuma chamada API externa neste script.

## Verificação
- Run manual: `python3 n8n/token-report-workflow.json` (ou script equivalente) deve imprimir a análise de nodes.
- Run agendado: a rotina às 19:10 Europe/Rome executa automaticamente os passos 2-5.
- Saída esperada: exemplo `Nodes analisados: 24, Sugeridos para remoção: 6, Sugeridos para agrupamento: 4`.

## Notas
- Inspiração de `n8n/token-report-workflow.json`: workflow para reports de tokens e automações.
- Integra-se com a rotina "Verificação semanal do uso do Mem0" para rastrear as otimizações.
- Reduz o consumo de tokens evitando nodes redundantes (estimativa: 15-20% a menos de chamadas erradas).
- Compatível com todos os agentes: os workflows são configuráveis para cada agente.
- Sempre usar `--dry-run` no primeiro run para verificar as mudanças propostas.

## Avisos
- Os arquivos JSON n8n contêm configurações complexas: fazer backup antes de mudanças automáticas.
- As mudanças propostas pelo script devem ser verificadas manualmente antes de serem aplicadas ao workflow ativo.
- Em caso de dúvida, conservar a configuração original e solicitar revisão ao @Orchestratore.