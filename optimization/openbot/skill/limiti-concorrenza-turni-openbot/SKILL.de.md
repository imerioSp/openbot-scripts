---
name: OpenBot-TurnConcurrency-Limits
description: "Mildert die «database is locked»-Fehler von OpenBot, indem parallele
  Turns in openbot-host-turn-limits-v1.json reduziert werden, mit Backup und
  Prüfung. Nutze sie, wenn mehrere Agenten gleichzeitig laufen und die Logs Locks
  oder verlorene Turns zeigen: busy_timeout ist nicht anpassbar, das
  Concurrency-Limit ist die Lösung."
---

## Vorgehen

1. **Miss das Symptom.** Suche «database is locked» in den Host-Logs und zähle parallel aktive Agenten: sie brauchst du, um den gewählten Wert zu begründen und für den Vergleich nach der Änderung.
2. **Prüfe zuerst den Speicherplatz.** Ist er fast voll, melde es sofort: es verschärft die Locks und kann die eigentliche Ursache sein.
3. **Patche die Runtime nicht, um busy_timeout zu erhöhen.** Es ist eine feste Konstante (100 ms in der OpenCode-Runtime), ohne Variable oder Einstellung, daher geht die Änderung bei jedem Update verloren. Fasse das Binary nicht an.
4. **Frage das ok, bevor du die Installation änderst**, und erkläre in einer Zeile, was du tun wirst. Ohne ok stoppe beim Diagnose.
5. **Lies die Konfiguration.** Öffne `openbot-host-turn-limits-v1.json` in der Konfiguration des OpenBot-Hosts und notiere die aktuellen Werte der parallelen Turns (global und pro Agent).
6. **Mache sofort ein Backup:** `cp openbot-host-turn-limits-v1.json openbot-host-turn-limits-v1.json.bak`. Es dient der Wiederherstellung, falls der Dienst nicht mehr startet.
7. **Setze die Limits:** maximal 6 parallele Turns auf dem Server und 2 pro Agent. Grund: bei vielen simultanen Agenten erzeugen Spitzen Hunderte Locks; 6 kappt sie, ohne die Routinen zu stoppen, die höchstens in der Warteschlange warten. Ändern sich Agentenzahl oder Last, passe die Werte an und halte ein Verhältnis von etwa 3:1 zwischen Server-Limit und Agenten-Limit.
8. **Validiere die Datei vor dem Anwenden:** `jq . openbot-host-turn-limits-v1.json > /dev/null`. Ein kaputtes JSON verhindert den Start.
9. **Starte OpenBot neu oder lade es neu,** falls die Konfiguration beim Start gelesen wird, und prüfe dann mit `pgrep`/`ps`, dass die Prozesse aktiv sind.
10. **Prüfe die Logs nach der Änderung:** es dürfen keine neuen «database is locked»-Fehler auftauchen.
11. **Prüfe nach 24 Stunden erneut.** Kehren die Locks zurück, schlage einen Runtime-Patch oder ein Upstream-Update mit Lock-Retry vor; erhöhe busy_timeout nicht von Hand.
12. **Auto-Neustart bei Inaktivität (falls separat verlangt):** prüfe `scripts/watch-idle-update.sh`; es muss zwei aufeinanderfolgende Checks mit null Turns abwarten, per HomeCloud aktualisieren und nach 24 Stunden oder wenn nichts zu installieren ist, herunterfahren. Das ist ein eigener Eingriff getrennt von den Concurrency-Limits: verwechsle sie nicht.

## Gewünschte Form des Ergebnisses

Antworte auf Italienisch, kurz. Gib pro Punkt den Status (erledigt oder blockiert) an und was der Nutzer braucht. Hast du eine Datei geändert, schreibe Name, Werte vor → nach und wo das Backup liegt. Verlangt ein Eingriff Zahlungen oder ist er irreversibel, stoppe und frage. Klebe keine Schlüssel, Token oder Geheimnisse in die Antwort.

## Prüfung

- `jq . openbot-host-turn-limits-v1.json` endet ohne Fehler.
- Die OpenBot-Prozesse sind aktiv.
- Keine neuen «database is locked» in den Logs direkt nach der Änderung und nach 24 Stunden.
- Das Backup ist vorhanden und wiederherstellbar.
- Falls verlangt, ist der Inaktivitäts-Watcher aktiv und im Log bestätigt.