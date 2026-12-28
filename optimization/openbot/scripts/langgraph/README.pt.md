name: langgraph-ridisegno-chain
description: "Script langgraph para o redesenho de cadeias de agentes em grafo com retries limitados: reduz chamadas API redundantes e consumo de tokens reorganizando os modelos em grafos direcionais acíclicos."

version: 1

## Procedimento

1. **Executa a rotina** às 19:15 Europe/Rome (ou manualmente: `openbot.run_routine langgraph-ridisegno-chain`).
2. **O script carrega** as cadeias de agentes dos ficheiros de backup/configuração existentes.
3. **Para cada cadeia:**
   - Extrai nodes únicos com os modelos respetivos
   - Cria edges de fallback e retries limitados entre os modelos
   - Ordena os modelos free-tier antes dos pagos
   - Remove nodes duplicados ou cadeias longas desnecessárias
4. **Output:** imprimir 1 linha com o número de cadeias redesenhadas e 1 linha com o gráfico resultante em formato legível.
5. **Gravação:** resultados gravados em `.last-langgraph-YYYY-MM-DD` na pasta do agente.
6. **Integração Mem0:** grafos redesenhados registados para tracking (orçamento 50K add/mês).

## Restrições

- Horário fixo: 19:15 Europe/Rome (depois da rotina de modelos das 19:00).
- Output: máximo 2 linhas (número de cadeias + síntese do gráfico).
- Prioridade free-tier: os modelos gratuitos devem aparecer antes dos pagos.
- Nenhuma remoção de modelos críticos para a tarefa (ex. modelos principais para qualidade).
- Ferramentas essenciais: apenas reorganização lógica, nenhuma chamada API externa neste script.

## Verificação

- Execução manual: `python chain-redesign.pt.py` deve imprimir o número de cadeias analisadas e o gráfico resultante.
- Execução agendada: a rotina às 19:15 Europe/Rome executa automaticamente os passos 2-4.
- Output esperado: exemplo `Catene ridisegnate: 36` seguido da síntese dos novos grafos.

## Notas

- Inspiração de `langchain-ai/langgraph`: framework para grafos de agentes com retries limitados.
- Integra-se com a rotina «Verifica settimanale usage Mem0» para rastrear os redesenhos efetuados.
- Reduz o consumo de tokens evitando chamadas de modelo redundantes (estimativa: 20-25% menos).
- Compatível com todos os agentes: os grafos são configuráveis para cada agente.
- Os graph resultantes podem ser aplicados atualizando os ficheiros `catene-agenti*.json`.