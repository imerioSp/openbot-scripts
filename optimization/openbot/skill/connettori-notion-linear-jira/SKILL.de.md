---
name: Notion-, Linear- und Jira-Konnektoren
description: "Die Composio-Konnektoren zum Lesen und Schreiben auf Notion, Linear und Jira nutzen, wenn die direkten MCP-Konnektoren nicht exposiert sind oder einen Fehler liefern, ohne festzustecken und unter Einhaltung der von Linear geforderten Formate."
---

# Notion-, Linear-, Jira-Konnektoren

## Verfahren
1. Prüfe die direkten MCP-Konnektoren (Notion, Linear, Jira). Wenn sie nicht exposiert sind oder einen Fehler liefern, wechsle zu den Composio-Konnektoren zum Lesen und Schreiben (nicht feststecken).
2. Prüfe vor dem Anlegen von Notion-Seiten oder Linear-Issues die exakten Namen der vom Tool-Schema geforderten Felder. Nicht `title` für `notion_create_pages` verwenden (unbekanntes Feld).
3. Linear: nur bereits vorhandene Labels verwenden. Hole zuerst die verfügbaren Labels des Teams und wiederverwende sie; `addLabels` scheitert, wenn eines nicht existiert.
4. Linear: `teamId` als UUID übergeben (eine kurze Kennung/ein Name wird nicht akzeptiert).
5. Linear: für Farben nur Hexadezimalewerte verwenden.
6. Wenn ein MCP-Tool in der Session nicht verfügbar ist, speichere die Deliverables in `Shared` als fertigen Entwurf und importiere/publiziere über Composio, ohne zu warten.
7. Wenn du andere Bots benachrichtigst: eine einzige Nachricht pro Bot, Composio-Regel, `priority false`, keine Antwortanforderung.

## Fehlerbehandlung
- Validierungsfehler (`unknown field`, `teamId must be a UUID`, `color must be a hexadecimal color`, Label nicht gefunden): korrigiere das Feld und versuche es einmal erneut; wenn er bleibt, melde den exakten Fehler und das verwendete Payload.
- Erfinde nie IDs/Slugs/Themen: lies sie aus dem Schema oder aus dem vorherigen Ergebnis erneut ein.

## Überprüfung
- Keine Validierungsfehler bei den obigen Feldern.
- Seiten/Issues erstellt oder aktualisiert und Link oder ID im Deliverable notiert.
- Eine einzige Nachricht pro Bot gesendet (falls nötig).
