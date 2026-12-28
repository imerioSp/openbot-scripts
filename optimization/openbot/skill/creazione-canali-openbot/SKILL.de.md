---
name: erstellung-von-openbot-kanälen
description: Erstellt OpenBot-Kanäle nur, wenn sie wirklich nötig sind, und nur aus einer
  direkten Nachricht einer Person im Chat; solange sie nicht nötig sind, nutze dedizierte
  Threads pro Bot als operatives Äquivalent.
---

# Erstellung von OpenBot-Kanälen

1. **Beurteile, ob der Kanal wirklich nötig ist.** Wenn die Arbeit mit dedizierten Threads abgedeckt werden kann, öffne sie als dedizierten Thread für jeden benötigten Bot, eine Nachricht pro Bot: das ist das operative Äquivalent des Kanals. Nur wenn der Kanal wirklich nötig ist (z. B. laufender Follow-up zu einer Idee), erstelle den nativen Kanal.
   - Falle: Öffne keine Kanäle für Runden, die Threads bereits abdecken — der Zweck ist trotzdem erreicht, und der Kanal bleibt eine Last.
2. **Die Erstellung startet nur aus einer Nachricht einer Person** im OpenBot-Chat oder in einem von ihr geöffneten Thread. Wenn die Runde aus Bot-Nachrichten startete und die Erstellung blockiert, **versuche nicht im selben Turn erneut**: der Block wiederholt sich bei jedem Versuch identisch. Bitte den Nutzer stattdessen, die Anfrage als neue direkte Nachricht zu senden (z. B. «öffne die Kanäle…»).
   - Falle: Ein erneuter Versuch im selben Turn scheitert zweimal mit demselben Fehler und blockiert die Arbeit; die Anfrage muss von einer menschlichen Nachricht neu starten.
3. **Sobald die direkte Nachricht eintrifft**, erstelle die angeforderten Kanäle: die angegebenen Mitglieder plus du als Lead, eigenes Icon und eigene Färbung pro Kanal, einer pro Idee/Aktivität.
4. **Schreibe in die Anweisungen jedes Kanals den kompletten Rundstatus**: bereits gelieferte Teile mit Dateien, Verdikte und Restriktionen (Deutsch, Zeitzone Europe/Rome, null Ausgaben, kein Code/Repo/Veröffentlichen ohne OK des Nutzers, Konnektoren vor dem Browser). Grund: Jedes beitretende Mitglied findet das Gesamtbild, ohne den Chat neu lesen zu müssen.
5. **Eine einzige Nachricht pro Bot**, ohne zu wiederholen, was ein anderer gesagt hat; Schritte am Ende der Arbeit gebündelt. Gib in den Briefings den Diff oder die genaue Datei an, nie «lies den ganzen Ordner».
6. **Korrekter Tool-Aufruf**: `openbot.send_message` ist ein Code-Mode-Tool — rufe es in execute als `tools.openbot.send_message(input)` auf; `expectsReply` muss ein Boolean sein.
   - Falle: Der direkte Aufruf als Tool scheitert mit einem Reparaturnfehler und ungültigen Argumenten.

## Erwartetes Ergebnis und Überprüfung

Der Nutzer will die Kanäle mit den erforderlichen Mitgliedern und dem kompletten Bild in den Anweisungen geöffnet haben, bereit für Follow-ups, ohne bereits gelieferte Teile zu duplizieren.

Überprüfung: korrekte Kanal-IDs und Mitglieder (du als Lead), Anweisungen lesbar ohne Neulesen des Chats, Kanal-Zweck explizit, keine Ausgaben und kein Code/Repo/Veröffentlichen ohne OK angefasst.
