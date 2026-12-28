---
name: PR-Regressionsprüfung
description: "Prüft eine PR lokal vor dem Merge: Checkout des SHA, Installation der
  Abhängigkeiten, lint/test/build des Projekts, Prüfung der Abdeckung der betroffenen
  Feature und Bericht Status/Result/Evidence. Nutze sie, wenn du gebeten wirst, eine PR
  oder eine Regression auf einem Branch zu prüfen."
example-prompt: Prüfe die Regression der PR #123 am neuen SHA und sag mir, ob sie grün ist.
---

# PR-Regressionsprüfung

## Vorgehen

1. **Sammle die PR-Daten.** Notiere Repo, PR-Nummer, Branch, Head-SHA, betroffene Dateien und Zweck. Fehlt der SHA, lies ihn aus der PR (GitHub/API) und arbeite mit genau diesem, nicht mit einem älteren Commit.
2. **Bereite einen sauberen Checkout vor.** Klone oder aktualisiere das Repo in `/tmp/opencode/<repo>` (oder einem dedizierten temporären Ordner). Checke den Branch/SHA der PR aus. Arbeite nicht auf schmutzigen Kopien, die für anderes benutzt werden.
3. **Installiere und leite die Befehle ab.** Lies `package.json`, `Makefile`, CI oder README für die echten lint-, test- und build-Befehle. Nutze die Projekt-Befehle (z. B. `npm ci`, `npm run lint`, `npx vitest run`, `npm run build`), keine erfundenen Befehle.
4. **Prüfe die Feature-Abdeckung.** Vergleiche die von der PR betroffenen Dateien mit den existierenden Tests. Ist die Feature/der Fix nicht abgedeckt, füge nur Tests hinzu oder aktualisiere sie (keine Produktionslogik). Ist die Abdeckung ausreichend, führe die existierenden Tests aus.
5. **Führe die Prüfungen aus.** Starte lint, Test und Build (und Typecheck, wenn vorgesehen). Melde die exakte Zahl (z. B. 227/227, 34 Dateien) und das Ergebnis von lint/build. Fehlschlägt ein Befehl, melde Befehl, wesentliche Fehlermeldung und ob der Fehlschlag am Code oder an der Umgebung liegt.
6. **Spezifische Checks des Fixes.** Prüfe den gemeldeten Fall ausdrücklich (z. B. doppeltes Event, Widerruf der Einwilligung, 401-Status, Grenzfall des Bugs). Ein allgemeines Grün genügt nicht, wenn der PR-Fall nicht ausgelöst wurde.
7. **Aufräumen und Grenzen.** Kein Merge, kein Deploy, keine Produktionsänderungen. Du darfst nur neue oder geänderte Testdateien pushen, und erst nach Prüfung, dass der diff nur Tests enthält. Ist kein Push nötig, lasse den Checkout in /tmp.

## Ergebnis

Antworte mit:
- **Status:** grün/rot/blockiert.
- **Result:** was geprüft wurde (lint/test/build, Abdeckung des PR-Falls).
- **Evidence:** Repo/PR/SHA, Befehle, Zahlen, betroffene Testdateien.

Kein lautes Log, kein Merge/Deploy, keine Issue ohne ausdrückliche Aufforderung.

## Überprüfung

- Der geprüfte SHA stimmt mit dem Head der PR überein.
- Die gemeldeten Befehle sind die tatsächlich ausgeführten.
- Die Testzahl ist explizit und der Bugfall ist abgedeckt oder begründet nicht abgedeckt.
- Keine Produktionsdatei geändert/gepusht.
