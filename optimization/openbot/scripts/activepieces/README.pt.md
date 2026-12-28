name: activepieces-ottimizza-flussi
description: "Script Activepieces: alternativa leve ao Composio, reduz overhead e consumo de tokens para operações de automação, com ~75% menos de apps em relação ao Composio."

version: 1

## Procedimento

1. **Executa a rotina** às 19:00 Europe/Rome (ou manualmente: `openbot.run_routine activepieces-ottimizza-flussi`).
2. **O script lista** as automações ativas e verifica a sobreposição com outros serviços (ex. Buffer vs Metricool).
3. **Para cada automação:**
   - Verifica se existe uma sobreposição com outros serviços de planeamento de redes sociais
   - Se sim, propõe manter um ou outro conforme as funcionalidades
   - Atualiza o estado em `.last-activepieces-YYYY-MM-DD` na pasta do agente.
4. **Output:** imprimir 1 linha com o número de automações revistas e 1 linha com eventuais reduções recomendadas.
5. **Integração Mem0:** automações revistas registadas para tracking (orçamento 50K add/mês).

## Restrições
- Horário fixo: 19:00 Europe/Rome (depois da rotina de modelos das 19:10).
- Output: máximo 2 linhas (número de automações + síntese).
- Manter apenas um serviço de planeamento para evitar sobreposições (Buffer e Metricool sobrepõem-se).
- Nenhuma alteração em automações em execução sem aprovação.

## Verificação
- Execução manual: `python activepieces.pt.py` deve imprimir o número de automações revistas.
- Execução agendada: a rotina às 19:00 Europe/Rome executa automaticamente os passos 2-4.
- Output esperado: exemplo `Automazioni revisionate: 5` seguido de eventuais recomendações.

## Notas
- Inspiração de `activepieces/activepieces`: alternativa leve ao Composio.
- Integra-se com a rotina «Verifica settimanale usage Mem0» para rastrear as economias acumuladas.
- Reduz o consumo de tokens evitando sobreposições de serviço (estimativa: 10-15% menos chamadas redundantes).
- Compatível com todos os agentes: as configurações são partilhadas via Mem0.