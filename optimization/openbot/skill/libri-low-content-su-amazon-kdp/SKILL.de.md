---
name: Low-Content-Bücher auf Amazon KDP
description: "Erstellt und validiert Low-Content-Bücher (Planner, Diaryen,
  Notizbücher) zur Veröffentlichung auf Amazon KDP als Pipeline: Nischenrecherche
  mit US/IT-Daten und kostenlosen Tools, Entwurf, PDF-/Cover-Revision nach den KDP-
  Richtlinien, SEO-geprüfte Metadaten und menschliches Gate vor jedem Upload. Nutze
  sie, wenn der Nutzer ein KDP-Produkt mit wenig Inhalt oder einen Plan zum Verkauf
  mit wenig Kapital verlangt."
---

# Vorgehen

## 1. Mandat und Pipeline festlegen
- Lies das Projektreister: Budget, Saldo, genehmigte Ausgaben, Einnahmen und Deadline.
- Orchestriere die Arbeit als Pipeline: Nischenrecherche, Auswahl und Entwurf, PDF- und Cover-Revision, SEO-Metadaten, menschliche Genehmigung, Upload als Entwurf. Überspringe keine Phase: jede erzeugt ein Artefakt und ein registriertes Ergebnis.
- Registriere Nischen, Snapshots, Bücher, Reviews, Metadaten und Log in den Tabellen `kdp_*`, während die Pipeline fortschreitet; lösche keine vorhandenen Zeilen.
- Gib kein Geld aus, melde dich nicht an, lade nichts hoch und veröffentliche nichts ohne explizite Genehmigung des Nutzers für genau diese eine Aktion: eine Genehmigung gilt nur für diese Aktion.
- Existiert das Register nicht, erstelle es mit dem vereinbarten Budget und der Deadline.

## 2. Nischenrecherche mit US/IT-Daten und kostenlosen Tools
- Starte mit spezifischen Kandidaten, nicht mit einem generischen Notizbuch: suche ein Publikum, das sich in einem Satz wiedererkennt, einen Geschenk-Anlass und einen wiederholbaren Kauf.
- Sammle Daten pro Land, mindestens US und IT: Suchvolumen, Anzahl der Konkurrenz auf Amazon und Nischen-Interesse. Nutze zuerst kostenlose Tools und bereits verfügbare Konnektoren; aktiviere keine Paid-Services ohne Genehmigung.
- Nutze das Autocomplete von Amazon und Google für die Hauptquery; zähle die Ergebnisse auf Amazon; öffne die ersten 10 Produkte und notiere Preis, Rezensionen, BSR, Seitenzahl und Positionierung.
- Behandle den BSR nur als Schätzung: konvertiere ihn mit einem öffentlichen Rechner und erkläre, dass es eine Schätzung ist, keine offiziellen Amazon-Daten.
- Klassifiziere die Nischen und speichere die Ergebnisse in `kdp_*`.
- Entscheidung: bestätigt das Autocomplete die Nachfrage in der gewählten Sprache nicht, wechsle Sprache, Markt oder Nische. Wähle keine Nische nur wegen geringer Konkurrenz.
- Blockiert Amazon den Fetch, erfinde die Zahlen nicht: mache die manuelle Prüfung oder deklariere den Wert als unverifiziert.

## 3. Markt und Positionierung wählen
- Starte vom Marketplace, auf dem es Autocomplete und reale Ergebnisse in der Sprache des Publikums gibt: Amazon.com für Englisch, Amazon.it für Italienisch. Nicht annehmen, dass der Markt mit weniger Konkurrenz der richtige ist.
- Schreibe Titel und Untertitel mit dem Haupt-Keyword in den ersten Wörtern, unter 200 Zeichen, ohne Marken, ohne `free` oder `best` und ohne lauter Großbuchstaben.
- Bereite 7 Keyword-Slots mit maximal 50 Zeichen vor, ohne bereits im Titel vorkommende Wörter zu wiederholen; inkludiere akzentlose Varianten und Geschenk-Intention.

## 4. Manuskript erstellen
- Definiere eine wiederholbare Struktur: Introduction, Hauptabschnitte, Spezialseiten, Notizen und Disclaimer, wenn medizinische oder finanzielle Ratschläge enthalten sind.
- Peile für ein Diary oder einen Planner rund 100 nützliche Seiten an; prüfe trotzdem das KDP-Minimum für das gewählte Format.
- Erzeuge den Text mit einem Script oder wiederholbaren Flow, nicht Hand für Seite.
- Prüfe mit einem Script: Seitenzahl, Sections-Marker, Abwesenheit verbotener Wörter oder absoluter Claims, Vorhandensein des Disclaimers.
- Nicht zur Revision übergehen ohne vollständigen Entwurf und registriertes Ergebnis in `kdp_*`.

