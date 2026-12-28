name: n8n-workflow-ottimizzazione
description: "n8n-Skript zur Workflow-Optimierung: reduziert redundante Nodes und Token-Verbrauch in Automatisierungsketten, mit dry-run mode zum Testen von Änderungen vor dem Anwenden."

version: 1

## Verfahren

1. **Führe die Routine** um 19:10 Europe/Rome aus (oder manuell: `openbot.run_routine n8n-workflow-ottimizzazione`).
2. **Das Skript lädt** die n8n-Workflows aus dem Ordner `n8n/` und analysiert die Node-Struktur.
3. **Für jeden Workflow:**
   - Identifiziert doppelte oder redundante Nodes (gleiche Funktionen, identische Ausgaben)
   - Prüft unnötige Fallback-Pfade
   - Schlägt Zusammenlegungen verwandter Nodes vor
4. **Ausgabe im dry-run:** gibt die vorgeschlagene Änderung aus, ohne sie anzuwenden (verwendet `--dry-run` Flag).
5. **Finale Ausgabe:** 1 Zeile mit der Anzahl analysierter Nodes und 1 Zeile mit der Anzahl der zur Entfernung/Zusammenlegung vorgeschlagenen Nodes ausgeben.
6. **Mem0-Integration:** optimierte Workflows werden zum Tracking registriert (Budget 50K add/Monat).

## Einschränkungen
- Feste Zeit: 19:10 Europe/Rome (nach der Modell-Routine um 19:00, vor langgraph 19:15).
- Ausgabe: maximal 2 Zeilen (Anzahl analysierter + vorgeschlagener Nodes).
- Dry-run-Modus für den ersten Lauf obligatorisch: Änderungen vor dem Anwenden prüfen.
- Keine Entfernung kritischer Nodes für die Aufgabe (z. B. Trigger- oder End-Nodes).
- Essentielle Tools: nur logische Umorganisation, kein externer API-Aufruf in diesem Skript.

## Überprüfung
- Manueller Run: `python3 n8n/token-report-workflow.json` (oder äquivalentes Skript) muss die Node-Analyse ausgeben.
- Geplanter Run: die Routine um 19:10 Europe/Rome führt die Schritte 2-5 automatisch aus.
- Erwartete Ausgabe: Beispiel `Analysierte Nodes: 24, Zur Entfernung vorgeschlagen: 6, Zur Zusammenlegung vorgeschlagen: 4`.

## Hinweise
- Inspiration aus `n8n/token-report-workflow.json`: Workflow für Token-Reports und Automatisierungen.
- Integriert sich mit der Routine "Wöchentliche Mem0 usage-Überprüfung", um die Optimierungen zu verfolgen.
- Reduziert den Token-Verbrauch durch Vermeidung redundanter Nodes (Schätzung: 15-20% weniger fehlerhafte Aufrufe).
- Kompatibel mit allen Agenten: die Workflows sind für jeden Agenten konfigurierbar.
- Immer `--dry-run` beim ersten Run verwenden, um die vorgeschlagenen Änderungen zu prüfen.

## Warnhinweise
- Die n8n-JSON-Dateien enthalten komplexe Konfigurationen: Backup vor automatischen Änderungen machen.
- Die vom Skript vorgeschlagenen Änderungen müssen manuell überprüft werden, bevor sie auf den aktiven Workflow angewendet werden.
- Im Zweifel die Originalkonfiguration bewahren und eine Überprüfung bei @Orchestratore anfordern.