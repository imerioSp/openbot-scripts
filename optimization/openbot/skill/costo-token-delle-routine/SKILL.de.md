---
name: token-kosten-der-routinen
description: "Entscheidet, wo die Routinen eines Agenten laufen sollen, um die Token-Kosten
  zu senken: [redacted] Hauptchat, Thread und dedizierter Agent, unter Berücksichtigung von
  Senderechten und Thread-Bereinigung. Verwende sie, wenn eine Routine in einem längst langen
  Chat läuft oder wenn jemand fragt, ob ein dedizierter Agent sinnvoll ist."
---

# Token-Kosten der Routinen

## Verfahren
1. Sammle die Fakten vor der Empfehlung: notiere pro Routine Frequenz, was sie tun muss (Nachrichten an andere Agenten senden, Profile lesen, Transcripts lesen) und wo sie läuft (Hauptchat, Thread, dedizierter Agent).
2. Schätze die Kosten pro Run als Größe des Startkontexts: eine Routine im Hauptchat startet vom ganzen Chat, kostet also mehr, je größer der Chat wird, auch wenn die Routine wenig tut. Eine wöchentliche Routine in einem langen Chat kann mehr kosten als eine tägliche in einem kurzen Thread.
3. Bevor du einen neuen Agenten vorschlägst, werte `runIn: "thread"` aus: verschiebt die Routine in ihren eigenen Thread. Regel: bevorzuge den Thread, wenn Routinen nur laufen und Nachrichten senden sollen, denn ein neuer Agent erfordert Profil, Modell, MCP und Rechte zum Konfigurieren und Pflegen.
4. Prüfe die Rechte: wenn die Routine Nachrichten an andere Agenten senden muss, muss der Thread Senderechte haben; ohne sie läuft die Routine, liefert aber nichts. Prüfe, bevor du sagst, der Thread genüge.
5. Plane die Bereinigung: ein wiederverwendeter Thread wächst mit jedem Run und kostet wieder wie der Hauptchat. Regel: plane Rotation oder regelmäßige Thread-Bereinigung, sonst verpufft die Ersparnis.
6. Verringere zuerst Frequenz und Arbeitsumfang der Routine (Kadenz, Anweisungen), dann verschiebe: weniger Runs und kürzere Kontexte summieren sich. Schlage keinen dedizierten Agenten nur wegen der Frequenz vor.
7. Wenn die entscheidende Daten fehlt (wie lang der Chat wirklich ist, wie viele Tokens pro Run), frage nach diesen Daten statt zu raten.

## Ergebnis
- Eine einzige klare Empfehlung (Thread, dedizierter Agent oder belieassen, wo es ist) mit dem Grund in 3-5 Zeilen.
- Vorbehalte, die die Wahl ändern: Senderechte, Thread-Bereinigung, Modell-Quota.
- Der fehlende Datenpunkt, wenn die Wahl von einem unbekannten Wert abhängt.
- Schreibe auf Deutsch, knapp, ohne den Kontext zu wiederholen, den der Nutzer schon geliefert hat.

## Überprüfung
- Vergleiche nach der Verschiebung den Startkontext pro Run vorher und nachher (Thread-Größe gegen Hauptchat).
- Prüfe, dass die Routinen weiterhin Senderechte haben und der Thread ohne Bereinigung nicht wächst.
