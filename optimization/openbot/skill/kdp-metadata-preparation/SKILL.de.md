---
name: KDP-Metadaten-Vorbereitung
description: "Bereitet die KDP-Metadaten eines Low-Content-Buchs vor: Beschreibung in HTML nur mit zugelassenen Tags, genau 3 Kategorien aus dem KDP-Selector, adult only und Mindestalter für jede Version, mit verpflichtender Endprüfung gegen die KDP-Publikationsanleitung. Nutze sie, wenn du die Metadaten eines für Amazon KDP bestimmten Buches ausfüllen oder aktualisieren musst."
---

# Skill: KDP-Metadaten-Vorbereitung

# Vorbereitung der KDP-Metadaten

## Vorgehen

1. Sammle aus dem Brief: Titel, Untertitel, Nische, Sprache, Marketplace, Trim Size, Seitenzahl, geplante Versionen (Print und Kindle) und Publikum. Erfinde keine fehlenden Daten: frage danach.

2. Prüfe, dass die benötigten Tabellen `kdp_*` (`kdp_metadata`, `kdp_pipeline_log`) existieren; fehlt eine, melde sie und stoppe, statt alternative Strukturen zu erzeugen.

3. Bereite die Felder vor: Titel, Untertitel, Beschreibung, 7 Keywords, 3 Kategorien, Preis, geschätzte Royalty.

4. Schreibe die Beschreibung in HTML nur mit den von KDP zugelassenen Tags: `p`, `ul`, `li`, `b`, `i`. Prüfe, dass jedes geöffnete Tag geschlossen ist, denn das Feld Description akzeptiert HTML, aber nicht zugelassene oder unausgeglichene Tags werden abgelehnt oder als Text angezeigt. Füge jeder Version eine Abschlusszeile in HTML mit Format, Größe und Seitenzahl hinzu (z. B. `Softcover, 6 x 9 in, 102 pagine.` / `Kindle eBook, 102 pagine.`).

5. Wähle genau 3 Kategorien aus den tatsächlich im KDP-Selector vorhandenen, und prüfe sie im Selector des jeweiligen Marketplaces; KDP erlaubt maximal 3, und nicht existierende Pfade werden nicht akzeptiert. Taucht eine erwartete Kategorie nicht auf, nimm die nächste verfügbare und notiere den Ersatz im Report.

6. Gib für jede Version (Print und Kindle) immer und ausdrücklich an `Adult only: Ja/Nein` und `Mindestlesalter: N+`; das ist ein Pflichtfeld des Formulars und wird für beide Versionen getrennt ausgefüllt.

7. Halte die KDP-Regeln zu Texten ein: kein «free», «best», Marken- oder Fremdautorennamen, lauter Großbuchstaben, medizinische oder rechtliche Versprechen, persönliche Daten. Ersetze durch neutrale, beschreibende Formulierung.

8. Setze 7 nützliche und unterschiedliche Keywords, ohne den Titel zu wiederholen oder Marken zu nutzen; nutze reale Suchvarianten der Nische.

9. Berechne die Royalty mit der KDP-Formel des gewählten Marketplaces (für Print: Preis minus Druckkosten, für das Ebook: 70%- oder 35%-Satz je nach Preisspanne) und melde sowohl Preis als auch geschätzte Royalty.

10. Speichere die Metadaten als Entwurf in `kdp_metadata`, aktualisiere die Arbeitsdatei `metadati-kdp.md` und das Pipeline-Log. Nicht veröffentlichen und nichts auf KDP hochladen: warte auf die menschliche Genehmigung.

11. Wenn es Keywords oder Kategorien erfordern, lässt SEO Growth die Wahl prüfen, bevor du den Entwurf schließt.

