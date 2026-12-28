---
name: Smoke-Test-Preview
description: Führt einen wiederverwendbaren Smoke-Test auf einer Preview oder einer
  frisch deployten Site aus (HTTP, Redirects, Assets, Konsole, Mobil mit echtem
  WebKit für iPhone). Nutze ihn vor einem Merge oder nach einem Deploy, wenn eine
  schnelle, wiederholbare Prüfung nötig ist.
---

# Smoke-Test-Preview

## Input
URL der Preview oder der Site. Wenn sie nicht angegeben ist, nimm die des jüngsten Deploys.

## Skript
1. Wiederverwende die Smoke-Skripte, die schon im Repo liegen; fehlen sie, schreibe sie
   in `scripts/` des Repos, nicht in temporäre Dateien, damit die Checks in der CI
   wiederholbar bleiben.
2. Lies die Skripte vor der Ausführung noch einmal:
   - normalisiere die Sitemap-URLs mit und ohne Schluss-Slash, denn eine der beiden Formen
     kann mit 404 antworten;
   - behandle leeren oder korrupten Katalog als gültiges Ergebnis, denn der Crash verbirgt
     den wahren Zustand;
   - stelle die Testdaten exakt wieder her (Backup vorher, Wiederherstellung danach), denn
     die Preview teilt die Daten;
   - nutze keine festen temporären Pfade, denn sich überlagernde Ausführung überschreibt sich.
3. Teste die Skripte auf der Preview und korrigiere nur die Skripte, nicht das Produkt.
4. Dokumentiere die Befehle im README und committe die Skripte für die CI ins Repo.

## HTTP-Checks
1. Status der wichtigsten Seiten: Home, Login, eine interne Seite, sitemap.xml, robots.txt.
2. Kein unerwarteter Redirect; folge der Kette und notiere jeden Sprung.
3. Wichtigste Assets: CSS, JS, Bilder und Fonts antworten 200 und aus derselben Umgebung.
4. Wesentliche Header: content-type, Cache, Basis-Sicherheit. Melde Mixed Content.
5. Kein 5xx und kein 404 auf den URLs aus der Sitemap.

## Browser-Checks
1. Öffne die Preview mit `openbot_browser` und mache einen Snapshot.
2. Konsole: neue Fehler und Warnungen. Network: fehlgeschlagene oder blockierte Requests.
3. Teste den Hauptfluss nur lesend: Home, Navigation, Suche, Formular ohne Absenden.
4. Mobile-Viewport 390x844: Menü, Text und CTA bleiben nutzbar; Screenshot.
5. Für Mobile-Checks auf iPhone nutze die echte WebKit-Engine mit dem Wrapper
   `pw-webkit`, nicht die Emulation in Chromium, denn nur WebKit reproduziert die Safari-
   Engine; betrachte das Chromium-Ergebnis nur als Hinweis.
6. Startet WebKit nicht, führe `sh /data/tools/playwright/fix-webkit-libs.sh` aus
   (idempotent) und prüfe, dass eine `https`-Seite lädt: TLS braucht die Symlinks
   `libcrypto`/`libssl` aus `pwlibs`. Erkläre einen Browser nicht ohne echte Prüfung für
   «nicht verfügbar».
7. Bezahle nichts, sende nichts, lösche nichts und ändere keine echten Daten.

## Output
Eine kurze Tabelle: `check | Ergebnis PASS/FAIL/BLOCKED | Beleg`.
Schließe mit: was Merge oder Deploy blockiert, was nur eine Warnung ist und dem nächsten
Schritt.
Wenn alles besteht, eine Zeile: `Smoke-Test PASS auf <URL> um <Zeit>`.

## Überprüfung
- Jeder FAIL hat URL, Schritte zur Reproduktion und Screenshot oder Logzeile.
- Die BLOCKED nennen, was fehlt (Zugang, Umgebung, Daten).
- Erkläre kein PASS, ohne die Seite wirklich geöffnet zu haben.
- Für iPhone-Checks hänge den von `pw-webkit` erzeugten Screenshot an und nenne die
  verwendete WebKit-Engine-Version.
