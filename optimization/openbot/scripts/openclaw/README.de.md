name: openclaw-route-messages
description: "Skript für das Routing von Chat-Nachrichten-Intents: erkennt die Intent und leitet sie an den appropriate Handler weiter, reduziert falsche API-Aufrufe und Token-Verbrauch."

version: 1

## Verfahren

1. **Führe die Routine** um 19:00 Europe/Rome aus (oder manuell: `openbot.run_routine openclaw-route-messages`).
2. **Das Skript analysiert** die eingehende Nachricht mithilfe eines Keyword-Mappings für 5 Haupt-Intents:
   - `token_analysis`: Verbrauchsreports, Kosten, Modelle
   - `triage_jira`: Jira-Issues, Zuweisungen, Workflow
   - `prompt_optimization`: Prompts, Tokens, Kompression
   - `qa_test`: Tests, Screenshots, Überprüfungen
   - `social_post`: Social-Publikationen, Posts
3. **Für jede Nachricht:**
   - Die Intent wird mit einem Keyword-Score erkannt
   - Sie wird an den designated Handler weitergeleitet (z. B. OptimizerBot für Tokens, BackendBot für Jira)
   - Ausgabe: 1 JSON-Zeile mit intent, handler, action
4. **Speicherung:** die Ergebnisse werden in `.last-openclaw-YYYY-MM-DD` im Agenten-Ordner gespeichert.
5. **Mem0-Integration:** erkannte Intents werden zum Tracking registriert (Budget 50K add/Monat).

## Einschränkungen
- Feste Zeit: 19:00 Europe/Rome (nach der Modell-Routine um 19:10).
- Ausgabe: 1 JSON-Zeile pro verarbeiteter Nachricht.
- Keyword-Mapping: 5 Haupt-Intents + Default.
- Keine Änderung an geschlossenen Messages oder in review ohne Genehmigung.
- Essentielle Tools: nur Keyword-Erkennung, kein externer API-Aufruf in diesem Skript.

## Überprüfung
- Manueller Run: `python openclaw.de.py` muss eine JSON-Ausgabe für jede Beispielnachricht ausgeben.
- Geplanter Run: die Routine um 19:00 Europe/Rome führt die Schritte 2-4 automatisch aus.
- Erwartete Ausgabe: Beispiel `{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}`.

## Hinweise
- Inspiration aus `openclaw/openclaw`: leichtgewichtiges Routing für Chat-Nachrichten.
- Integriert sich mit der Routine "Wöchentliche Mem0 usage-Überprüfung", um die durchgeführten Routings zu verfolgen.
- Reduziert den Token-Verbrauch durch Vermeidung falscher Handler (Schätzung: 15-20% weniger fehlerhafte Aufrufe).
- Kompatibel mit allen Agenten: die Handler sind für jeden Agenten konfigurierbar.