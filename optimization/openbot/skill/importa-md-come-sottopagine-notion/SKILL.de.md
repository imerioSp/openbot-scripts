---
id: local-skill-import-md-notion-subpages
name: .md als Notion-Unterseiten importieren
description: Durchsucht Notion-Seiten nach Links zu lokalen .md-Dateien, importiert sie als Notion-Unterseiten unter dem richtigen Projekt-Hub und ersetzt die Links durch native Notion-Erwähnungen.
---

## Zweck
Durchsucht die Notion-Seiten der Projekte nach Links zu lokalen `.md`-Dateien (`/data/OpenBot/Shared/*.md`), importiert sie als Notion-Unterseiten unter dem richtigen Projekt-Hub und ersetzt die Links durch native Notion-Erwähnungen (`<mention>`).

## Wann verwenden
Wenn Dateien `.md` in `/data/OpenBot/Shared/` existieren, die von Notion-Seiten verlinkt werden und nativ in Notion dargestellt werden sollen.

## Schritte (generisch, wiederverwendbar)
1. Durchsuche die Notion-Seiten jedes Projekt-Hubs nach Links `/data/OpenBot/Shared/*.md`.
2. Lies für jeden gefundenen Link die entsprechende `.md`-Datei aus der Shell.
3. Ermittle den richtigen Projekt-Hub anhand der Seite, die die Referenz setzt.
4. Erstelle mit `notion-create-pages` eine Notion-Unterseite mit dem Inhalt der `.md`-Datei unter diesem Hub.
5. Ersetze den `.md`-Link auf der Notion-Seite durch eine native Erwähnung mit `notion-update-page` und `content_updates` (`old_str` → `new_str`, `replace_all_matches: true`).
6. Prüfe, dass kein lokaler `.md`-Link übrig bleibt, außer den laut Plan ausgeschlossenen.

## Ausnahmen
Die laut Plan ausgeschlossenen Dateien (z. B. `progetto-pre-analisi-2026-12-26.md`) dürfen nicht importiert werden, und ihre Links bleiben bestehen.