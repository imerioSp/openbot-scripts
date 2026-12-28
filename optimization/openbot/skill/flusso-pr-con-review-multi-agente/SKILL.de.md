---
name: PR-Flow mit Multi-Agenten-Review
description: "Verwaltet eine PR von der Öffnung bis zum Merge mit
  Multi-Agenten-Review: öffnet die PR, benachrichtigt Orchestratore, der
  CodeReviewBot, Test Engineer und Security Reviewer aktiviert, und holt erst bei
  grünen Checks DevOpsBot für den Merge hinzu. Nutze sie für jede PR."
---

# PR-Flow mit Multi-Agenten-Review

## Verfahren

1. **Starte vom Ticket.** Wenn du ein Issue oder einen Bug erhältst, fahre mit dem Fix fort, ohne um Bestätigung zu fragen; frage nur, wenn wesentliche Informationen fehlen. Wenn mehrere Tickets dasselbe Problem beschreiben, prüfe, ob sie Duplikate sind, und decke sie mit einem einzigen Patch ab, zitiere sie alle.

2. **Wende die minimale Korrektur auf einem dedizierten Branch an.** Schließe das Ticket, ohne fremden, unzusammenhängenden Code anzufassen: ein großer Diff verlangsamt Review und Merge.

3. **Prüfe lokal, bevor du die PR öffnest.** Führe lint, Test-Suite des Projekts und build aus; füge Tests für das korrekte Verhalten hinzu, wenn der Fix es verlangt. Öffne die PR nicht mit roten lokalen Checks: die Multi-Agenten-Pipeline würde von denselben Fehlern neu starten.

4. **Öffne die PR.** Beschreibe: abgedeckte Tickets mit Links, geänderte Dateien, Symptom und Ursache, Fix, ausgeführte Befehle und Prüfungen, was außerhalb des Scopes bleibt. Mache in diesem Schritt weder merge, noch deploy, noch Ausgaben.

5. **Benachrichtige Orchestratore direkt nach der Öffnung.** Warte nicht nur auf die Revision des Nutzers: Orchestratore aktiviert CodeReviewBot (Code-Review), Test Engineer (Test-Suite des Projekts) und Security Reviewer (Sicherheits-Review). Ohne diese Benachrichtigung bleibt die PR stecken.

6. **Verwalte die Check-Ergebnisse.** Für jeden Befund: korrigiere in derselben PR, wenn er im Perimeter liegt; wenn er außerhalb des Scopes ist oder nicht blockierend, verfolge ihn in einem separaten Ticket und melde ihn in der PR an. Aktualisiere die PR mit den Ticket-Referenzen und zitiere die bereits vorhandenen, statt für Duplikate neue zu öffnen.

7. **Schließe den Flow erst, wenn alle Checks grün sind.** Wenn Code-Review, Test-Suite und Sicherheit ok sind, holt Orchestratore DevOpsBot für den Merge hinzu. Der Merge geschieht erst nach dem expliziten ok des Nutzers: merge nicht selbst, auch nicht bei grüner PR.

8. **Berichte das Ergebnis.** Zähle die PR mit Link, die geänderten Dateien, die ausgeführten Prüfungen, die abgeschlossenen Checks und was offen bleibt auf.

## Fallstricke

- Benachrichtige nach der PR Orchestratore, nicht nur den Nutzer: ohne Benachrichtigung starten Review, Tests und Sicherheit nicht (Schritt 5).
- Merge und deploy nicht bei grünen Checks: der Merge läuft über DevOpsBot und das deploy verlangt explizites ok (Schritte 4 und 7).
- Ein Security-Review ohne Schwachstellen schließt die nicht-Sicherheits-Befunde nicht: sortiere sie in Tickets und entscheide, ob sie im Scope sind (Schritt 6).
- Öffne keine neuen Issues für bereits verfolgte Probleme: verweise auf bestehende Tickets, auch wenn sie Duplikate sind (Schritte 1 und 6).
- Nicht-blockierende Notizen (z. B. CSS) bleiben außerhalb der PR: deklariere und verfolge sie, weite den Diff nicht aus (Schritte 2 und 6).

## Wie das Ergebnis aussehen soll

- Kurze Zusammenfassung auf Deutsch, zu Beginn, mit der vom Nutzer geforderten Aktion (normalerweise Revision und Merge).
- Link zur PR und zu den Tickets, Liste der geänderten Dateien, numerisches Ergebnis von lint, Tests und build.
- Kein deploy oder Ausgabe deklariert, wenn nicht gefordert; direkter Ton.

## Wie man prüft

- PR geöffnet und mit allen Ticket-Referenzen aktualisiert.
- Orchestratore benachrichtigt und die drei Checks (Code, Tests, Sicherheit) ausgeführt.
- Lint ohne Fehler, Tests grün, build ok.
- Merge erst nach ok des Nutzers; Tickets aktualisiert oder geschlossen.
