name: hermes-extraction-patterns
description: "Script hermes para skills/triggers/output de extração de padrões: extrai padrões recorrentes de prompts/instruções de agentes, reduz repetições e melhora a qualidade do output."

version: 1

## Procedimento

1. **Executa a rotina** às 18:45 Europe/Rome (ou manualmente: `openbot.run_routine hermes-extraction-patterns`).
2. **O script analisa** os prompts e as instruções dos agentes para detetar padrões recorrentes.
3. **Para cada prompt/instrução:**
   - Identifica padrões estruturais (formato, tom, estrutura solicitada)
   - Remove repetições não essenciais
   - Sugere otimizações para reduzir tokens mantendo a qualidade
4. **Gravação:** padrões extraídos gravados em `shared/openbot-scripts/hermes/extracted-patterns.json`.
5. **Output:** imprimir 1 linha com o número de padrões extraídos e 1 linha com eventuais sugestões de otimização.
6. **Integração Mem0:** padrões extraídos registados para tracking (orçamento 50K add/mês).

## Restrições
- Horário fixo: 18:45 Europe/Rome (antes da rotina de modelos das 19:00).
- Cada padrão deve ter uma etiqueta identificadora única.
- As otimizações são sugeridas mas não impostas: a decisão final cabe ao utilizador.
- Custo: 1 chamada API por batch de prompts (mínimo), modo batch disponível para >10 prompts.
- Formato de output JSON: label, description, token_risparmio_stimato.

## Verificação
- Execução manual: `python skills-patterns.pt.py` deve imprimir «Pattern estratti: N» e «Suggerimenti: M».
- Execução agendada: a rotina às 18:45 Europe/Rome executa automaticamente os passos 2-5.
- Output esperado: exemplo `Pattern estratti: 8, Suggerimenti: 3` seguido do caminho do ficheiro JSON.

## Notas
- Inspiração de `hermes/skills-patterns`: extração de padrões para agentes italianos.
- Integra-se com a rotina «Verifica settimanale usage Mem0» para rastrear os extraídos.
- Reduz o consumo de tokens removendo repetições desnecessárias (estimativa: 10-15% menos para prompts longos).
- Compatível com todos os agentes: os padrões são configuráveis para cada agente.
- Reutilizável: os mesmos padrões podem ser aplicados a prompts semelhantes no futuro.