## 5. Revision und Satz des Innen-PDF
- Nutze den vereinbarten Trim, üblicherweise 6x9 in.
- Wende die KDP-Margen nach Seitenzahl an: im Projekt 0,7 in horizontal und 0,6 in vertikal; füge Sicherheitsmarge hinzu.
- Bette die Fonts ein und prüfe, dass jede Seite exakt die Größe hat, für 6x9: 432x648 pt.
- Prüfe Copyright-Seite, Disclaimer und Konsistenz zwischen Text, Bildern und Dokument-Metadaten.
- Prüfe das PDF mit `pdfinfo` und `pdffonts`, dann mit dem KDP-Previewer vor dem Upload.
- Registriere die Review in `kdp_*` und korrigiere vor dem Wechsel zum Cover.

## 6. Wrap-Cover vorbereiten
- Berechne den Buchrücken: Seiten × Papierstärke. Für Weißpapier nutze den aktuellen KDP-Wert und runde auf. Berechne den Rücken neu, sobald sich die Seitenzahl ändert.
- Füge Bleed und Sicherheitszone hinzu; nutze 300 dpi und ein zu KDP passendes Farbprofil.
- Prüfe, dass Rücken, Breite und Höhe zu Innen und gewähltem Format passen.
- Prüfe freie Barcode-Fläche, Safe Zone, Kontrast, Hierarchie und Lesbarkeit als Thumbnail; mache eine visuelle Review, bevor sie als endgültig gilt.
- Erzeuge die Kunst wo möglich kostenneutral und bringe den Blurb auf der Rückseite.
- Registriere die Cover-Review in `kdp_*`.

## 7. SEO-Ficha vorbereiten und validieren
- Setze 9,99 € oder 9,99 $: unter 9,98 sinkt die Royalty auf 50%.
- Berechne die Royalty als: Preis × 60% − Druckkosten, für den Amazon-Vertrieb. Prüfe die Druckkosten immer im KDP-Rechner.
- Kontrollbeispiel: 120 S/W-Seiten in Italien zu 9,99 € ergeben rund 3,80 € netto; bei 6,99 € sinken sie auf rund 1,31 €.
- Bereite Beschreibung, Kategorien, 7 Keywords und Autorennamen vor. Versprich keine Renditen.
- Lass von einer SEO-Review Keywords, Kategorien und Description-Öffnung validieren; speichere die validierte Version in `kdp_*`.

## 8. Genehmigung einholen, als Entwurf hochladen und veröffentlichen
- Lass mit einer expliziten card genehmigen: Autorenname, Cover, Ficha, Preis und Upload. Gib Betrag, Risiko und Grund an.
- Lade nach Genehmigung nur als Entwurf hoch und registriere es in `kdp_*`.
- Veröffentliche nur mit explizitem, separatem ja: drücke Publish nicht ohne Bestätigung.
- Fahre keine Konten oder Karten an und nutze kein nicht genehmigtes Geld.
- Fehlt ein nötiger Wert, etwa Autor, Kontakt, Marketplace oder Preis, stoppe und frage danach: erfinde ihn nicht.

## Gewünschte Form des Ergebnisses
- Antworte kurz, auf Italienisch, konkret, in Euro: ausgegeben, eingenommen, Saldo, nächster Schritt.
- Gibt es nichts Neues, schreibe nur `Nessuna novità, saldo X €` und ggf. das vorgeschlagene Produkt oder die Idee.
- Übergib fertige lokale Dateien mit klaren Namen: Innen-PDF, Cover, Build-Skript und KDP-Ficha.
- Aktualisiere das Register mit verifizierten Zahlen und verworfenen Ideen samt Grund.
- Kein künstlicher Eifer, keine Renditeversprechen.

## Wie man prüft
- Nachfrage bestätigt durch Autocomplete und Ergebniszahl; fehlende Daten als solche deklariert.
- US/IT-Nischendaten und zugehörige Reviews in den Tabellen `kdp_*` gespeichert.
- Titel und Untertitel unter 200 Zeichen; 7 Keywords innerhalb 50 Zeichen, ohne Titelwörter zu wiederholen.
- Innen-PDF mit exakten Seiten, richtigen Größen, eingebetteten Fonts, KDP-Margen, Copyright und Disclaimer.
- Cover mit berechnetem Rücken und zu Innen passende Maße.
- SEO-validierte Metadaten in `kdp_*` gespeichert.
- Preis 9,99 und neu berechnete Royalty, nicht aus dem Kopf geschätzt.
- Genehmigung des Nutzers vor jedem Upload oder jeder Veröffentlichung registriert; kein Upload ohne menschliches Gate.