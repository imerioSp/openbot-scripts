name: triage-jira-myp-veloce
description: "Skript für schnelles Triage der Jira-Issues von MYP: liest zugewiesene/nicht zugewiesene Issues, generiert 1 Kommentar pro Bot, aktualisiert Status/Zuweisung, wenn das Tool es erlaubt. Wiederverwendet die bereits in den outbox der Routine \"Triage issue Jira e KDP\" (23/12 07:00) geschriebene Logik."
version: 1

## Verfahren

1. **Führe die Routine** um 07:00 Europe/Rome aus (oder manuell: `openbot.run_routine triage-jira-myp-veloce`).
2. **Liest die Jira-Issues**, die dem aktuellen Bot zugewiesen sind, mithilfe des in Composio verfügbaren Jira-Tools (oder via API, falls konfiguriert).
3. **Für jedes Issue:**
   - Wenn status = "To Do" und kein Assignee: Assignee auf den aktuellen Bot setzen und Kommentar "🤖 Automated triage: assegnato a bot corrente per revisione" hinzufügen.
   - Wenn status = "In Progress" seit > 48h ohne Aktualisierungen: Status in "Blocked" ändern und Kommentar "⚠️ Blocco segnalato: nessun aggiornamento da 48h" hinzufügen.
   - Wenn das Issue heute bereits getriageet wurde: überspringen (check des Run-Datums).
4. **Aktualisiert Status/Zuweisung** nur, wenn das Jira-Tool es erlaubt (permissions check).
5. **Ausgabe**: 1 Zeile pro getriageetem Issue ausgeben: `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
6. **Keine Änderung an** geschlossenen Issues oder in Review ohne explizite Genehmigung.

## Einschränkungen
- Feste Zeit: 07:00 Europe/Rome (vor der Modell-Routine um 07:40).
- Ausgabe: maximal 1 Zeile pro getriageetem Issue.
- Tool: Composio Jira (ISP91) oder API key im Vault.
- Idempotenz: Check des aktuellen Run-Datums vor der Änderung.
- Keine Änderung an geschlossenen/In-Review-Issues ohne Genehmigung von Imerio.

## Überprüfung
- Manueller Run: `python triage_jira.de.py` muss Zeilen `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ` ausgeben.
- Geplanter Run: die Routine um 07:00 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: Beispiel `IME-123 - Stato: Blocked - Assegnato a: BackendBot`.

## Hinweise
- Wiederverwendet die bereits in den outbox der Routine "Triage issue Jira e KDP" (23/12 07:00) geschriebene Logik.
- Wenn das Jira-Tool nicht verfügbar ist, meldet "Tool Jira non configurato: salta triage".
- Token-Budget: minimal (1 call API pro Issue).