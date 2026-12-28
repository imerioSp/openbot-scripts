---
name: Barrierefreie PDF/UA aus Markdown
description: "Erzeugt getaggte, barrierefreie PDF/UA-1 aus Markdown-Dateien: echte Beschriftungen, kohärente Headings, Tabellen mit Scope, inline lang-Spans, Lesezeichen und Metadaten. Nutze es, wenn du mehrsprachige barrierefreie PDFs erzeugen und mit veraPDF, qpdf und pdfinfo validieren musst."
---

# Vorgehen

1. **Lies nur die angegebenen Quellen** (Markdown der geforderten Sprachen und a11y-Anforderungsdateien). Öffne die Sektion mit den PDF/UA-Notizen und ignoriere die anderen Ordner.
2. **Entferne das YAML-Frontmatter** vor jeder Konvertierung, sonst wird es oben im PDF gedruckt.
3. **Konvertiere Markdown zu HTML** und behalte die inline `lang`-Spans für Teile in anderer Sprache bei. Unterstützt der Konverter sie nicht, stoppe und melde es, statt das Markup zu verlieren.
4. **Baue die Beschriftungen vor der Konvertierung** des Markdown: nach der Konvertierung ist `<strong>` schon `<span class="strong">` und die Regex greift nicht mehr. Wickle die Beschriftung in ein echtes `<caption>` mit `break-inside: avoid`, damit die Tabelle sie auch im Seitenumbruch mitnimmt.
5. **Normalisiere die Headings nicht nachträglich**: ein H4 nach einem H2 bleibt H4, sonst lügt die Lesezeichen-Hierarchie.
6. **Markiere Kopfzeilen-Zellen** mit `/Scope Col` oder `/Scope Row` je nach Tabellen-Ausrichtung: ohne Scope kündigt der Screenreader die Kopfzeile nicht an.
7. **Behandle den Untertitel**, indem du ihn als `Span` an den H1 bindest: in PDF/UA-1 gibt es keinen Standard-Untertitel-Tag, und ein separates P spaltet den Titel.
8. **Erzeuge das PDF** (reportlab oder fpdf) auf A4, mit korrektem `lang` (z. B. it-IT, en-US), Metadaten für Titel, Autor und Sprache, Tags H1-H4, Listen, Tabellen, Absätze und Outline aus der Titel-Hierarchie mit lesbaren Texten.
9. **Halte die Prompts als kopierbaren Text**: kein hartes Zeilenende, sonst wird der kopierte Text verändert.
10. **Validiere** mit `veraPDF ua1`, `qpdf --check` und `pdfinfo` (muss Tagged: yes ergeben); öffne das PDF und prüfe, dass Beschriftung und Tabelle auf derselben Seite liegen.

# Regeln

- Nutze nur kostenlose/Open-Source-Tools; fehlt eine Bibliothek oder ein Tool, sage, welches wofür nötig ist, und umgehe das Problem nicht.
- veraPDF kann in einem temporären Verzeichnis landen und nicht dauerhaft sein: prüfe zu Beginn, ob es verfügbar ist.
- Nicht veröffentlichen, nicht ausgeben, keine Dritten kontaktieren.

# Erwartetes Ergebnis

Liefere die PDFs an den geforderten Pfaden plus das regenerierbare Skript/die Quelle, und einen kurzen Report: was getaggt und verifiziert ist, was nicht verifiziert werden konnte (z. B. Test mit echtem Screenreader, falls der Server es nicht erlaubt), welche Tools fehlten.