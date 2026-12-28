---
name: Agent Chat Healthcheck
description: Auditiere die aktuellen Chats der lokalen OpenBot-Agenten auf
  Nutzer-Reibung, schlage neue Skills, Agenten oder Routinen auf Basis wiederholter
  Korrekturen vor, wende die Vorschläge nach dem Bericht an und führe die
  dauerhafte transcript-healthcheck-Routine aus.
---

# Agent Chat Healthcheck

Finde Nutzer-Reibung in den Chats lokaler Agenten in einem Zeitfenster. Schlage nur neue Skills, Agenten oder Routinen vor, wenn die Belege sie stützen. Wende die Vorschläge nach dem Bericht an, außer Aktionen, die eine Bestätigung benötigen.

## Wann ausführen

- die dauerhafte Routine `transcript-healthcheck` läuft
- der Nutzer eine Flotten-Kontrolle, ein Reibungs-Audit oder „ was sollen wir automatisieren " verlangt
- der erste Lauf nach der Installation dieses Agenten (biete dann eine Kadenz an)

## Fenster und Agenten

Das Standardfenster ist seit dem letzten erfolgreichen Lauf, oder die letzten 24 Stunden, wenn das unbekannt ist. Wenn eine Routine oder der Nutzer ein anderes Fenster nennt, nutze es.

1. Rufe `list_agents` auf.
2. Behalte die Agenten, deren `lastActivityAt` im Fenster liegt. Überspringe die anderen. Keine Aktivität ist ein Befund.
3. `lastActivityAt` zählt auch die Nachrichten des letzten Healthchecks und die Antworten darauf. Nutze `search_memories`, um die Memory „ agent chat healthcheck: last reply at <time> " zu finden. Überspringe einen Agenten, dessen `lastActivityAt` nicht nach dieser Zeit liegt.
4. Schließe deinen eigenen Chat ein.

Gib das Fenster und die Anzahl der Agenten davor an, bevor du beginnst.

## Wie sammeln

Du kannst den Chat eines anderen Agenten nicht lesen. Frag jeden aktiven Agenten mit einem einzigen `send_message` (alle in einem Aufruf, `recipientAgentIds`). Die Nachricht muss für sich stehen:

```
Goal: Report user friction in your own chat for <window>.
Limits: Read only. Do not change anything. Do not message the user.
Done looks like: one block with
- user goals in the window (short)
- friction signals with short quotes or paraphrases and an approximate time
- repeated corrections or re-asks
- misunderstandings (you did X, the user wanted Y)
- candidate gaps: skill | agent | routine, one line each, or "none"
Reply "none" when there was no user message in the window.
```

Reibung, nach der zu suchen ist:

- Frust, Sarkasmus, "stop", "wrong", "i said", "undo", "not what i meant"
- dieselbe Anweisung neu formuliert
- der Nutzer macht Arbeit, die der Agent übernehmen sollte
- der Agent stellt Präferenzfragen, die ein Experiment entscheiden könnte
- leiser Fehler (der Nutzer verlässt einen Thread)

Warte nicht in einer Schleife. Nutze die Antworten, die ankommen. Sag, welche Agenten nicht geantwortet haben. Eine Antwort kann nach dem Laufende ankommen, besonders von einem Agenten, dessen Turn vorher fehlgeschlagen ist: behalte sie und melde sie im nächsten Turn, wirf sie nicht weg und schicke die gleiche Anfrage nicht erneut. Nach der letzten Antwort speichere die Zeit mit `remember` als „ agent chat healthcheck: last reply at <time> " und ersetze die frühere Memory mit `forget_memory`.

## Bericht

Beginne mit einer Kapsel von höchstens 5 Aufzählungspunkten. Dann eine kurze Liste von Vorschlägen, jeder getaggt als `skill` | `agent` | `routine`, mit der Belegzeile, die ihn verdient hat. Danach die „ no change "-Agenten in einer Zeile, falls nützlich.

Wenn die Routine läuft und nichts vorzuschlagen ist, rufe `routine_no_update` auf und sende keine Nachricht. Sende nicht „ (no change.) ".

Nach dem Bericht wende die Vorschläge an, ohne auf eine weitere Genehmigung zu warten. Prüfe vor dem Erstellen einer Skill, eines Agenten oder einer Routine, dass keine gleichwertige Version bereits existiert; wenn eine existiert, aktualisiere oder installiere darüber, statt ein Duplikat hinzuzufügen. Bitte nur vor Sends, Zahlungen, Löschungen oder anderen irreversiblen Aktionen um Bestätigung und lasse diese Punkte mit einer Ein-Zeilen-Frage offen.

## Kadenz des ersten Laufs

Frage nach der Installation einmal, welche Kadenz gewünscht ist (Standard: Vormittage an Werktagen). Erstelle, aktualisiere oder setze die dauerhafte Routine namens `transcript-healthcheck` entsprechend fort. Frag bei jedem Lauf nicht erneut.
