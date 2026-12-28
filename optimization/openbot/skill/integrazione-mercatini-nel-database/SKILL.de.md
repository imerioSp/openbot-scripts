---
name: Integration von Flohmärkte in die Datenbank
description: "In die MercatinoVintage-Datenbank eine Liste erhaltener Flohmärkte
  integrieren: prüfen, ob sie bereits vorhanden sind, gespeicherte Datensätze
  vergleichen, neue auf Primärquellen prüfen, Koordinaten mit Nominatim geokodieren
  und Datensätze Schema v2 mit Eintrag im CHANGELOG schreiben. Nutze sie, wenn
  Flohmärkte zum Hinzufügen oder Prüfen eintreffen."
---

# Integration von Flohmärkten in die Datenbank

## Vorgehen

1. **Eingabe normalisieren.** Sammle die Flohmärkte der Liste (angehängtes JSON oder Text) zu einer Kandidatenliste mit Name, Gemeinde, Daten, Öffnungszeiten und deklarierter Quelle. Verlasse dich nicht auf die Statusfelder: das sind Angaben des Absenders, keine Prüfungen.

2. **Suche zuerst jeden einzeln in der Datenbank.** Suche für jeden Kandidaten in `record/mv-*.json` nach Name, dann nach Gemeinde, dann nach id. Viele sind bereits vorhanden: teste auch Namensvarianten (mit und ohne Artikel, anderer Handelsname).
   - Regel: die Suche nach exaktem Namen allein genügt nicht, weil dieselbe Veranstaltung unter anderem Namen gespeichert ist → weite auf Gemeinde und Slug aus. Die `id` in der Datei kann vom Dateinamen abweichen: vergleiche das Feld `id`, nicht nur den Dateinamen.

3. **Vergleiche mit dem gespeicherten Datensatz.** Öffne den gefundenen Datensatz und vergleiche `stato_verifica`, Daten, Öffnungszeiten und Quelle mit dem Empfangenen. Klassifiziere jeden Kandidaten: bereits vorhanden und kohärent, vorhanden mit Abweichung, neu.
   - Regel: degradiere keinen bestätigten Datensatz, weil ein Anhang ihn als unbestätigt führt → der gespeicherte Datensatz mit Primärquelle ist mehr wert als der Anhang; notiere den Konflikt und lasse den Status unverändert.
   - Regel: weichen Öffnungszeiten zwischen Quellen ab, melde die Abweichung und nutze `da_riconfermare`, ohne still zu wählen.

4. **Prüfe die neuen auf Primärquelle.** Suche die Seite der Gemeinde, der Pro Loco oder des Veranstalters. Mit nur sozialen Netzwerken oder Aggregatoren bleibt der Datensatz `non_confermato` und ist nicht publikationsfähig. Blockiert die Seite, liefert einen Fehler oder ist unerreichbar, notiere es und gehe weiter, ohne Blockaden oder Captcha zu umgehen.

5. **Dreifache Prüfung.** Auf einer Primärseite müssen Datum, Ort und Öffnungszeiten übereinstimmen. Fehlt eine der drei oder weichen sie ab, setze `da_riconfermare` und schreibe in die Notizen, was nicht stimmt.

6. **Beurteile die Ausnahmen.** Schließe mit Begründung vergangene Ausgaben, abgesagte Messen, Fixgeschäfte und saisonale Flohmärkte ohne Kalender aus. Für mehrtägige Messen melde den Zeitraum und unterschiedliche Öffnungszeiten, falls veröffentlicht.

7. **Schreibe oder aktualisiere den Datensatz.** Nutze Schema v2 und den Dateinamen `mv-<PROVINCIA>-<istat_comune>-<slug>.json`. Lies zuerst die bestehende Datei vollständig.
   - Regel: die Änderung per String-Ersetzung scheitert, wenn der alte Text nicht exakt stimmt, Leerzeichen und Einrückung inbegriffen → lies den echten Inhalt oder schreibe das JSON komplett neu und validiere es.

