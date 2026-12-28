name: monitoraggio-consumi-token-giornaliero
description: "Script para o monitoramento diário do consumo de tokens: executa a rotina de resumo às 21:00 Europe/Rome, grava o output no Mem0 com budget tracking, output curto para Telegram. Reutiliza os dados já em memória (orçamento 50K add/mês, ~23% usado)."
version: 1

## Procedimento

1. **Executa a rotina** às 21:00 Europe/Rome (ou manualmente: `openbot.run_routine monitoraggio-consumi-token-giornaliero`).
2. **Interroga o openbot.db** (tabela agent_usage_records) para o dia anterior 00:00-24:00.
3. **Calcula totais**: input, output, costo_usd, costo_eur por bot e modelo.
4. **Grava no Mem0** com `add_memory({text: "Riassunto token GiornoX: totale N token, M bot, costo $0.00 EUR 0.00", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.
5. **Output curto**: imprimir apenas 2-3 linhas essenciais (total de tokens, custo, eventuais excessos).
6. **Não inventes dados**: se o openbot.db estiver vazio, assinala «Nessun dato disponibile per oggi».

## Restrições
- Horário fixo: 21:00 Europe/Rome (depois do run das 00:25, os dados do dia anterior estão escritos).
- Orçamento mensal Mem0: 50K add/mês ~23% usado (não exceder).
- Output: máximo 3 linhas, nenhuma tabela complexa.
- Chaves/segredos nunca no chat: usar Vault ou variáveis de ambiente (.env).
- Idempotência: se já executado hoje, não repetir (verificar a data do run anterior).

## Verificação
- Execução manual: `python monitoraggio_token.pt.py` deve imprimir 2-3 linhas essenciais.
- Execução agendada: a rotina às 21:00 Europe/Rome executa automaticamente os passos 2-5.
- Output esperado: `Totale token: ~XXX (input+output). Costo: $0.00 EUR 0.00. Giorno: YYYY-MM-DD.`