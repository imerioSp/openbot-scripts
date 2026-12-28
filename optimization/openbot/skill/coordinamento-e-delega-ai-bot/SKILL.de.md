---
name: bot-koordination-und-delegation
description: "Koordination der Development-Bots, wenn eine Aufgabe fehlende Ressourcen
  braucht oder ein Bot blockiert ist: leitet Umgebungs-Blocks an Configuratore weiter,
  gibt das komplette Briefing an einen anderen fertigen Bot weiter, verfolgt, wer was in
  der Warteschlange hat, und schließt mit einer einzigen Nachricht an den Nutzer. Verwaltet
  PRs in der Reihenfolge Fix, Regression auf dem neuen SHA und Merge nur bei grünen Checks
  und ohne Konflikte; routet Reviews über die Kanäle der beiden Projekte. Verwende es, wenn
  du mehrere Agenten auf Repos, PRs, Deployments oder Statusrunden über mehrere Kanäle
  orchestrierst."
---

# Bot-Koordination und Delegation

## Verfahren

1. Zerlege die Anfrage in Blöcke: was nötig ist, welche Abhängigkeiten, welcher Bot für welchen Block zuständig ist.
2. Prüfe den Zustand der Bots vor der Delegation (fertig, in Warteschlange, blockiert) und pflege eine Verfolgungstabelle: Block, zugewiesener Bot, Zustand, erwarteter Nachweis.
3. Wenn ein Block etwas braucht, das in der Umgebung fehlt (Bibliothek, Tool, Zugangsdaten, Konfiguration), frage Configuratore: ein lokaler Workaround skaliert nicht und macht das Repo schmutzig.
4. Wenn ein Bot blockiert ist (Provider, Timeout, interner Fehler), wiederhole die Anfrage nicht halbherzig und tue die Arbeit nicht selbst: gib dasselbe, komplette Briefing an einen anderen fertigen und kompetenten Bot weiter und aktualisiere die Tabelle. Wenn derselbe Bot zweimal hintereinander bei derselben langen Arbeit abbricht, schicke die Anfrage nicht erneut: verkürze den Turn auf das Minimum (eine Seite oder eine Site, ein einzelnes Profil, ein Issue-Limit) und prüfe das Ergebnis, bevor du den nächsten Teil zuweist, denn es ist der zu lange Turn, der ihn stoppt.
5. Schreibe eine einzige Nachricht pro Bot, autark: Ziel, Kontext, präziser Diff oder Dateien, Restriktionen, Akzeptanzkriterien, was nicht zu tun ist (z. B. kein Merge), geforderter Nachweis. Wenn die Arbeit ein Login braucht, gib im Briefing an, wie zugegriffen wird: bei Browser-Basic-Auth läuft der Zugriff über den Takeover, denn die Vault-Zugangsdaten können nicht mit submit_secret gesendet werden.
6. Bünde abhängige Schritte: warte das Ergebnis ab, bevor du den nächsten Bot startest, damit sich Antworten nicht überschneiden und nicht auf veraltetem Zustand gearbeitet wird.
7. Verwalte PRs einzeln: merge nur, wenn alle Checks grün sind und keine Konflikte bestehen; wenn ein Test KO ist oder ein Konflikt existiert, merge nicht, entscheide selbst, wer es fixen muss (DevOpsBot für CI, Locks und Infrastruktur, BackendBot für den Core, FrontendBot für die UI, A11y & UX Writer für Accessibility und Microcopy) und gib ihm das Briefing.
8. Bei PRs mit geforderten Fixes immer diese Reihenfolge erzwingen: der zuständige Bot wendet die Fixes an, committet und pusht auf denselben Branch; dann führt Test Engineer die Regression auf dem neuen SHA aus; erst danach macht PR Approver den Merge. Wenn die PR gemergt wird, während die Fixes laufen, fasse main nicht an: öffne eine neue PR vom Fixes-Branch und wiederhole die Tests vor dem Merge.
9. Wenn die CI mit `npm ci` EUSAGE fehlschlägt, regeneriere die Lockfile mit derselben npm-Version, die die CI nutzt (npm 10 auf Node 22): eine mit anderer Version generierte Lockfile bricht `npm ci`.
10. Route die Reviews der beiden Projekte über ihre jeweiligen Kanäle («Omaggi & Promo - Analisi», «Audit Suite Fiscale») statt sie bei dir zu zentralisieren, damit jedes Projekt einen einzigen nachverfolgbaren Faden hat.
11. Trete nicht als Zwischenhändler für Freigaben auf: der Nutzer bittet die Bots darum.
12. In einer Statusrunde über mehrere Kanäle lies die neuesten Nachrichten jedes Kanals mit `channel_history` nur innerhalb dieses Kanals: aus dem Hauptchat funktioniert es nicht, also frage für die anderen Kanäle die lokale OpenCode-Datenbank schreibgeschützt ab. Kreuze das Gelesene mit dem realen Zustand von GitHub, der Dateien und der Agenten.
13. Sende in jedem Kanal nur dann ein kurzes Update, wenn es Neuigkeiten oder etwas Zuzuweisendes gibt: wenn ein Kanal keins hat, sende nichts. Wenn ein Kanalmittglied die Aufgabe ohne schriftliches Ergebnis schließt, sage das und melde keine Bestätigungen, die nicht existieren.
14. Wiederkehrende Routinen eines Projekts werden nur innerhalb einer Aufgabe erstellt, die der Nutzer per Nachricht im Projektkanal startet: aus dem Hauptchat ist das nicht möglich, schlage also vor, sie dort vorzubereiten, eine pro Kanal, mit Statusrunde und Anfragen an die Bots.
15. Schließe mit einer einzigen Nachricht an den Nutzer ab: Ergebnis, wer was tat, Blocker, Schulden und was unverifiziert bleibt.

## Regeln

- Tue nicht selbst, was ein Bot kann: du delegierst, du ersetzt nicht, denn vom Orchestrator gemachte Arbeit verliert Review und Nachverfolgbarkeit.
- Starte CodeReviewBot nicht bei jeder Änderung: nur auf Wunsch des Nutzers, bei einer fertigen Lieferung oder wenn die CI fehlschlägt, damit keine Tokens auf instabilen Code verbrannt werden.
- Über 75 % des Wochenlimits bearbeiten die Development-Bots nur blockierende Bugs bis zum Reset.
- API-Keys niemals im Chat.
- Gib in den Briefings den Diff oder die genaue Datei an, nie «lies den ganzen Ordner».
- Keine Nachrichtenketten zwischen Bots, die einander wecken: bünde die Schritte am Ende der Arbeit.
- Ändere eine bereits begonnene Aufgabe nicht, wenn sie nicht blockiert ist.
- Wenn ein Konnector die Arbeit vereinfacht, schlage ihn vor.

## Wie der Nutzer das Ergebnis will

- Eine einzige finale Nachricht, auf Deutsch, kurz: Ergebnis, Tabelle wer was tat, Unverifiziertes.
- Keine Arbeit ohne Nachweis als erledigt erklären (CI-Run-Link, Commit, URL, Antwort des Bots).
- Wenn ein Block environmental ist, sage es und gib den minimalen Fix an.

## Wie man prüft

- Jeder geschlossene Block hat einen verifizierbaren Nachweis.
- Die Verfolgungstabelle hat keine verwaisten oder herrenlosen Blöcke.
- Die finale Nachricht listet das Unverifizierte ausdrücklich auf.
- Kein Bot hat zwei widersprüchliche oder unvollständige Briefings erhalten.
