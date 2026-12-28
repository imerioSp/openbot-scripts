---
name: Linear-Issue-Status aktualisieren
description: Aktualisiere den Status von Issues auf Linear zuerst mit dem
  Composio-Connector, der Statuswechsel korrekt anwendet; ist er nicht verfügbar
  oder scheitert er, delegiere die Operation an Orchestratore. Nutze sie, wenn du
  Issues auf Linear im Status verschieben musst (Done, In Progress oder anderes).
---

# Linear-Issue-Status aktualisieren

## Vorgehen
1. Bestimme präzise Issue und Zielstatus (z. B. Done, In Progress, Backlog) und sammle den Beleg, der den Wechsel rechtfertigt.
2. Versuche **zuerst** den **Composio**-Connector, um den Status der Issue zu aktualisieren. Nutze das vom Connector bereitgestellte Issue-Update-Tool und setze den gewünschten Status.
3. Lies die Issue nach dem Aufruf **wieder ein** und prüfe, ob der angewendete Status dem geforderten entspricht.
4. Wenn der Connector nicht verfügbar ist, den geforderten Status nicht anbietet oder die Änderung nicht angewendet wird, **insistiere nicht auf der direkten Linear-API** und gehe zu Punkt 5 über.
5. Bitte **Orchestratore**, den Status der Issue zu aktualisieren, und gib Issue, aktuellen Status, Zielstatus und Grund an; liefere den gesammelten Beleg.
6. Schließe mit einem expliziten Bericht, welche Issues aktualisiert wurden, welche noch offen sind und an wen die Operation delegiert wurde.

## Regeln und Fallstricke
- Nutze die direkte Linear-API nicht für Statuswechsel: die Update-Operation wendet weder `status`, `statusType` noch `completedAt` an, die Issue bleibt also im vorherigen Status, auch wenn der Aufruf erfolgreich wirkt.
- Prüfe den Status immer durch erneutes Einlesen der Issue nach jeder Änderung: eine positive Antwort garantiert nicht, dass das Feld angewendet wurde.
- Umgehe den fehlenden Connector nicht durch wiederholte Versuche auf der direkten API: gehe sofort zu Orchestratore über, um zu vermeiden, die Issue in einem falschen Status zu lassen.
- Wenn du delegierst, mache die Anfrage selbsterklärend: Issue, Zielstatus, Grund und Beleg, damit Orchestratore ohne weitere Prüfungen handeln kann.

## Erwartetes Ergebnis und Verifikation
Das Ergebnis ist nur gültig, wenn der Status der Issue auf Linear **tatsächlich geändert** und durch erneutes Einlesen verifiziert wurde. Andernfalls muss die Anfrage an Orchestratore gesendet werden und die Situation dem Nutzer klar berichtet werden: was aktualisiert wurde, was offen bleibt und wer es übernimmt.
