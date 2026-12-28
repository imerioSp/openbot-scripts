---
name: npm-Installationen unter Windows
description: Installiert npm-Pakete unter Windows und umgeht dabei die Blockade der
  PowerShell-Ausführungsrichtlinie mit npm.cmd, während package.json und
  package-lock.json aktualisiert werden.
---

# npm-Installationen unter Windows

## Wann verwenden
Wenn du npm-Abhängigkeiten unter Windows installieren oder aktualisieren musst und der Befehl `npm` an der PowerShell-Ausführungsrichtlinie scheitert, auch mit Administratorrechten.

## Vorgehen
1. Wechsle in den Projektordner (Ziel-Repo).
2. Nutze immer `npm.cmd` statt `npm`:
   - normale Abhängigkeit: `npm.cmd install <paket>`
   - devDependency: `npm.cmd install <paket> --save-dev`
   - spezifische Version: `npm.cmd install <paket>@<version>`
3. Warte auf den Abschluss und prüfe, dass `package.json` und `package-lock.json` aktualisiert sind.
4. Kontrolliere die Installation mit `npm.cmd ls <paket>` oder durch Inspektion von `node_modules`.

## Regeln
- Nutze den Standard-`npm`-Befehl nicht, wenn die PowerShell-Policy ihn blockiert; verwende direkt `npm.cmd`.
- Ändere keine Zugangsdaten oder Konten; beschränke dich auf Installation und Aktualisierung der Manifeste.
- Vorhandene Schwachstellen werden nicht angefasst, außer auf ausdrückliche Anfrage.

## Prüfung des Ergebnisses
- Das Paket taucht in `package.json` auf (und in `devDependencies`, wenn gewünscht).
- `package-lock.json` ist aktualisiert.
- `npm.cmd ls <paket>` bestätigt die installierte Version.