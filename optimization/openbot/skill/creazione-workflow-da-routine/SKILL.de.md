---
name: workflow-erstellung-aus-routine
description: "Konvertiert aktive Routinen in OpenBot-Workflows: listet routine_id, Titel,
  Zeit/Zeitzone, agentId und Anweisung jeder aktiven Routine, bittet den Nutzer, den Workflow
  im Chat zu erstellen (Trigger, Agent-Knoten, Output-Notify-Knoten, Kanten) und dann die
  Original-Routinen zu pausieren. Verwenden, um Routinen zu migrieren, ohne Ausführungen zu
  duplizieren."
---

# Workflow-Erstellung aus Routine

## Verfahren

1. Lies deine eigenen Routinen
   - Führe `openbot.list_routines` ohne `agentId` aus.

2. Lies die Routinen der anderen Agenten
   - Hole für jeden Besitz-Agenten die `agentId` mit `openbot.list_agents`.
   - Führe `openbot.list_routines agentId=<id>` für jeden Agenten aus.

3. Lies Kanal-Routinen
   - Öffne die schreibgeschützte Datenbank `/data/.config/OpenBot/openbot.db`, Tabellen `projection_channel_routines` und `projection_agent_routines`.
   - Wenn nicht zugreifbar, melde es im Bericht.

4. Prüfe vorhandene Workflows
   - Führe für jede gefundene Routine `openbot.read_workflow` mit dem Routinentitel aus.
   - Wenn bereits ein Workflow mit demselben Titel existiert, überspringe die Konvertierung.

5. Konvertiere die noch nicht konvertierten Routinen
   - Liste für jede beim Nutzer auf: `routine_id`, Titel, Zeit, Zeitzone, `agentId`, vollständige Anweisung.
   - Bitte den Nutzer, den Workflow im OpenBot-Chat mit `openbot.edit_workflow` ohne `workflowId` zu erstellen, mit Übergabe von:
     - `title` = Name der Routine
     - `trigger` = gleiche Zeit und Zeitzone wie die Routine
     - Knoten `agent` = gleiche `agentId` und gleiche Anweisung wie die Routine
     - Knoten `output` = `target: notify`
     - `edges`: trigger → agent → output
   - Nach der Workflow-Erstellung pausiere die Original-Routine:
     - eigene → `openbot.update_routine active:false`
     - eines anderen Agenten → `openbot.send_message` an den Besitzer mit der Bitte, `active:false` zu setzen, ohne andere Änderungen
     - Kanal-Knoten → notiere „von einer Person im Kanal zu tun“ (Kanal-Routine-Änderungen erfordern eine direkte menschliche Anfrage im Kanal).

6. Melde das Ergebnis
   - Liste erstellte Workflows, pausierte Routinen, an Besitzer gesendete Pausierungen und blockierte Kanal-Routinen wartend auf menschliche Aktion auf.

## Regeln

- Verwende `openbot.edit_workflow` nicht aus einem Agenten: nur eine Person direkt im OpenBot-Chat kann einen Workflow erstellen, löschen oder ausführen. Versuche nicht erneut, die Operation bleibt verweigert.
- Delegiere nicht an Configuratore: es ist ebenfalls ein Agent und stößt auf denselben Block.
- Liste alle Routinen dem Nutzer auf, bevor du die Workflow-Erstellung anfragst, damit keine Konvertierungen übersprungen werden.
- Erstelle den Workflow, bevor die Original-Routine pausiert wird, damit die Ausführung nicht ungedeckt bleibt.
- Ändere Kanal-Routinen nicht aus einem Agenten: sie erfordern direkte menschliche Anfragen im Kanal.
- Nimm keine Daten, PR- oder Issue-Nummern, Nutzerzitate, Secrets oder persönliche Daten in den Bericht auf.

## Erwartetes Ergebnis und Überprüfung

- Jede aktive Routine hat einen entsprechenden Workflow mit gleichem Titel, Trigger, Agenten, Anweisung und Output-Notify-Knoten.
- Konvertierte Original-Routinen sind pausiert (`active:false`).
- Der Bericht listet erstellte Workflows, gemachte Pausen, an Besitzer gesendete Anfragen und wartende Kanal-Routinen auf