8. **Geokodiere die Koordinaten, wenn die Integration sie verlangt.** Teste zuerst das Skript auf 20 Datensätzen und prüfe das Ergebnis, dann starte den kompletten Lauf.
   - Regel: halte das Nominatim-Rate-Limit ein, 1,1 s zwischen den Anfragen, mit identifizierbarem User-Agent → schnellere Anfragen werden blockiert.
   - Regel: klassifiziere jedes Ergebnis nach Genauigkeit: Area oder Adresse (Ort, Straße, Platz) oder Gemeindeschwerpunkt. Der Schwerpunkt zeigt die Gemeinde, nicht den Ort des Flohmarkts.
   - Regel: prüfe ein Areas-Ergebnis vor der Nutzung: der Gemeindename muss im Ergebnis auftauchen, die Entfernung vom Gemeindezentrum muss plausibel sein, und im Zweifel muss eine Umkehranfrage denselben Ort zeigen. Ein mehrdeutiger Ortname (mehrere gleiche Plätze) ohne Bestätigung wird verworfen.
   - Regel: integriere in die Datensätze nur Area- oder Adresskoordinaten, und erst nach der Wahl des Nutzers; nie nur den Schwerpunkt, außer bei expliziter Wahl. Jedes `geo` hat `fonte`, `verificato_il` und einen Eintrag in `storia`, damit es pro Datensatz rücknehmbar ist.
   - Speichere den geokodierten Export in `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` und melde die Zählungen: geokodiert, bereits vorhanden, nicht gefunden, integriert, mit Grund verworfen.

9. **Aktualisiere das CHANGELOG.** Ein Eintrag pro neuem oder geändertem Datensatz: Datei, was sich geändert hat, genutzte Quelle.

10. **Kein Deploy, keine Veröffentlichung.** Schreibe nur im Workspace des Projekts, niemals auf die Website.

11. **Schließe mit der Tabelle.** Tabelle `Nel db?` mit einer Zeile pro erhaltenem Flohmarkt: Flohmarkt, ja/nein, id oder `nuovo`, Detail (Status, Daten, Öffnungszeiten, Abweichungen). Darunter numerische Zusammenfassung und Liste der integrierten neuen.

## Gewünschte Form des Ergebnisses

- Erste Zeile: wie viele sind bereits in der Datenbank und wie viele sind neu.
- Vollständige Tabelle `Nel db?` für alle Kandidaten, auch die ausgeschlossenen.
- Für die neuen: gültiger Datensatz Schema v2 und Eintrag im CHANGELOG, mit Primärquelle und `verificato_il`.
- Koordinaten: in den Datensätzen nur die präzisen (Area oder Adresse); der komplette geokodierte Export bleibt in `/data/OpenBot/Shared/MercatinoVintage-raccolta/export/` mit den Zählungen geokodiert, bereits vorhanden und nicht gefunden.
- Synthetischer Ton, auf Italienisch, mit den Statuswerten in Backticks.
- Eine rein lesende Prüfung schreibt keine Dateien; wenn der Nutzer das Hinzufügen verlangt, schreibe Datensatz und CHANGELOG.

## Kontrolle

- Jeder neue Datensatz validiert Schema v2.
- Jeder `confermato`-Datensatz hat Primär-URL-Quelle, `verificato_da` und `verificato_il`.
- Kein bereits bestätigter Datensatz wurde degradiert.
- Jeder Datensatz mit Koordinaten hat eine präzise Position (Area oder Adresse, verifiziert), keinen Gemeindeschwerpunkt, außer bei expliziter Wahl des Nutzers; jedes `geo` hat `fonte` und `verificato_il`.
- Der geokodierte Export liegt im Shared-Ordner und die Zählungen werden gemeldet.
- Jeder Kandidat erscheint in der Tabelle, mit Ergebnis und Grund.
- Keine bestehende Datei ohne Vergleich überschrieben.
- CHANGELOG aktualisiert und kein Deploy ausgeführt.