name: pydantic-schema-prompt
description: "Skript für typed-Schemata (pydantic) von Prompts und Usage-Records: Validierung, auto-generierte Dokumentation, Reduzierung von Formatierungsfehlern. Integriert sich mit Mem0 für das Token-Ersparnis-Tracking."

version: 1

## Verfahren

1. **Führe die Routine** um 18:45 Europe/Rome aus (oder manuell: `openbot.run_routine pydantic-schema-prompt`).
2. **Das Skript generiert/aktualisiert** die typed-Schemata für alle Prompts der Agenten (system + user template mit {{input}}).
3. **Für jeden Prompt:**
   - Validierung: Prüfung, dass `{{input}}` vorhanden ist
   - Ungefähre Token-Schätzung (1 token ≈ 4 Zeichen Italienisch)
   - Automatische Tags je nach Inhalt (italienisch, prägnant, wcag, usw.)
4. **Speicherung:** alle Schemata werden in `shared/openbot-scripts/pydantic-ai/prompt_schema.json` gespeichert.
5. **Ausgabe:** 1 Zeile mit der Anzahl verarbeiteter Prompts und 1 Zeile mit ggf. Validierungsfehlern ausgeben.
6. **Mem0-Integration:** die neuen Schemata werden in Mem0 mit `add_memory({text: "Schema prompt nuovo: ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})` registriert.

## Einschränkungen
- Feste Zeit: 18:45 Europe/Rome (vor der Modell-Routine um 19:00).
- Jeder Prompt muss `{{input}}` im user template haben (obligatorisch).
- Die Tags werden automatisch vorgeschlagen, sind aber vom Benutzer änderbar.
- Kosten: 1 call API pro Prompt (Minimum), batch mode verfügbar für >5 Prompts.
- Strenge JSON-Ausgabeformate: kein optionales Feld ohne Grund omitted.

## Überprüfung
- Manueller Run: `python schemas.de.py` muss "Prompt salvati: N" und "Usage record valid: True/False" ausgeben.
- Geplanter Run: die Routine um 18:45 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: Beispiel `Prompt processati: 8, Errori: 0` gefolgt vom Pfad der JSON-Datei.

## Hinweise
- Inspiration aus `pydantic/pydantic-ai`: type-safe Datenvalidierung für LLM-Workflows.
- Integriert sich mit der Routine "Wöchentliche Mem0 usage-Überprüfung", um die aktualisierten Schemata zu verfolgen.
- Kompatibel mit allen Agenten: die Schemata werden über Mem0 geteilt.
- Wiederverwendbar: dieselben Schemata können zur Generierung automatischer Dokumentation verwendet werden.