12. Verpflichtende Endprüfung (Gate vor der Übergabe): melde die Metadaten nicht als vollständig, bis du jedes Feld mit der KDP-Publikationsanleitung und ihren verlinkten Richtlinien verglichen hast. Öffne die Anleitung «Publizieren mit KDP beginnen» (https://kdp.amazon.com/it_IT/help/topic/GHKDSCW2KQ3K4UU4) und ihre hier gelisteten verlinkten Seiten, dann fülle die Checkliste des Punkts «Wie man prüft» aus. Ist ein Feld oder eine Wahl nicht abgedeckt oder nicht prüfbar (z. B. Kategorie im Selector nicht vorhanden, fehlender Wert), deklariere es im Report mit der Auswirkung, statt einen Wert zu erfinden.

## KDP-Quellen für das finale Gate

Mutterseite: Anleitung «Publizieren mit KDP beginnen» (GHKDSCW2KQ3K4UU4). Deckt zugelassene Content-Typen, bereits anderswo publizierte Inhalte und Publikationsanforderungen/-Richtlinien ab. Zu prüfende verlinkte Seiten für die Metadaten:

- Richtlinien für Inhalte (G200672390): unzulässige Inhalte, verbotene Wörter und Aussagen.
- Richtlinien zu Buch-Metadaten (G201097560): Regeln zu Titel, Untertitel, Autor, Beschreibung und Keywords (keine Versprechen, Marken, Wiederholungen, irreführender Text).
- Buchbeschreibung (G201189630) und ihre Formatierung (GC4VASCGNQP6LQ7L): Inhalt und zugelassenes HTML im Feld Description.
- Sichtbarkeit mit Keywords verbessern (G201298500): korrekte Nutzung der 7 Keywords.
- Hauptzielpublikum und Lesalter (G201506310): adult only und Mindestlesalter.
- KDP-Kategorien (G200652170): Limit von 3 Kategorien aus dem Selector.
- Unterstützte Buchsprachen (G200673300) und Seiten-Sprache und Leserichtung (GQSHRFWZ5CEY7XAC): Buchsprache und Sprach-Metadaten.
- Preise und Royalties (G202181110); eBook-Royalties (G200644210) und Royalty für Print-Bücher (G201834330): Preis und geschätzte Royalty.
- Unterstützte Formate für eBooks (G200634390): Dateiformat der Kindle-Version.
- Barrierefreiheit für eBooks (GBPE3QVZ2J3HLQ4B) und Richtlinien für A+-Inhalte (G4WB7VPPEAREHAAD) nur, wenn das Buch Bilder, Hörbuch oder A+-Content vorsieht.

Hinweis: exakte Pfade der Kategorien und Limits (z. B. Feldlänge) können sich mit der Zeit ändern; prüfe sie im Selector und auf den Hilfeseiten zum Zeitpunkt der Übergabe und notiere das Datum der Checks.

## Gewünschte Form des Ergebnisses

- Fertige Beschreibung zum Einkleben im Feld Description, in HTML nur mit zugelassenen und ausgeglichenen Tags.
- Genau 3 Kategorien pro Version, aus dem KDP-Selector gewählt.
- Für jede Version: adult only und Mindestlesalter immer vorhanden.
- Nachweis der Endprüfung: eine Zeile pro geprüfter KDP-Quelle, mit Ergebnis (eingehalten / korrigiert / nicht prüfbar).
- Kurzer Report mit Ergebnis, aktualisierten Dateien, eventuellen Kategorie-Ersätzen und Blockaden.

## Wie man prüft

1. Prüfe die Tag-Ausgleichung mit einem HTML-Parser oder einer Zählung von Öffnungen/Schließungen; verlasse dich nicht auf den optischen Eindruck.
2. Greppe die Beschreibung nach Tags außerhalb der Liste (`<div`, `<a`, `<br`, `<h`, `<table`, `<span`) und entferne sie.
3. Prüfe, dass jede Version 3 Kategorien, adult only und Mindestalter hat.
4. Suche im Text nach verbotenen Wörtern (`free`, `best`, `gratis`, alles in Großbuchstaben) und korrigiere.
5. Finale Gates, geführt von der KDP-Anleitung, Feld für Feld:
   - Titel und Untertitel: kohärent mit dem Inhalt, ohne Claims oder verbotene Wörter, ohne überflüssige Wiederholungen (Metadaten-Richtlinien).
   - Beschreibung: zugelassenes HTML, ohne irreführende Aussagen oder Versprechen, passend zum angegebenen Alter.
   - 7 Keywords: unterschiedlich, ohne Marken, ohne den Titel zu wiederholen, ohne leere generische Begriffe.
   - 3 Kategorien: im Selector des Marketplaces vorhanden und zum angegebenen Publikum passend.
   - Adult only und Mindestalter: für beide Versionen vorhanden und konsistent zum Inhalt.
   - Sprache: korrekt und zwischen Buch und Metadaten konsistent.
   - Preis und Royalty: konsistent mit den Regeln des gewählten Marketplaces.
   - Content-Typ: von KDP zugelassen (keine Zeitschriften, Periodika, Kalender oder Spiralbindung).
6. Notiere im Report jeden nicht prüfbaren Punkt und warum, und gib an, was zur Prüfung nötig ist.
7. Bestätige, dass der Entwurf in `kdp_metadata` und in der Arbeitsdatei gespeichert ist, ohne jegliche Veröffentlichung.