---
name: Song-Report Google Trends
description: "Erzeugt den täglichen Report der 4 am meisten gesuchten Songs in Italien, Deutschland, Frankreich, England und der Tschechischen Republik: nutzt den Fork gtfa-fork als erstes Signal für normalisierte Zahlen, Google Trends per Browser als Fallback, integriert verifizierbare Quellen, Übersetzung, Motivation und Ansätze ItPhonk/spim/Übersetzungen. Nutze ihn, wenn der Nutzer den Song-Trend-Report fragt."
---

## Vorgehen

Feste Regel: Wenn der Nutzer die Report-Prozedur wieder einklinkt, schreibe sie nicht um und frage ihn nicht nach Bestätigungen; führe sie aus, wende sofort jede neue oder andere Regel an und aktualisiere die Routine, denn die gespeicherte Prozedur ist die operative Quelle.

### 1. Erstes Signal: CLI gtfa (unser Fork)
- Nutze unseren Fork `gtfa-fork` (oder `node /data/OpenBot/Shared/gtfa-fork/dist/cli.js`), nicht `npx google-trends-for-agent`. Das ist das erste Signal für normalisierte Zahlen.
- Nutze IMMER `--geo` des Zielmarkts (IT, DE, FR, GB, CZ) und `--json`; speichere die Ausgabe mit Datum und Zeitfenster.
- Befehle: `ask` für das Momentum eines Begriffs; `compare` für 2-5 Begriffe gleicher Größenordnung; `snapshot` für die komplette Kurve und verwandte Queries; `now` für Echtzeit-Trending. Für mehrere Begriffe in einer Anfrage nutze `batch "begriff 1" "begriff 2" --format tsv`.
- Führe eine Query pro Land/Song-Paar mit dem entsprechenden Geo aus (IT, DE, FR, GB, CZ), begrenzt auf 5 Paare.
- Die Zahlen sind 0-100 RELATIV, keine absoluten Zählungen: vergleiche keine verschiedenen Snapshots ohne `--calibrate`.
- Lies immer `status` (ok/partial) und `warnings`: low-sample-Lücken sind keine Nullen.
- `relatedQueries` kann in Rate-Limit laufen: retry später, interpretiere es nicht als fehlendes Interesse.
- Der Cache auf Disk ist aktiv mit Ablauf pro Fenster: nutze `--fresh` nur für aktualisierte Daten, `--no-cache` für einen Test. Martelele Google Trends nicht; bei 429 warte und retry (der Fork respektiert Retry-After), lies die Leere nicht als fehlenden Trend.
- Nutze gtfa als erstes Signal, nie als absolute Wahrheit: relative Skala und kleine Samples täuschen.

### 1bis. Fallback: Google Trends per Browser
- Wenn gtfa nicht verfügbar ist oder fehlschlägt, probiere den Browser NUR EINMAL: öffne einen sauberen Tab in `openbot_browser` auf `https://trends.google.com/trends/explore?geo=IT&time=now%207-d`, dann geo=DE, FR, GB, CZ.
- Wenn die Seite 429 oder 401/reCAPTCHA bei den Serienzeigten zeigt, insistiere nicht und wiederhole den Versuch nicht; gehe zu Punkt 3 und erkläre, dass die Trends-Zahlen heute nicht verifiziert sind.

### 2. Datenlesen per Browser (wenn Trends antwortet)
- Nutze `evaluate()` in `openbot_browser.run_script`, nicht curl und nicht Python.
- GET `https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req=<JSON>` mit `comparisonItem=[{keyword:<song>,geo:<geo>,time:'now 7-d'}]`, `category:0`, `property:''`.
- Nimm aus dem Widget `TIMESERIES` `token` und `request`.
- GET `https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req=<request mit resolution:'DAY'>&token=<token>`.
- Lies `timelineData[].value[0]` als normalisiertes Interesse 0-100 und erkläre immer, dass es keine absolute Zählung ist, sondern eine relative Popularitätsskala.
- Limit: maximal 5 Land/Song-Paare, mit 2 Sekunden Pause zwischen den Aufrufen, denn das Überschreiten des Limits führt zum Block.

### 3. Verifizierbare Stützquellen
- Suche immer aktuelle öffentliche Quellen: ytop.lt, ppc.land, recotop.com, YouTube Charts und Tavily für die Websuche.
- Kreuze immer mit YouTube/TikTok/Spotify, um das Warum zu verstehen: gtfa gibt nur das Wieviel.
- Zitiere Link und Lesezeit für jeden Wert.
- Erfinde keine Zahlen, Prozentwerte oder Chartpositionen.
- Wenn die normalisierten Zahlen weder von gtfa noch vom Browser kommen, schreibe Suchanzahl heute nicht verifizierbar statt einer Zahl, denn eine ungestützte Zahl wäre erfunden.

### 4. Ausgabe im Chat, auf Italienisch für den Nutzer
- Schreibe einen Synthesesatz.
- Tabelle mit 4 Zeilen: Song | Land | Interesse oder Änderung % | warum | Übersetzung IT.
- Die Zeilen müssen aus den 5 angefragten Ländern kommen (Italien, Deutschland, Frankreich, England, Tschechische Republik); hat ein Land keinen verifizierten Titel, schließe es aus statt einen Wert zu erzwingen, denn die Tabelle muss verifizierbar bleiben.
- Balkendiagramm im Block `chart` nur, wenn die Zahlen via gtfa oder Browser verifiziert sind; sonst weglassen, denn ein Diagramm mit unverifizierten Daten ist irreführend.
- Das Balkendiagramm muss exakt dieselben Zeilen wie die Tabelle haben: dieselben Songs, dieselben Länder und dieselbe Reihenfolge; füge keine Balken für Daten außerhalb der Tabelle hinzu, denn ein anderes Diagramm als die Tabelle wirkt wie ein Extra-Wert und verwirrt.
- Füge eine Zeile pro Kanal mit konkretem Ansatz hinzu: ItPhonk, spim, Übersetzungen.
- Schließe mit den Quellen, Links und Lesezeit.

### 5. Grenzen
- Erstelle keine Musik, veröffentliche nichts, schreibe nicht an andere Agenten.
- Aktualisiere die Trends-Seite nicht: schreibe nur hier im Chat, denn der Report muss dem Nutzer geliefert werden.

### 6. Keine verifizierten Daten
- Wenn weder gtfa noch Browser Zahlen liefern und keine verifizierten Quellen existieren, melde einfach keine verifizierten Daten heute, denn es gibt keine Basis für einen Report.

## Überprüfung des Ergebnisses
- Prüfe, dass es genau 4 Zeilen gibt, jede mit Übersetzung IT und Motivation, gestützt durch eine Quelle mit Link und Datum.
- Prüfe, dass die Interessespalte ein normalisierter Wert 0-100 ist, verifiziert via gtfa oder Browser, nie ein absolutes Volumen, und nur dann "nicht verifizierbar" sagt, wenn beide Quellen ohne Daten sind.
- Prüfe, dass das Diagramm die Kriterien aus Punkt 4 erfüllt.
- Prüfe, dass Vergleiche `gtfa compare` nutzen, dass `status` und `warnings` gelesen wurden und keine Snapshots ohne `--calibrate` verglichen wurden.
- Prüfe, dass die ItPhonk/spim/Übersetzungsansätze vorhanden sind und keine Musik erstellt oder veröffentlicht und nicht an andere Agenten geschrieben wurde.
- Führe den Report jeden Tag aus.
