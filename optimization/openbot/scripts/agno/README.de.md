name: agno-memory-integrazione
description: "agno-Skript für die Integration dauerhafter Gedächtnisse: verwaltet die cross-turn Memory-Persistenz und die Registrierung von Prompt-Schemas in Mem0 und reduziert Kontextverluste zwischen Turns."

version: 1

## Ablauf

1. **Routine ausführen** um 18:30 Europe/Rome (oder manuell: `openbot.run_routine agno-memory-integrazione`).
2. **Das Skript lädt** die aktiven Memories aus Mem0 und prüft die cross-turn-Kohärenz.
3. **Für jede Memory:**
   - Prüfen, dass `user_id` und `agent_id` vorhanden und kohärent sind
   - Ungefähre Token-Schätzung (1 Token ≈ 4 Zeichen Italienisch)
   - Automatische Tags je nach Inhalt (italienisch, prägnant, wcag usw.)
4. **Speicherung:** alle Schemas gespeichert in `shared/openbot-scripts/agno/prompt_schema.json`.
5. **Ausgabe:** 1 Zeile mit der Anzahl der verarbeiteten Memories und 1 Zeile mit ggf. Validierungsfehlern ausgeben.
6. **Mem0-Integration:** neue Memories registriert mit `add_memory({text: "Memoria agno ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Einschränkungen
- Feste Zeit: 18:30 Europe/Rome (vor der Modell-Routine um 19:00).
- Jede Memory muss obligatorisch `user_id` und `agent_id` haben.
- Die Tags werden automatisch vorgeschlagen, sind aber vom Nutzer änderbar.
- Kosten: 1 API-Call pro Memory (Minimum), Batch-Modus verfügbar für >5 Memories.
- Strennes JSON-Ausgabeformat: kein optionales Feld ohne Grund weggelassen.

## Prüfung
- Manueller Lauf: `python agno-memory.de.py` muss „Memorie processate: N“ und „Valid: True/False“ ausgeben.
- Geplanter Lauf: die Routine um 18:30 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: Beispiel `Memorie processate: 12, Errori: 0`, gefolgt vom Pfad der JSON-Datei.

## Hinweise
- Inspiration aus `agno/agno-memory`: dauerhafter Speicher für Agenten.
- Integriert sich mit der Routine „Verifica settimanale usage Mem0“, um die aktualisierten Memories zu verfolgen.
- Reduziert den Token-Verbrauch durch Vermeidung von Kontextverlusten zwischen Turns (Schätzung: 15-20% weniger Redundanzen).
- Kompatibel mit allen Agenten: die Memories werden über Mem0 geteilt.
- Wiederverwendbar: dieselben Schemas können zur Generierung automatischer Dokumentation verwendet werden.