---
name: E2E Playwright mit PostgreSQL
description: Führt End-to-End-Tests mit Playwright an einer App aus, die
  PostgreSQL und eine Admin-Session benötigt, und nutzt dabei den gemeinsamen
  Cluster pgtest sowie eine dedizierte Datenbank nur mit Fake-Daten. Zu nutzen,
  wenn E2E-Tests fehlschlagen oder mangels Datenbank oder Admin-Login nicht
  starten, oder wenn eine PR geprüft wird, die authentifizierte Abläufe berührt.
---

# Vorgehen

## 1. Umgebung vorbereiten
- Prüfe die Projekt-Befehle (package.json, Makefile, CI) und nutze die vorgesehenen für Unit, Lint, Typecheck und Build.
- Lies `/data/tools/pgtest/README.md`, bevor du den Cluster anfasst.
- Nutze eine lokale Preview (`astro preview`, `next dev/start` auf lokalem Build, `vercel preview`) oder ein Vercel-Deployment vom Typ Preview.
- Regel: Öffne niemals Produktions-Domains; fehlt eine Preview, melde es und überspringe den Browser-Test.

## 2. Gemeinsamen Cluster starten
- `pgtest status`.
- Wenn er aus ist: `pgtest start`.
- Notiere den Initialzustand: er wird für die finale Bereinigung gebraucht.
- Verbindung: `postgresql://postgres:<password>@127.0.0.1:5433/<db>`.
- Regel: Wiederverwende nicht die Datenbank anderer Agenten, weil sich die Tests gegenseitig kontaminieren; erstelle eine dedizierte Datenbank.

## 3. Dedizierte Datenbank erstellen
- `createdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- Befülle sie mit Seed oder Fixtures nur mit Fake-Daten.
- Regel: Keine Produktions-, personenbezogenen Daten oder echten Zugangsdaten, weil die Datenbank gemeinsam und temporär ist.

## 4. Admin-Session konfigurieren
- Erzeuge einen bcrypt-Hash für das Test-Admin-Passwort und trage ihn in Seed oder Datenbank ein.
- Prüfe die Verbindung der App zur Datenbank, bevor du dem Login nachspürst.
- Regel: Wenn der Admin-Login fehlschlägt, prüfe zuerst korrekte Datenbank und gültigen bcrypt-Hash, denn die Session ist nicht das Problem, wenn beides stimmt; umgehe die Authentifizierung der App nicht.

## 5. App lokal starten
- Richte die App über eine Umgebungsvariable auf die dedizierte Datenbank (z. B. `DATABASE_URL`).
- Warte, bis Port oder Healthcheck antworten, bevor du Playwright startest.
- Regel: Ändere keine Produktionslogik, außer das Minimalste, damit der Code testbar wird.

## 6. E2E ausführen
- Smoke: `npx playwright test <spec-smoke> --project=chromium`.
- Gezielter Spec: `npx playwright test <spec> --project=chromium`.
- Um Flaky auszugrenzen: `npx playwright test <spec> --repeat-each=3`.
- Speichere die Logs in einem temporären Ordner (`--reporter=list` oder Ausgabe in Datei).
- Für 401-Flüsse prüfe: Re-Login-Dialog, Entwurf und Auswahl erhalten, echter Re-Login.
- Regel: Nutze Chromium wie in CI, weil andere Engines im Job fehlen können.
- Für iPhone-Tests mit WebKit nutze den Wrapper, der Xvfb setzt und `headless: false` lässt, denn ohne Display startet der Browser nicht.

## 7. Bereinigung
- Stoppe die App.
- `dropdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- `pgtest stop` nur, wenn der Cluster vor dem Run aus war; sonst lass ihn laufen.
- Regel: Stoppe keinen bereits aktiven Cluster, weil du damit die Arbeit anderer Agenten unterbrichst.

# Ergebnis
- Report pro Ticket oder Projekt: PASS/FAIL, ausgeführter Befehl, Testzahl, wesentliche Evidenz und Logs.
- Wenn ein Test rot ist, melde den fehlgeschlagenen Befehl und die wesentliche Ausgabe, ohne stillschweigend weiterzumachen.
- Kein Merge, Deployment, PR oder Issue ohne ausdrückliches OK.
- Wenn nichts zu melden ist, nutze `routine_no_update`.

# Prüfung
- Der gezielte Spec besteht 3 von 3 ohne Flaky.
- Die dedizierte Datenbank ist gelöscht und der Cluster ist im Initialzustand.
- Der Report nennt Links zu Logs oder PR und die Zahl der grünen Tests.
