name: openclaw-route-messages
description: "Script para roteamento de intenções de mensagens de chat: detecta a intenção e redireciona ao handler adequado, reduzindo chamadas API erradas e consumo de tokens."

version: 1

## Procedimento

1. **Executa a rotina** às 19:00 Europe/Rome (ou manualmente: `openbot.run_routine openclaw-route-messages`).
2. **O script analisa** a mensagem recebida usando um mapping de palavras-chave para 5 intenções principais:
   - `token_analysis`: reports de consumo, custos, modelos
   - `triage_jira`: issues do Jira, atribuições, workflow
   - `prompt_optimization`: prompts, tokens, compressão
   - `qa_test`: testes, screenshots, verificações
   - `social_post`: publicações sociais, posts
3. **Para cada mensagem:**
   - A intenção é detectada com pontuação de palavras-chave
   - É redirecionada ao handler designado (ex. OptimizerBot para tokens, BackendBot para Jira)
   - Saída: 1 linha JSON com intent, handler, action
4. **Salvamento:** os resultados são salvos em `.last-openclaw-YYYY-MM-DD` na pasta do agente.
5. **Integração Mem0:** as intenções detectadas são registradas para tracking (budget 50K add/mês).

## Restrições
- Horário fixo: 19:00 Europe/Rome (após a rotina de modelos das 19:10).
- Saída: 1 linha JSON por mensagem processada.
- Mapping de palavras-chave: 5 intenções principais + default.
- Nenhuma modificação em mensagens fechadas ou em review sem aprovação.
- Ferramentas essenciais: apenas detecção de palavras-chave, nenhuma chamada API externa neste script.

## Verificação
- Run manual: `python openclaw.pt.py` deve imprimir uma saída JSON para cada mensagem de exemplo.
- Run agendado: a rotina às 19:00 Europe/Rome executa automaticamente os passos 2-4.
- Saída esperada: exemplo `{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}`.

## Notas
- Inspiração de `openclaw/openclaw`: routing leve para mensagens de chat.
- Integra-se com a rotina "Verificação semanal do uso do Mem0" para rastrear os routings realizados.
- Reduz o consumo de tokens evitando handlers errados (estimativa: 15-20% a menos de chamadas erradas).
- Compatível com todos os agentes: os handlers são configuráveis para cada agente.