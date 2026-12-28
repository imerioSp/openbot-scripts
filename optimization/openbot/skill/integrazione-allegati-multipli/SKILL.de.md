---
name: Integration mehrerer Anhänge
description: "Integriert mehrere Anhänge (JSON, JSONL, CSV) in einer Datenbank oder in einen Dataset in einem einzigen Turn, eine Datei nach der andere mit Checkpoints: validiert, vergleicht Duplikate, speichert die Datensätze und meldet die Zählungen pro Datei. Nutze sie, wenn mehrere Dateien zusammenzuführen sind oder wenn ein langer Turn mit vielen Anhängen mittendrin fehlschlagen kann."
---

# Integration mehrerer Anhänge

## Erwartetes Ergebnis

Alle gültigen Anhänge sind ohne Duplikate integriert, und eine kaputte Datei oder ein abgebrochener Turn verliert die bereits geleistete Arbeit nicht und zwingt den Nutzer nicht, die Dateien erneut zu senden.

## Vorgehen

1. **Inventar.** Listet jeden Anhang mit Name, Größe und erwarteter Datensatzzahl auf. Ist eine Datei unlesbar oder abgeschnitten, melde es und fahre mit den anderen fort.
2. **Eine Datei nach der anderen.** Validiere die Struktur, bevor du die Datenbank anfasst: Parsing erfolgreich, Pflichtfelder vorhanden, Typen kohärent. Eine ungültige Datei wird mit Grund übersprungen und blockiert die anderen nicht.
3. **Deduplizierungsschlüssel.** Entscheide den Schlüssel vor dem Insert (externe ID, URL, Name+Stadt, Hash des Datensatzes) und vergleiche jeden Datensatz sowohl mit der Datenbank als auch mit dem, was du in diesem Turn bereits insertiert hast.
4. **Checkpoint.** Speichere nach jeder auf Disk gesicherten Datei einen kleinen Zustand: verarbeitete Datei, insertierte und übersprungene Datensätze, Zeitstempel. Stirbt der Turn, startet der Retry dort ohne Duplizierung neu.
5. **Insert in Batches, eine Transaktion pro Datei.** Alles oder nichts von der Datei: lasse keine Datei halb integriert.
6. **Finale Prüfung.** Zähle die Datensätze in der Datenbank vorher und nachher und vergleiche mit dem Checkpoint. Melde pro Datei: gelesen, gültig, insertiert, übersprungene Duplikate, Fehler.

## Einschränkungen

- Frage den Nutzer nach einem Teilfehler nicht, die Dateien erneut zu senden: setze am Checkpoint fort.
- Verlasse dich nicht auf deklarierte Zählungen: zähle die realen Datensätze.
- Ein Duplikat wird übersprungen, nicht aktualisiert, wenn der Nutzer keinen Merge verlangt hat.
- Keine ganzen Anhänge in den Report einkleben: nur Zählungen und wenige Beispiele.
- Enthält ein Anhang personenbezogene Daten, kopiere sie weder in den Checkpoint noch in den Report.

## Prüfung

- Datenbank: Datensätze gesamt = Datensätze anfangs + insertiert, und kein Duplikat auf dem Schlüssel.
- Für jede Datei existiert ein als abgeschlossen markierter Checkpoint, oder der Grund des Aussortierens.
- Der Report enthält die fünf Zählungen pro Datei.