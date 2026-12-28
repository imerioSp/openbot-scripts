name: activepieces-ottimizza-flussi
description: "Activepieces-Skript: leichte Alternative zu Composio, reduziert Overhead und Token-Verbrauch für Automatisierungsvorgänge, mit ~75% weniger Apps im Vergleich zu Composio."

version: 1

## Ablauf

1. **Routine ausführen** um 19:00 Europe/Rome (oder manuell: `openbot.run_routine activepieces-ottimizza-flussi`).
2. **Das Skript listet** die aktiven Automatisierungen auf und prüft Überschneidungen mit anderen Diensten (z. B. Buffer vs Metricool).
3. **Für jede Automatisierung:**
   - Prüfen, ob eine Überschneidung mit anderen Social-Media-Planungsdiensten besteht
   - Falls ja, vorschlagen, eine der beiden Optionen je nach Funktionen zu behalten
   - Status in `.last-activepieces-YYYY-MM-DD` im Agent-Ordner aktualisieren.
4. **Ausgabe:** 1 Zeile mit der Anzahl der revidierten Automatisierungen und 1 Zeile mit ggf. empfohlenen Reduktionen ausgeben.
5. **Mem0-Integration:** revidierte Automatisierungen für Tracking registriert (Budget 50K add/Monat).

## Einschränkungen
- Feste Zeit: 19:00 Europe/Rome (nach der Modell-Routine um 19:10).
- Ausgabe: maximal 2 Zeilen (Anzahl der Automatisierungen + Zusammenfassung).
- Nur einen Planungsdienst behalten, um Überschneidungen zu vermeiden (Buffer und Metricool überschneiden sich).
- Keine Änderungen an laufenden Automatisierungen ohne Genehmigung.

## Prüfung
- Manueller Lauf: `python activepieces.de.py` muss die Anzahl der revidierten Automatisierungen ausgeben.
- Geplanter Lauf: die Routine um 19:00 Europe/Rome führt die Schritte 2-4 automatisch aus.
- Erwartete Ausgabe: Beispiel `Automazioni revisionate: 5`, gefolgt von ggf. Empfehlungen.

## Hinweise
- Inspiration aus `activepieces/activepieces`: leichte Alternative zu Composio.
- Integriert sich mit der Routine „Verifica settimanale usage Mem0“, um die ersparten Summen zu verfolgen.
- Reduziert den Token-Verbrauch durch Vermeidung von Dienst-Überschneidungen (Schätzung: 10-15% weniger redundante Aufrufe).
- Kompatibel mit allen Agenten: die Konfigurationen werden über Mem0 geteilt.