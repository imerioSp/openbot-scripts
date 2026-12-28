---
name: OpenBot-Speicher verschieben
description: "Verschiebt den OpenBot-Speicher sicher auf einen anderen Datenträger:
  beendet die Prozesse, prüft die Kopie, benennt den alten Ordner um und erstellt eine
  Junction, und bestätigt den tatsächlichen Pfad, bevor das Ergebnis gemeldet wird."
---

# OpenBot-Speicher verschieben

## Vorgehen
1. **Prüfe die Kopie.** Kopiere die Daten auf den neuen Datenträger mit `robocopy $old $new /E /XD .venv node_modules`, nachdem du `$old = Join-Path $env:USERPROFILE 'OpenBot'` und `$new = 'F:\OpenBot'` gesetzt hast. Schließe nur wiederverstellbare Caches aus. Prüfe den Exitcode: `<8` bedeutet Erfolg, `>=8` nicht. Vergleiche Anzahl und Größe der Dateien. Entscheidung: Wenn Dateien fehlen oder der Code `>=8` ist, nicht umbenennen; Kopie wiederholen. Regel: Eine unvollständige Kopie verursacht Datenverlust, weil der alte Pfad nach dem Wechsel nicht mehr gelesen wird.
2. **Beende die Prozesse.** Führe `Get-Process OpenBot,opencode,opencode-pty -ErrorAction SilentlyContinue` aus. Beende OpenBot von außen (Beenden) und warte mindestens 30 Sekunden. Entscheidung: Wenn der aktuelle Prozess `opencode` oder `OpenBot` ist, nicht von innen fortsetzen; die Session würde vor dem Wechsel abbrechen. Lass die Schritte von einem externen Skript oder beim Neustart ausführen. Regel: Offene Dateien blockieren Umbenennung und Junction.
3. **Prüfe den Zustand.** Führe `$p = Join-Path $env:USERPROFILE 'OpenBot'; Test-Path $p; Get-Item $p | Select-Object FullName,LinkType,Target; fsutil reparsepoint query $p` aus. Entscheidung: Ist es bereits eine Junction auf den neuen Pfad, halte an; existiert `OpenBot.old`, prüfe, dass es ein Backup ist; existiert der neue Pfad nicht oder ist er leer, halte an.
4. **Benenne den alten Ordner um.** Führe `Rename-Item $p 'OpenBot.old'` aus. Bei Access Deniedkehre zu Schritt 2 zurück: Ein Prozess hält die Dateien noch offen.
5. **Erstelle die Junction.** Führe `New-Item -ItemType Junction -Path $p -Target $new` aus. Regel: Nutze eine Junction, keine normale Kopie, damit der Windows-Pfad gültig bleibt und die Daten auf dem neuen Datenträger liegen.
6. **Prüfe den tatsächlichen Pfad.** Führe `Get-Item $p | Format-List FullName,LinkType,Target; fsutil reparsepoint query $p; Get-ChildItem $p | Measure-Object` aus und vergleiche mit `$new`. Regel: Erkläre den Wechsel nicht allein deshalb als erledigt, weil der Befehl keinen Fehler lieferte; die Kopie kann unvollständig sein oder der Pfad kann noch ein normaler Ordner sein.
7. **Wieder öffnen und prüfen.** Öffne OpenBot und kontrolliere Chats, Agents, Memories, Downloads und Shared. Lösche das Backup erst danach mit `Remove-Item (Join-Path $env:USERPROFILE 'OpenBot.old') -Recurse -Force`.
8. **Referenzen aktualisieren.** Suche den alten Pfad in Skripten, Konfigurationen und Umgebungsvariablen und ersetze ihn durch den neuen. Regel: Eine alte Referenz holt die Daten zurück auf das lokale Laufwerk und erzeugt zwei divergente Kopien.

## Wie der Nutzer das Ergebnis will
Antworte auf Italienisch, in einer einzigen kurzen Nachricht: **Aktiver Pfad**, **Echte Daten**, **Prüfergebnis**. Wenn etwas blockiert ist, sage es klar und nenne den nächsten Schritt.

## Abschlussprüfung
- `LinkType` ist `Junction` und `Target` ist der neue Pfad.
- Anzahl und Größe der Dateien zwischen Backup und neuem Pfad konsistent.
- OpenBot öffnet sich wieder und sieht Chats, Agents, Memories und Downloads.
- Kein Prozess und kein Skript verwendet noch den alten Pfad.
