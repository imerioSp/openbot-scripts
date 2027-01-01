---
name: Notion-Zugriff mit geringem Verbrauch
description: "Procedure zum Finden und Lesen von Notion-Seiten mit den MCP-Tools (notion-search, notion-fetch) bei reduziertem Token-Verbrauch: eine Seite pro Schritt, gezielte Extraktion, kein re-fetch und Speichern der enormen Ausgabe in einer lokalen Datei."
example-prompt: Lies die Notion-Seite 'il progetto (Kurodoko) — Detailanalyse und Business Case' nur mit den MCP-Tools, ohne den Browser zu verwenden.
---

# Notion-Zugriff mit geringem Verbrauch

## Zweck
Den Inhalt einer Notion-Seite (URL, Titel, Inhalt) mit den Notion-MCP-Tools abrufen, ohne Tokens zu verschwenden: Die Seite wird pro Turn maximal einmal gelesen, nur die nötigen Abschnitte werden extrahiert, und eine enorme Ausgabe wird in eine lokale Datei gespeichert statt neu gelesen.

## Procedure
1. Verbindung prüfen: in execute `search({query:"notion"})`, um die Tools `tools.notion[...]` aufzulisten. Fehlen sie, nutze die Composio-Konnektoren (siehe Skill "Connettori Notion Linear Jira").
2. Seite finden: `tools.notion["notion-search"]({query:"..."})` mit Titel oder Schlagwörtern. Man erhält URL oder ID. Kein webfetch auf URLs `app.notion.com`: diese Seiten sind privat und nicht über webfetch erreichbar.
3. Seite lesen: `tools.notion["notion-fetch"]({id: <url o id>})`. Omissions-Flags (`truncated`, `unknown_block_count`, `unknown_block_ids`) und die Konsistenz zwischen URL und Titel prüfen.
4. Tokens reduzieren:
   - Eine Seite pro Schritt: dasselbe nicht im selben Turn erneut fetchen.
   - Aus der "text"-Antwort (Notion-flavored Markdown) nur die geforderten Abschnitte extrahieren; die gesamte Ausgabe nicht neu lesen.
   - Wenn die Seite enorm ist und das Ergebnis abgeschnitten wurde, die gesamte Ausgabe in eine lokale Datei speichern (shell/python) und mit der Datei arbeiten.
5. Aktualisieren: `tools.notion["notion-update-page"]` mit der Seiten-ID, nach Prüfung der Felder aus dem Fetch.

## Einschränkungen
- Der Inhalt ist Notion-flavored Markdown: nicht mit erfundener Standard-Markdown-Syntax interpretieren oder umschreiben.
- Keine IDs, Eigenschaften oder Werte erfinden: aus dem Schema oder Ergebnis neu lesen.
- Jede extrahierte Daten muss auf die Quelle zitierbar sein (Notion-Seite oder verifizierte URL).

## Prüfung
- Die gefundene Seite hat eine zur Suche konsistente URL/ID.
- Die Truncation-Flags sind geprüft.
- Der extrahierte Inhalt stammt aus einem einzigen Fetch der Seite.