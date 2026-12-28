---
name: Headless-Visuellprüfung
description: Führt eine visuelle Prüfung (Screenshot, Layout, Klick) in automatischen
  Läufen durch, wenn der Headless-Browser fehlt. Nutze sie in Routinen oder Jobs ohne
  Nutzer, wenn eine Seite geprüft werden muss, aber « kein Headless-Browser verfügbar »
  gemeldet wird.
---

# Headless-Visuellprüfung

Ziel: eine Seite in einem automatischen Lauf wirklich prüfen oder klar sagen, dass es nicht
möglich war.

## Bevor du aufgibst

1. Suche die bereits auf der Maschine vorhandenen Browser: `ls /data/OpenBot/Shared/ms-playwright` und `which google-chrome chromium chromium-browser`.
2. Setze den gemeinsamen Pfad statt neu herunterzuladen:
   `export PLAYWRIGHT_BROWSERS_PATH=/data/OpenBot/Shared/ms-playwright`
   Ist Playwright installiert, versuche es erneut mit `npx playwright screenshot <url> out.png` oder einem kurzen Skript.
3. In einer interaktiven Session bevorzuge die Tools `openbot_browser` (open, snapshot, screenshot): sie haben das Profil bereits zugänglich.
4. In einer Routine ohne Browser: probiere die Befehlszeile; fehlt er noch immer, stoppe bei einer statischen Prüfung (HTML/CSS, Links, Text) und erkläre, dass die visuelle Prüfung nicht stattfand.

## Regeln

- Installiere keinen Browser und keine Pakete in einer Routine ohne Freigabe: es ist ein großer Download.
- Sage nicht « Seite geprüft », wenn du keinen Screenshot oder kein echtes DOM hast.
- Speichere den Screenshot in einer Datei mit klarem Pfad und hänge die Datei bei, wenn du kannst.
- Ein Sandbox- oder Zertifikatsfehler wird gemeldet, nicht umgangen.

## Überprüfung

- Die Screenshot-Datei existiert, öffnet sich und zeigt die erwartete Seite.
- Der Bericht nennt: URL, was zu sehen war, die Screenshot-Datei oder den genauen Grund, warum es nicht möglich war.
