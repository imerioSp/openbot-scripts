name: langgraph-ridisegno-chain
description: "langgraph-Skript für das Neudesign von Agenten-Chains als Graph mit begrenzten Retries: reduziert redundante API-Aufrufe und Token-Verbrauch durch Umstrukturierung der Modelle in gerichtete azyklische Graphen."

version: 1

## Ablauf

1. **Routine ausführen** um 19:15 Europe/Rome (oder manuell: `openbot.run_routine langgraph-ridisegno-chain`).
2. **Das Skript lädt** die Agenten-Chains aus den vorhandenen Backup-/Konfigurationsdateien.
3. **Für jede Chain:**
   - Unique Nodes mit den zugehörigen Modellen extrahieren
   - Fallback-Edges und begrenzte Retries zwischen den Modellen erstellen
   - Free-Tier-Modelle vor den Paid-Modellen sortieren
   - Duplikat-Nodes oder unnötig lange Chains entfernen
4. **Ausgabe:** 1 Zeile mit der Anzahl der neugedesigneten Chains und 1 Zeile mit dem resultierenden Graphen in lesbarem Format ausgeben.
5. **Speicherung:** Ergebnisse gespeichert in `.last-langgraph-YYYY-MM-DD` im Agent-Ordner.
6. **Mem0-Integration:** neugedesignete Graphen für Tracking registriert (Budget 50K add/Monat).

## Einschränkungen

- Feste Zeit: 19:15 Europe/Rome (nach der Modell-Routine um 19:00).
- Ausgabe: maximal 2 Zeilen (Anzahl der Chains + Graph-Zusammenfassung).
- Free-Tier-Priorität: kostenlose Modelle müssen vor den kostenpflichtigen erscheinen.
- Keine Entfernung von kritischen Modellen für die Aufgabe (z. B. Hauptmodelle für Qualität).
- Essential Tools: nur logische Umstrukturierung, kein externer API-Call in diesem Skript.

## Prüfung

- Manueller Lauf: `python chain-redesign.de.py` muss die Anzahl der analysierten Chains und den resultierenden Graphen ausgeben.
- Geplanter Lauf: die Routine um 19:15 Europe/Rome führt die Schritte 2-4 automatisch aus.
- Erwartete Ausgabe: Beispiel `Catene ridisegnate: 36`, gefolgt von der Zusammenfassung der neuen Graphen.

## Hinweise

- Inspiration aus `langchain-ai/langgraph`: Framework für Agenten-Graphen mit begrenzten Retries.
- Integriert sich mit der Routine „Verifica settimanale usage Mem0“, um die vorgenommenen Neudesigns zu verfolgen.
- Reduziert den Token-Verbrauch durch Vermeidung redundanter Modell-Aufrufe (Schätzung: 20-25% weniger).
- Kompatibel mit allen Agenten: die Graphen sind für jeden Agenten konfigurierbar.
- Die resultierenden graph können durch Aktualisierung der Dateien `catene-agenti*.json` angewendet werden.