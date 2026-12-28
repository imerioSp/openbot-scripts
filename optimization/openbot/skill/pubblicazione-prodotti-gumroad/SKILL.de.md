---
name: Veröffentlichung von Gumroad-Produkten
description: "Veröffentlicht und aktualisiert digitale Produkte auf Gumroad: Produkterstellung per API, Titelbild, Währung EUR, Rabattcodes, mehrsprachige Seiten, SEO-Optimierung und Wiederaufnahme nach dem Tageslimit. Nutze sie, wenn ein digitales Produkt auf Gumroad online gestellt oder eine bestehende Produktseite verbessert werden soll."
---

## Vorgehen

1. **Material vorbereiten**: Produktdatei, Titelbild 16:9 (mindestens 1280x720, besser 1920x1080, PNG/JPEG unter 50 MB) und separate quadratische Miniatur 600x600. Großer Text, maximal 3 Elemente, als Miniatur lesbar. In den Excel-Dateien der Produkte nutzt das Komma als Argumenttrennzeichen in Formeln (z. B. `=SOMMA(A1:A10)`), nicht das Semikolon: das ist die Excel-Standard-Syntax, und einige Versionen des Tablesheets berechnen Formeln mit Semikolon nicht.
2. **Erzeuge das Titelbild** mit `tools.generate_image` und dem Modell `gemini-nano-banana-3` (0 OpenBot-Credits). Vermeide Pay-per-use-Gateways, weil sie für jedes Bild Credits abrechnen. Prüfe per OCR, dass der Text korrekt ist, bevor du es lädst: ein falscher Titel im Titelbild fällt im Schaufenster sofort auf.
3. **Erstelle das Produkt per API** bei Gumroad: Name, Preis, Beschreibung, Dateien. Stelle die Währung des Produkts auf **EUR**, sonst deklariert das JSON-LD USD und Suchmaschinen zeigen einen anderen Preis als den tatsächlichen.
4. **Lade Dateien und Titelbild per API hoch** und prüfe, ob sie zugeordnet sind. Die quadratische Miniatur lässt sich nur im Dashboard einstellen: kennzeichne sie als manuellen Schritt, weil die API sie nicht bereitstellt.
5. **Erstelle Rabattcodes per API** (Prozent, Gültigkeitszeitraum, Nutzungslimit) und gib die Bedingungen im Text an. Eine Freigabe des Nutzers gilt nur für diese Aktion: frage sie neu an, bevor du ausgibst, anmeldest oder veröffentlichst.
6. **Veröffentliche** und hole den Link `/l/<permalink>` ab. Prüfe die Seite schreibgeschützt: Titel, Meta-Description, `og:image:alt`, `Offer` im JSON-LD, Canonical.
7. **Mehrsprachig**: veröffentliche eine Seite pro Sprache nur, wenn Titel, Beschreibung und Dateien übersetzt sind; vermeide sonst nahezu identische Seiten, da sie als Duplikate gelten und nicht ranken.
8. **Optimiere die Produktseite**: Haupt-Keyword am Anfang des Titels (ca. 60 sichtbare Zeichen bei Google), die ersten 160 Zeichen als Meta-Description, Abschnitte mit Keywords, FAQ, spezifische Tags, sprechender Name der Bilddatei. Halte den Abschnitt „Was es nicht ist" unten, denn das ist Vertrauen und kein SEO.
9. **Kundenkommunikation (nur Entwurf)**: falls nötig, erstelle in Brevo über Composio Entwürfe für E-Mails, Kontakte oder Produkt-Newsletter (Belege, Hinweise, Neuheiten). Sende keine E-Mails, Kampagnen oder SMS ohne explizites OK des Nutzers.

## Tageslimit und Wiederaufnahme

Gumroad begrenzt neue Produkte pro Konto an einem Tag. Vor einem Batch:
1. Zähle die heute bereits veröffentlichten Produkte und wie viele übrig sind.
2. Veröffentliche nur bis zum Limit. Erzwinge es nicht mit anderen Konten oder Duplikaten.
3. Schreibe die Warteliste in `gumroad-coda.md` im Workspace: Name, Datei, Preis, Sprache, Status, Grund.
4. Bei der Wiederaufnahme lies die Warteliste, prüfe auf Gumroad, welche Produkte bereits existieren (per Name und Permalink), und fahre nur mit den fehlenden fort. Erstelle kein bereits veröffentlichtes Produkt neu.
5. Berichte: veröffentlicht, in der Warteliste, nächster sinnvoller Zeitpunkt.

## Gewünschtes Ergebnisformat

- Direkter Produktlink, Preis in EUR, Anhänge, aktive Promo mit Bedingungen.
- Keine nicht freigegebenen Ausgaben; berichte in Euro: ausgegeben, eingenommen, Saldo und nächster Schritt.
- Keine Ertragsversprechen: nur geprüfte Zahlen.

## Prüfung

- Öffne die Seite: Preis und Währung korrekt, Titelbild sichtbar, Dateien herunterladbar, Rabattcode anwendbar.
- Öffne die angehängten Excel-Dateien und prüfe, dass die Formeln berechnen: Argumenttrennzeichen mit Komma.
- Prüfe, dass das JSON-LD-`Offer` in EUR ist und dass Canonical und `og:url` auf den richtigen Permalink zeigen.
- Prüfe den Zuschnitt des Titelbilds als Miniatur.
- Prüfe, dass jedes Produkt der Warteliste einen Status hat und kein Produkt doppelt erstellt wurde.