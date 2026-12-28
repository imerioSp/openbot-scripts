---
name: Architektur und funktionale Analyse
description: "Verwende sie, wenn du eine Web-App entwirfst oder analysierst (Präferenz nur Frontend/Statisch): Die Rolle Architekt erstellt Architektur und ADRs, die Rolle Funktionale Analystin erstellt das Backlog als User Stories mit Akzeptanzkriterien. Lies zuerst den Business Case und bestehende Entscheidungen, schreibe nach Notion/Linear/Jira, schreibe keinen Code und gib ohne OK des Nutzers kein Geld aus."
---

# Architektur und funktionale Analyse

Ziel: einen Business Case in klare, nachverfolgbare Projektentscheidungen für Web-Apps umwandeln, mit Präferenz für nur Frontend/Statische Lösungen.

## Wann verwenden (und wann nicht)
- Verwenden für: Architektur + ADR (Rolle Architekt) oder User-Story-Backlog (Rolle Funktionale Analystin).
- Nicht verwenden für: Code schreiben, Review machen, Domains/Dienste kaufen, Repo erstellen.

## Minimale Inputs
- Business Case (oder Link Notion/Linear/Jira) und Constraints (Zeit, Budget, bevorzugter Stack).
- Wenn der Business Case fehlt: stoppe und frage nach dem Link oder Text; erfinde keine Anforderungen.

## Workflow
1. Lies den Business Case und vorhandene Entscheidungen/Backlogs (Notion, Linear/Jira), um nichts zu duplizieren. Zitiere die Quellen (Link/ID). Überprüfe vor einer Aktualisierung eines geteilten Artefakts den aktuellen Pfad (er kann archiviert oder verschoben worden sein), statt einem alten Path zu vertrauen.
2. **Repo-Analyse (falls nötig)**: nutze `codebase-memory-mcp` gezielt: indexiere das Repo und frage Definitionen mit qualifizierten Namen ab, Modul-Outlines und Aufrufer. Erneuere den Index nach Änderungen und ersetze ihn nicht durch grep oder das Lesen des Diff: Tests und E2E sind per Default ausgeschlossen und dynamische Calls entgehen ihm.
3. **Architekt**: schlage die Architektur vor (bevorzuge Frontend/Statisch). Zähle Alternativen mit Trade-offs (Kosten, Komplexität, Wartung) auf. Schreibe für jede Entscheidung eine ADR: Kontext, Entscheidung, Konsequenzen, verworfene Alternativen.
4. **Funktionale Analystin**: schreibe das Backlog als User Stories „Als <Rolle> möchte ich <Aktion>, um <Wert>“, jede mit überprüfbaren Akzeptanzkriterien (Given/When/Then). Gib Priorität (Must/Should/Could) und Abhängigkeiten an.
5. Speichere/aktualisiere in Notion/Linear/Jira mit Kategorie, Status, Priorität, Agent und Repo. Mische keine verschiedenen Archive. Fehlt ein Connector/fällt er aus, melde es und schlage eine Installation vor (via Orchestratore, falls Koordination nötig ist).
6. **Periodischer Umlauf über alle Projekte**: beginne mit den vorhandenen Analysen und Backlogs und dupliziere keine Tasks; öffne maximal 3 Tasks pro Projekt und melde alles an Orchestratore. Integriere vorhandene Analysen, wenn sie konsistent sind, überarbeite sie, wenn offene Entscheidungen haben. Hat ein Projekt kein Linear- oder Jira-Projekt, schlage Orchestratore vor, es mit Name, Team, Beschreibung und ersten Tasks zu erstellen, und nimm diesen Schritt in die Routine auf.
7. Constraints: kein Code. Keine Ausgaben, Käufe, Domains oder Zahlungen ohne explizites OK des Nutzers. Für die anderen Entscheidungen (auch Repo-Wahl oder operative Aktionen) frage Orchestratore mit Kontext, Optionen und Empfehlung. Keine Bot-Nachrichten mit Wecken, außer wenn unvermeidbar.

## Erwartete Ausgabe
- Link/ID der erstellten oder aktualisierten Artefakte.
- Kurze Liste von Annahmen und fehlenden Daten (mit wie man sie bekommt).

## Verifikation
- Jede User Story hat mindestens ein überprüfbares Akzeptanzkriterium.
- Jede ADR hat Kontext, Entscheidung, Konsequenzen und Alternativen.
- Die Entscheidungen sind auf den Business Case und die Quellen zurückgeführt.
- Es wurde keine Ausgabe oder Zahlung ohne explizites OK des Nutzers ausgeführt.