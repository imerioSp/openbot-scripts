name: pydantic-schema-prompt
description: "Script para esquemas typed (pydantic) de prompts e records de uso: validação, documentação autogerada, redução de erros de formatação. Integra-se com Mem0 para o tracking de economia de tokens."

version: 1

## Procedimento

1. **Executa a rotina** às 18:45 Europe/Rome (ou manualmente: `openbot.run_routine pydantic-schema-prompt`).
2. **O script gera/atualiza** os esquemas typed para todos os prompts dos agentes (system + user template com {{input}}).
3. **Para cada prompt:**
   - Validação: verificação de que `{{input}}` esteja presente
   - Estimativa aproximada de tokens (1 token ≈ 4 caracteres em italiano)
   - Tags automáticos conforme o conteúdo (italiano, conciso, wcag, etc.)
4. **Salvamento:** todos os esquemas são salvos em `shared/openbot-scripts/pydantic-ai/prompt_schema.json`.
5. **Saída:** imprimir 1 linha com o número de prompts processados e 1 linha com eventuais erros de validação.
6. **Integração Mem0:** os novos esquemas são registrados no Mem0 com `add_memory({text: "Schema prompt nuovo: ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Restrições
- Horário fixo: 18:45 Europe/Rome (antes da rotina de modelos das 19:00).
- Cada prompt deve ter `{{input}}` no template user (obrigatório).
- Os tags são sugeridos automaticamente mas modificáveis pelo usuário.
- Custo: 1 call API por prompt (mínimo), batch mode disponível para >5 prompts.
- Formato de saída JSON rigoroso: nenhum campo opcional omitido sem motivo.

## Verificação
- Run manual: `python schemas.pt.py` deve imprimir "Prompt salvati: N" e "Usage record valid: True/False".
- Run agendado: a rotina às 18:45 Europe/Rome executa automaticamente os passos 2-5.
- Saída esperada: exemplo `Prompt processati: 8, Errori: 0` seguido do caminho do arquivo JSON.

## Notas
- Inspiração de `pydantic/pydantic-ai`: validação de dados type-safe para workflows LLM.
- Integra-se com a rotina "Verificação semanal do uso do Mem0" para rastrear os esquemas atualizados.
- Compatível com todos os agentes: os esquemas são compartilhados via Mem0.
- Reutilizável: os mesmos esquemas podem ser usados para gerar documentação automática.