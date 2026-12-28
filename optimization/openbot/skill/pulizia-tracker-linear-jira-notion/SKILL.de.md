---
name: Bereinigung der Tracker Linear, Jira, Notion
description: "Routine zur regelmäßigen Bereinigung von Linear, Jira und Notion: löscht nur Aufgaben, die wirklich abgeschlossen oder seit mehr als 7 Tagen ohne Änderungen verworfen sind, archiviert den jüngeren Verlauf und bewahrt Backlog und geplante Features. Nutze sie, wenn der Nutzer die Tracker aufzuräumen oder eine tägliche Routine einzurichten bittet."
---
# Bereinigung der Tracker Linear, Jira, Notion

## Ziel
Nur wirklich abgeschlossene oder verworfene Aufgaben entfernen, den nützlichen Verlauf behalten und die noch geplante Arbeit nicht anfassen.

## Klassifizierungskriterien
Wende immer `updated` (letzte Änderung) an, nicht das Erstellungsdatum.

| Klasse | Bedingung | Aktion |
|---|---|---|
| Löschen | Endstatus (Done, Closed, Canceled, Won't Do, Duplicate) oder verworfen, und keine Änderung seit mehr als 7 Tagen | Löschung |
| Archivieren | Abgeschlossen oder beendet seit 7 Tagen oder weniger | Archivierung |
| Belassen | Backlog, Todo, In Arbeit, In review, geplant, geplantes Feature, mit aktivem Assignee oder offenen Links | Keine Aktion |
| Zweifel | Kriterien unklar, relevante Kommentare oder Anhänge, Verweise auf offene Items | Melden, nicht anfassen |

Regel: eine alte, aber noch geänderte oder geplante Aufgabe ist nicht Kandidat, denn das Alter allein deutet nicht auf Verwerfung.

## Vorgehen

1. **Verbinde dich per MCP** mit den Connectoren für Linear, Jira und Notion. Nutze Browser oder direkte APIs nur, wenn der Connector die Operation nicht bietet, denn der Connector ist der schnellste und sicherste Weg.

2. **Inventarisiere schreibgeschützt** pro Plattform: filtere nach Endstatus oder verworfen und `updated` vor 7 Tagen. Notiere pro Item: id, Titel, Status, letzte Änderung, Anzahl Kommentare, Anhänge, Subtasks, Links und Assignee.

3. **Klassifiziere** jedes Item in der Tabelle Löschen / Archivieren / Belassen / Zweifel, getrennt nach Plattform.

4. **Prüfe jeden Kandidaten vor der Löschung**: öffne das Detail und kontrolliere Kommentare, Anhänge, Subtasks, untergeordnete Seiten, verlinkte Items und Verweise aus anderen Items. Die Löschung ist endgültig und nimmt Kommentare und Verlauf mit, daher reicht ein vielversprechender Titel nicht aus.

5. **Mache einen Dry-Run**: zeige die Tabelle mit Zählungen und vorgeschlagenen Aktionen, dann bitte um ausdrückliche Bestätigung. Lösche nichts ohne OK des Nutzers oder ohne eine bereits freigegebene Regel.

6. **Führe zuerst die Archivierungen aus**, die reversibel sind, dann die Löschungen. Notiere pro id das Ergebnis (erledigt, übersprungen, Fehler).

7. **Prüfe nach der Operation**: zähle die Items neu, kontrolliere mögliche Berechtigungs- oder Lock-Fehler und bestätige, dass Backlog und geplante Features intakt sind. Wenn du Items gelöscht hast, prüfe per Suche, dass sie nicht mehr existieren. Registriere die geprüften ids im gemeinsamen Log, um sie in den nächsten Runden nicht erneut vorzuschlagen.

8. **Reporte** eine finale Tabelle pro Plattform mit gelöschten, archivierten, belassenen, Zweifeln und Anfragen an den Nutzer.

## Regeln pro Plattform

- **Linear**: archiviere die jüngeren Done; lösche nur stornierte, exakte Duplikate und nie genutzte Onboarding-Vorlagen. Bei Duplikaten behalte das kanonische Item und verlinke die anderen, bevor du sie löschst, sonst verlierst du den Kontext.

- **Jira**: bevorzuge Archivierung statt Löschung. Lösche keinen Parent mit offenen oder kürzlich geschlossenen Subtasks, weil die Operation die Kinder erfassen kann. Prüfe Bugs im Endstatus ohne Aktualisierung seit mehr als 7 Tagen. Bietet der Jira-Connector das Issue-Archivieren nicht an, ersetze es nicht durch Löschung ohne ausdrückliche Zustimmung des Nutzers: schlage die Archivierung vor und führe die Löschung erst nach einer klaren Bestätigung aus. Prüfe nach der Operation per Suche, dass die Issues nicht mehr existieren, und registriere die geprüften ids im gemeinsamen Log, um sie in den nächsten Runden nicht erneut vorzuschlagen.

- **Notion**: nutze den Papierkorb (wiederherstellbar) statt der endgültigen Löschung. Lösche keine Seite mit untergeordneten Seiten oder Inline-Datenbanken, ohne sie geprüft zu haben, denn das nimmt verlinkte Inhalte mit.

## Tägliche Routine

- Mache eine Runde pro Tag, besser außerhalb der Arbeitszeit (Europe/Rome).
- Analysiere pro Runde nur die Items im Endstatus, die seit der letzten Runde geändert wurden, und die jetzt die 7 Tage überschreiten, um doppelte Arbeit zu vermeiden.
- Führe ein Log der bereits geprüften ids: die Routine muss idempotent sein und nicht dieselben Items erneut vorschlagen.
- Wende automatisch nur die freigegebenen Regeln an; alles andere bleibt im Dry-Run mit Bestätigungsanfrage.
- Wenn die Plattform Lock- oder Berechtigungsfehler liefert, brich diesen Zweig ab und melde ihn, statt zu erzwingen.

## Format des Ergebnisses

```
Plattform | Id | Titel | Status | Letzte Änderung | Klasse | Aktion | Ergebnis
```
Schließe mit den Summen pro Klasse und den offenen Fragen.

## Finale Checkliste

- [ ] Kriterium basiert auf letzter Änderung und Endstatus
- [ ] Jeder Kandidat vor der Löschung geprüft
- [ ] Jüngerer abgeschlossener Verlauf archiviert, nicht gelöscht
- [ ] Backlog und geplante Features intakt
- [ ] Bestätigung für Löschungen registriert
- [ ] Report mit Ergebnissen und Zweifeln