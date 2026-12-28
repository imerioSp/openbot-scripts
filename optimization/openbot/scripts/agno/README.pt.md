name: agno-memory-integrazione
description: "Script agno para integração de memória persistente: gereencia a persistência de memória cross-turn e o registo do esquema de prompt no Mem0, reduzindo perdas de contexto entre turnos."

version: 1

## Procedimento

1. **Executa a rotina** às 18:30 Europe/Rome (ou manualmente: `openbot.run_routine agno-memory-integrazione`).
2. **O script carrega** as memórias ativas do Mem0 e verifica a coerência cross-turn.
3. **Para cada memória:**
   - Verifica se `user_id` e `agent_id` estão presentes e coerentes
   - Estima os tokens aproximados (1 token ≈ 4 caracteres em italiano)
   - Etiquetas automáticas consoante o conteúdo (italiano, conciso, wcag, etc.)
4. **Gravação:** todos os esquemas gravados em `shared/openbot-scripts/agno/prompt_schema.json`.
5. **Output:** imprimir 1 linha com o número de memórias processadas e 1 linha com eventuais erros de validação.
6. **Integração Mem0:** novas memórias registadas com `add_memory({text: "Memoria agno ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Restrições
- Horário fixo: 18:30 Europe/Rome (antes da rotina de modelos das 19:00).
- Cada memória deve ter `user_id` e `agent_id` obrigatórios.
- As etiquetas são sugeridas automaticamente, mas modificáveis pelo utilizador.
- Custo: 1 chamada API por memória (mínimo), modo batch disponível para >5 memórias.
- Formato de output JSON estrito: nenhum campo opcional omitido sem motivo.

## Verificação
- Execução manual: `python agno-memory.pt.py` deve imprimir «Memorie processate: N» e «Valid: True/False».
- Execução agendada: a rotina às 18:30 Europe/Rome executa automaticamente os passos 2-5.
- Output esperado: exemplo `Memorie processate: 12, Errori: 0` seguido do caminho do ficheiro JSON.

## Notas
- Inspiração de `agno/agno-memory`: memória persistente para agentes.
- Integra-se com a rotina «Verifica settimanale usage Mem0» para rastrear as memórias atualizadas.
- Reduz o consumo de tokens evitando perdas de contexto entre turnos (estimativa: 15-20% menos redundâncias).
- Compatível com todos os agentes: as memórias são partilhadas via Mem0.
- Reutilizável: os mesmos esquemas podem ser usados para gerar documentação automática.