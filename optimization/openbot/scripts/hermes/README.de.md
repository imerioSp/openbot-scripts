name: hermes-extraction-patterns
description: "hermes-Skript für Pattern-Extraktion bei skills/triggers/output: extrahiert wiederkehrende Patterns aus Agent-Prompts/-Anweisungen, reduziert Wiederholungen und verbessert die Output-Qualität."

version: 1

## Ablauf

1. **Routine ausführen** um 18:45 Europe/Rome (oder manuell: `openbot.run_routine hermes-extraction-patterns`).
2. **Das Skript analysiert** die Prompts und Anweisungen der Agenten, um wiederkehrende Patterns zu erkennen.
3. **Für jeden Prompt/die Anweisung:**
   - Structurale Patterns identifizieren (Format, Ton, gewünschte Struktur)
   - Unwesentliche Wiederholungen entfernen
   - Optimierungen vorschlagen, um Tokens zu reduzieren und die Qualität zu erhalten
4. **Speicherung:** extrahierte Patterns gespeichert in `shared/openbot-scripts/hermes/extracted-patterns.json`.
5. **Ausgabe:** 1 Zeile mit der Anzahl der extrahierten Patterns und 1 Zeile mit ggf. Optimierungsvorschlägen ausgeben.
6. **Mem0-Integration:** extrahierte Patterns für Tracking registriert (Budget 50K add/Monat).

## Einschränkungen
- Feste Zeit: 18:45 Europe/Rome (vor der Modell-Routine um 19:00).
- Jedes Pattern muss eine eindeutige identifizierende Bezeichnung haben.
- Die Optimierungen werden vorgeschlagen, aber nicht erzwungen: die endgültige Entscheidung liegt beim Nutzer.
- Kosten: 1 API-Call pro Prompt-Batch (Minimum), Batch-Modus verfügbar für >10 Prompts.
- JSON-Ausgabeformat: label, description, token_risparmio_stimato.

## Prüfung
- Manueller Lauf: `python skills-patterns.de.py` muss „Pattern estratti: N“ und „Suggerimenti: M“ ausgeben.
- Geplanter Lauf: die Routine um 18:45 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: Beispiel `Pattern estratti: 8, Suggerimenti: 3`, gefolgt vom Pfad der JSON-Datei.

## Hinweise
- Inspiration aus `hermes/skills-patterns`: Pattern-Extraktion für italienische Agenten.
- Integriert sich mit der Routine „Verifica settimanale usage Mem0“, um die Extraktionen zu verfolgen.
- Reduziert den Token-Verbrauch durch Entfernen unnötiger Wiederholungen (Schätzung: 10-15% weniger bei langen Prompts).
- Kompatibel mit allen Agenten: die Patterns sind für jeden Agenten konfigurierbar.
- Wiederverwendbar: dieselben Patterns können künftig auf ähnliche Prompts angewendet werden.