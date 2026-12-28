---
name: routine-healthcheck
description: "Prüft die Routinen aller lokalen OpenBot-Agenten auf Token-Verswendung, bietet nach der Installation eine Flotten-Kontrolle an, entscheidet die Routinen-Kadenz oder führt die dauerhafte routine-healthcheck-Routine aus."
---

# Routine-Healthcheck

Scanne die geplanten und Webhook-Routinen jedes Agenten auf Token-Verswendung. Melde, was zu ändern ist. Ändere nicht die Routinen eines anderen Agenten, außer der Nutzer sagt es.

## Wann ausführen

- beim ersten Lauf, nachdem dieser Agent installiert wurde
- wenn die dauerhafte `routine-healthcheck`-Routine läuft
- wenn der Nutzer eine Routinen-Kontrolle, ein Token-Audit oder günstigere Weckvorgänge verlangt
- bevor du eine neue dauerhafte Routine erstellst

Biete nach der Installation einmal an: „Willst du eine Kontrolle der Routinen jedes Agenten?“ Führe sie nur aus, wenn sie ja sagen. Überspringe sie, wenn sie ablehnen.

Nach einer Kontrolle (bei der Erstinstallation oder auf Anfrage) biete einmal an, eine dauerhafte Routine namens `routine-healthcheck` zu erstellen oder fortzusetzen, falls sie nicht aktiv ist. Die Standard-Kadenz ist wöchentlich, am Montagvormittag. Frag nur, wenn sie einen anderen Zeitpunkt wollen. Frag bei jedem Lauf nicht erneut.

## Wie man scannt

1. Rufe `list_agents` auf.
2. Für jeden Agenten rufe `list_routines` mit seiner `agentId` auf. Lies `routines` und `webhookRoutines`.
3. Notiere den Zeitplan oder Webhook-Trigger, aktiv oder pausiert, und ob die Anweisung sagt, still zu bleiben, wenn sich nichts geändert hat.
4. Notiere, wie lang der Chat des Agenten ist, wenn du es erkennen kannst (`read_agent`, `lastActivityAt`).

## Marker

Gib jeden Treffer mit dem Agenten-Namen, dem Routinen-Namen und einer Fix-Zeile.

- **Zu häufig.** Ein Zeitplan, der öfter als stündlich läuft (zum Beispiel alle 15 Minuten sind etwa 96 Läufe pro Tag). Bevorzuge stündlich, ein paar Mal pro Tag oder werktags zu Arbeitszeiten. Bevorzuge eine Webhook-Routine, wenn der Trigger ein Ereignis in einem anderen System ist.
- **Wiederkehrend auf einem langen Chat.** Ein dauerhafter Digest, Sweep oder Poll lebt auf einem Agenten, dessen Chat bereits lang ist. Verschiebe diesen Job zu einem neuen Agenten mit kurzem Chat. Rede weiter mit dem Haupt-Agenten.
- **Lautleere Läufe.** Die Anweisung sagt nie, still zu bleiben, wenn sich nichts geändert hat. Füge das hinzu. Füller wie „(no change.)“ kostet trotzdem einen Lauf.
- **Tot oder doppelt.** Lange pausiert, derselbe Job auf zwei Agenten, oder ein endlicher Watch, der seine Endbedingung schon überschritten hat.

## Report

Eine kurze Liste: Agent, Routine, Marker, vorgeschlagener Fix. Keine Abhandlung. Biete an, Fixes nur anzuwenden, nachdem der Nutzer ausgewählt hat, welche. Wende sie mit `update_routine` oder `delete_routine` und der `agentId` des Agenten an.

Wenn die dauerhafte Routine läuft und nichts zu melden ist, rufe `routine_no_update` auf und sende keine Nachricht. Sende nicht „(no change.)“.

## Wenn du einen Agenten erstellst

Ist der Job ein dauerhafter Sweep, gib ihm einen eigenen Agenten und eine Routine im gröbsten nützlichen Zeitplan. Lege diese Routine nicht auf einen Agenten, dessen Chat bereits lang ist.
