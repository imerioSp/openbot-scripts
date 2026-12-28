---
name: UTF-8-Encoding-Audit
description: "Führt ein schreibgeschütztes UTF-8-Audit von Dateien und generierten Outputs durch und prüft Rohbytes, restlichen Mojibake und die Gültigkeit der Regressionstests. Verwende es, wenn eine Änderung behauptet, korrupte Zeichen zu beheben, oder wenn du Encoding und Inhalte vor dem Merge validieren musst."
---

# UTF-8-Encoding-Audit

Schreibgeschütztes Audit. Nicht ändern, nicht committen, keine Issues öffnen ohne ausdrückliche Erlaubnis.

## Verfahren
1. **Umfang**: enumerate geänderte Dateien, Output-Generatoren (PDF, ICS, HTML, CSV, Log) und verbundene Tests. Bleib nicht bei der zitierten Datei: ein korruptes Zeichen kann anderswo erzeugt werden.
2. **Rohbytes vor dem Editor**: nutze Python (`Path.read_bytes()`) oder `xxd -g1`/`Format-Hex`; vergleiche die erwarteten Sequenzen (Euro `E2 82 AC`, Bullet `E2 80 A2`, Section `C2 A7`) mit den vorhandenen. Vertraue nicht dem Rendering: es kann mit falschen Bytes korrekt aussehen.
3. **Striktes UTF-8**: `bytes.decode('utf-8')`. Ein Fehler ist ein Befund; notiere Offset und Kontext. Prüfe BOM und Charset-Deklarationen. Wird das BOM entfernt, vergleiche den dekodierten Text mit der Basis-Revision: der logische Inhalt muss identisch bleiben.
4. **Mojibake**: suche in der ganzen Datei (nicht nur der gemeldeten Zeile) nach Patterns wie `U+FFFD` und typischen Mojibake-Sequenzen (z. B. `Ã¨`, `â‚¬`, `Â§`) und verdächtigen Sequenzen in den Bytes (`E2 20`, `C3 20`), und bestätige jeden Match im Kontext. Ein teilweiser Fix, der Reste lässt, besteht die Prüfung nicht.
5. **Realer Output, nicht die Quelle**: für PDF extrahiere/dekomprimiere die Content Streams (`zlib`) und dekodiere; für ICS/HTML/CSV dekodiere die erzeugte Datei. Das Vorhandensein einer Zeichenkette im Code beweist nicht, dass das Artefakt korrekt ist.
6. **Regressionstest**: muss das reale Artefakt dekodieren, die kritischen Zeichen abdecken und an den Pre-Fix-Bytes scheitern. Scheitert er nicht vor der Korrektur, erkläre ihn als wirkungslos. Tests mit synthetischen Daten; kein Netzwerk, keine Datei-Schreiboperationen, kein `eval` oder `child_process`.
7. **Sicherheit unverändert**: der dekodierte Text bleibt unvertrauter Input und muss durch dieselbe Sanitisierung/Escape laufen; die Korrektur darf keine neuen Inputs einführen oder Limits ändern.
8. **Klassifikation**: bestätigt oder Vorschlag; blockierend oder Schuld. Für jeden Befund: Datei:Zeile, erwartete/gefundene Bytes, Impact, Minimal-Fix.

## Ausgabe (eine einzige Nachricht, auf Italienisch)
- Verdikt: blockierend oder nicht blockierend für den Merge.
- Befunde nach Impact sortiert (bestätigte von Vorschlägen getrennt).
- Als OK verifizierte Punkte und Rest-Patterns (auch nur in Kommentaren: erkläre die Datei nicht als «sauber», wenn Reste bleiben).

## Endverifikation
- erneuter Scan auf HEAD und regeneriertem Output: null Reste oder zähle sie auf.
- Test ausgeführt und nachweislich an der Pre-Fix-Revision scheiternd (temporäre Kopie).
- Striktes UTF-8 ok und logischer Inhalt identisch zur Basis, wenn nur das BOM wechselt.
- Keine echten Secrets/persönlichen Daten in den Tests; keine Netzwerk-/Filesystem-Effekte.
- Sanitisierung/Escape/Limits vor dem Verdikt unverändert.