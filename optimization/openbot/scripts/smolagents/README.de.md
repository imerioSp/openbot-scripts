name: smolagents-ottimizza-prompt
description: "Skript zur Prompt-Optimierung mit einem essentiellen Toolset (smolagents): reduziert Tokens und Kosten bei Erhalt der Qualität. Wiederverwendet die Kompressionslogik von hermes-agent."

version: 1

## Verfahren

1. **Führe die Routine** um 18:30 Europe/Rome aus (oder manuell: `openbot.run_routine smolagents-ottimizza-prompt`).
2. **Gib den Prompt** zum Optimieren ein (oder übergib eine .prompt-Datei als Argument).
3. **Das Skript entfernt:**
   - Doppelte Zeilen und übermäßige Platzhalter
   - Nicht essenzielle Anweisungen
   - Reduziert auf 1-2 repräsentative Beispiele statt vieler
4. **Setzt ein maximales Token-Limit** (Default 2000, einstellbar).
5. **Ausgabe:** 1 Zeile mit dem optimierten Prompt und 1 Zeile mit der Token-Ersparnis ausgeben.
6. **Speichert** die optimierte Version in `.last-smolagents-YYYY-MM-DD` im Ordner des Agenten.

## Einschränkungen
- Feste Zeit: 18:30 Europe/Rome (vor der Modell-Routine um 19:00).
- Ausgabe: maximal 2 Zeilen (optimierter Prompt + Meta).
- Erwartete Token-Reduktion: mindestens 10%, Ziel 30% für lange Prompts.
- Keine Entfernung kritischer Anweisungen für die Aufgabe (z. B. WCAG-Regeln, geforderte Formate).
- Nur essenzielle Tools: db_query, token_count, format_output.

## Überprüfung
- Manueller Run: `python smolagents.de.py` muss den optimierten Prompt und die Token-Ersparnis ausgeben.
- Geplanter Run: die Routine um 18:30 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: Beispiel `Risparmio: 150 token (25% riduzione)` gefolgt vom komprimierten Prompt.

## Hinweise
- Inspiration aus `huggingface/smolagents`: leichtgewichtiges Framework für Agenten mit minimalen Tools.
- Integriert sich mit der Routine "Wöchentliche Mem0 usage-Überprüfung", um die angesammelten Ersparnisse zu verfolgen.
- Kompatibel mit allen Agenten: die Ersparnis sammelt sich auf Mem0 an.