---
name: notion-reordinamento
description: "Workflow zum Umordnen und Structurieren von Seiten und Datenbanken in Notion: Inventar, Diagnosen, Backup vor der Umordnung, Erzeugen von Hub und Unterseiten, Umbenennung mit update_properties, Aktualisierung der Indizes. Nutze es, wenn der Nutzer einen Notion-Workspace aufräumen/umordnen will oder wenn Strukturverschwendung auffällt (doppelte, zu lange, verwaiste Seiten)."
---

# Notion-Umordnung

## Ziel
Einen Notion-Workspace lesbar machen, ohne Inhalt zu verlieren oder zu duplizieren, und dabei innerhalb der vom Nutzer gewährten Permission-Liste zu bleiben. Die Umordnung muss immer umkehrbar sein oder per Backup abgesichert werden.

## Workflow

1. **Inventar**
   - Such Seiten und Datenbanken: `notion-search` mit generischen Queries (`progetto`, `app`, `bot`, `analisi`, usw.).
   - Fetch jede Seite nur einmal und speichere Titel, Abschnitte und Länge (Wörter zählen).
   - Öffne dieselbe Seite nicht mehr als einmal.
   - Klassifiziere: Datenbank, Top-Level-Seiten, Unterseiten.

2. **Diagnose**
   - Duplikate oder überlappender Inhalt (z. B. Hauptseite mit überholter Analyse + separatem Verlauf).
   - Ähnliche Gruppen, die unter einem Hub gebündelt werden können.
   - Zu lange Seiten: Schwelle ~8-10 Abschnitte oder ~1500 Wörter.
   - Verwaiste Seiten ohne Verlinkungen.

3. **Backup vor der Umordnung**
   - Erzeuge vor jedem «Spoke» (Aufsplitten oder Umstrukturieren) eine Unterseite `Backup pre-riordino` mit dem vollständigen Originalinhalt.
   - Kopiere den bereinigten Inhalt: der `text` des Fetchs enthält einen Wrapper `<page ...>...</page>`; entferne Wrapper, `<properties>`, `<iconMetadata>`, `<ancestor-path>` vor dem Speichern.

4. **Hub und Unterseiten erzeugen**
   - Hub: feste Abschnitte Ziel, Status, Entscheidungen, Index, Links.
   - Index: Links zu den Unterseiten (native Notion-Mentions, kein rohes Markdown).
   - Unterseiten: Inhalt der entsprechenden Abschnitte + Abschnitt «Verbundene Dokumente», der auf den Hub zeigt.
   - Lösche nichts: die Originalseite bleibt als «Original» oder als Backup.

5. **Umbenennen**
   - Nutze `notion-update-page` mit `command: "update_properties"` und `properties: { title: "Nuovo titolo" }`.
   - Nutze nicht `replace_content` mit `allow_deleting_content: true` (löscht Inhalt).
   - Die Umbenennung ist umkehrbar (alter Titel wird wieder eingesetzt).

6. **Indizes aktualisieren**
   - Native Notion-Mentions lösen den aktualisierten Titel automatisch auf: prüfe, bevor du update_content ausführst.
   - Ist der sichtbare Linktext alt, nutze `update_content` mit minimalen `old_str`/`new_str`, die genau einmal matchen.
   - Niemals `replace_content` ohne Bestätigung.

## Gemeinsame Einschränkungen
- Niemals ohne explizites OK des Nutzers löschen, zusammenführen oder archivieren.
- Datenbanken ohne Notwendigkeit und ohne OK nicht anfassen.
- Keine Ausgabe, kein Versand, keine Änderung an Linear/GitHub ohne Erlaubnis.
- Erfordert ein Vorgang `allow_deleting_content: true`, überspringe ihn und melde ihn im Report.
- Grenze: nicht über den Umfang des Nutzers hinausgehen.

## Prüfung
- Fetch die geänderten Seiten erneut und bestätige Titel, Inhalt und Links.
- Vergleiche Backup und Inhalt vorher/nachher.
- Bericht: erzeugte/geänderte Seiten (Titel + URL), übersprungene mit Grund, Punkte mit OK-Bedarf.