name: triage-jira-myp-veloce
description: "Script para o triage rápido de issues do Jira MYP: lê as issues atribuídas/não atribuídas, gera 1 comentário por bot, atualiza status/assignee se a ferramenta permitir. Reutiliza a lógica já escrita nos outbox da rotina \"Triage issue Jira e KDP\" (23/12 07:00)."
version: 1

## Procedimento

1. **Executa a rotina** às 07:00 Europe/Rome (ou manualmente: `openbot.run_routine triage-jira-myp-veloce`).
2. **Lê as issues do Jira** atribuídas ao bot atual usando o tool Jira disponível no Composio (ou via API se configurado).
3. **Para cada issue:**
   - Se status = "To Do" e nenhum assignee: define o assignee como o bot atual e adiciona o comentário "🤖 Automated triage: assegnato a bot corrente per revisione".
   - Se status = "In Progress" há > 48h sem atualizações: muda o status para "Blocked" e adiciona o comentário "⚠️ Blocco segnalato: nessun aggiornamento da 48h".
   - Se a issue já foi triada hoje: pula (check da data do run).
4. **Atualiza status/assignee** somente se o tool Jira permitir (permissions check).
5. **Saída**: imprimir 1 linha por issue triada: `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
6. **Não modificar** issues fechadas ou em Review sem aprovação explícita.

## Restrições
- Horário fixo: 07:00 Europe/Rome (antes da rotina de modelos das 07:40).
- Saída: máximo 1 linha por issue triada.
- Tool: Composio Jira (ISP91) ou API key no Vault.
- Idempotência: check da data do run atual antes de modificar.
- Nenhuma modificação em issues fechadas/In Review sem aprovação do Imerio.

## Verificação
- Run manual: `python triage_jira.pt.py` deve imprimir linhas `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
- Run agendado: a rotina às 07:00 Europe/Rome executa automaticamente os passos 2-5.
- Saída esperada: exemplo `IME-123 - Stato: Blocked - Assegnato a: BackendBot`.

## Notas
- Reutiliza a lógica já escrita nos outbox da rotina "Triage issue Jira e KDP" (23/12 07:00).
- Se o tool Jira não estiver disponível, sinaliza "Tool Jira non configurato: salta triage".
- Budget tokens: mínimo (1 call API por issue).