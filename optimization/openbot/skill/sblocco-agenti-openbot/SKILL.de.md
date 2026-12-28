---
name: OpenBot-Agents freischalten
description: "Hebt OpenBot-Agents, die durch einen internen Servicefehler festgefahren
  sind, wieder auf: prüfe zuerst lokale Fehler mit Configuratore, melde dann an die
  Plattform und bitte den Nutzer um einen Neustart, und führe zum Schluss die
  offenen Aufgaben erneut aus. Nutze es, wenn ein Agent 'Internal service failure'
  antwortet oder ein Turn aufgrund eines Servicefehlers fehlschlägt."
---

# OpenBot-Agents bei internem Servicefehler freischalten

## Wann verwenden
- Ein Agent ist `blocked` mit `Internal service failure`.
- Ein Turn ist wegen eines Speicher- oder Servicefehlers fehlgeschlagen und die Nutzeranfrage blieb unbeantwortet.
- Nicht für bereits bekannte lokale Konfigurationsfehler verwenden.

## Vorgehen
1. Notiere die offenen Aufgaben: blockierte Agents, fehlgeschlagene Turns, unbeantwortete Nutzeranfragen.
2. Bitte Configuratore, lokale Fehler auf dem Server zu prüfen. Warte auf die Antwort. Prüfe keine Logs und repariere den Service nicht selbst.
3. Wenn Configuratore lokale Fehler findet, lass sie ihn beheben oder den nächsten Schritt nennen; bitte nicht um einen Neustart, solange die Ursache nicht klar ist.
4. Wenn es keine lokalen Fehler gibt, teile dem Nutzer mit, dass es ein OpenBot-Servicefehler ist. Bitte ihn, das Problem dem Plattform-Team zu melden und den Service neu zu starten. Gib den Link https://github.com/openbot-hub/openbot/issues/new/choose und einen Bericht mit Fehler, betroffenen Agents, Configuratore-Prüfung und Timestamp.
5. Wenn der Nutzer es verlangt, kannst du zusätzlich bei Orchestratore Unterstützung anfragen, um den Block und mögliche Aktionen zu bestätigen.
6. Nach dem vom Nutzer gemeldeten Neustart sende Verifizierungsnachrichten an die blockierten Agents. Warte auf eine ausdrückliche Bestätigung; betrachte einen Agenten ohne Antwort nicht als freigeschaltet.
7. Bestätigt ein Agent, dass er freigeschaltet ist, führe die offenen Aufgaben sofort erneut aus. Sammle die Ergebnisse und melde alle manuellen Aktionen oder Grenzen.
8. Wenn niemand antwortet, informiere den Nutzer, dass der Service möglicherweise nicht wieder online ist, und warte auf Bestätigung oder eine neue Antwort.
9. Reperiere den Service nicht und die Logs nicht; ändere die Routines anderer Agents nicht ohne ausdrückliche Aufforderung.

## Überprüfung
- Jeder zuvor blockierte Agent hat geantwortet oder die offene Aufgabe ausgeführt.
- Die Ergebnisse werden mit Belegen und verbleibenden manuellen Aktionen gemeldet.
