name: triage-jira-myp-veloce
description: "Script para el triage rápido de issues de Jira MYP: lee las issues asignadas/no asignadas, genera 1 comentario por bot, actualiza estado/assignee si la herramienta lo permite. Reutiliza la lógica ya escrita en los outbox de la rutina \"Triage issue Jira e KDP\" (23/12 07:00)."
version: 1

## Procedimiento

1. **Ejecuta la rutina** a las 07:00 Europe/Rome (o manualmente: `openbot.run_routine triage-jira-myp-veloce`).
2. **Lee las issues de Jira** asignadas al bot actual usando el tool Jira disponible en Composio (o vía API si está configurado).
3. **Para cada issue:**
   - Si status = "To Do" y ningún assignee: establece el assignee en el bot actual y añade el comentario "🤖 Automated triage: assegnato a bot corrente per revisione".
   - Si status = "In Progress" desde hace > 48h sin actualizaciones: cambia el estado a "Blocked" y añade el comentario "⚠️ Blocco segnalato: nessun aggiornamento da 48h".
   - Si la issue ya fue triada hoy: salta (check de la fecha del run).
4. **Actualiza estado/assignee** solo si el tool Jira lo permite (permissions check).
5. **Salida**: imprimir 1 línea por issue triada: `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
6. **No modificar** issues cerradas o en Review sin aprobación explícita.

## Restricciones
- Horario fijo: 07:00 Europe/Rome (antes de la rutina de modelos de las 07:40).
- Salida: máximo 1 línea por issue triada.
- Tool: Composio Jira (ISP91) o API key en el Vault.
- Idempotencia: check de la fecha del run actual antes de modificar.
- Ninguna modificación de issues cerradas/en Review sin aprobación de Imerio.

## Verificación
- Run manual: `python triage_jira.es.py` debe imprimir líneas `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
- Run programado: la rutina a las 07:00 Europe/Rome ejecuta automáticamente los pasos 2-5.
- Salida esperada: ejemplo `IME-123 - Stato: Blocked - Assegnato a: BackendBot`.

## Notas
- Reutiliza la lógica ya escrita en los outbox de la rutina "Triage issue Jira e KDP" (23/12 07:00).
- Si el tool Jira no está disponible, señala "Tool Jira non configurato: salta triage".
- Budget tokens: mínimo (1 call API por issue).