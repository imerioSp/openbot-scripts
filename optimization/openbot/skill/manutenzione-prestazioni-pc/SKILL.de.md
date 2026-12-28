---
name: PC-Leistungs Wartung
description: "Führt die Leistungswartung des Windows-PCs aus: misst RAM und Platz auf C und F, identifiziert das physische Laufwerk hinter jedem Buchstaben, bereinigt nur temp und regenerierbare Cache und verschiebt nach F nur kalte Daten, lässt eine Junction zurück und verifiziert die Kopie. Berührt keine laufenden Daten, keine Systemdateien und nicht die microSD E; das Pagefile bleibt auf C. Nutze sie, wenn Platz geschaffen oder RAM und Laufwerke geprüft werden müssen, auch als periodische Routine."
---

# PC-Leistungs Wartung

## Vorgehen

1. **Miss C und F und identifiziere die Laufwerke.**
```powershell
$os = Get-CimInstance Win32_OperatingSystem
[math]::Round($os.TotalVisibleMemorySize/1MB,2)  # RAM totale GB
[math]::Round($os.FreePhysicalMemory/1MB,2)      # RAM libre GB
Get-Volume -DriveLetter C,F | Select DriveLetter,FileSystemLabel,Size,SizeRemaining
Get-Process | Sort WorkingSet64 -Descending | Select -First 10 Name,@{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
Get-Volume -DriveLetter F | Get-Partition | Get-Disk | Select Number,FriendlyName,BusType
```
- Lies und miss E nicht: es ist eine microSD, jeder Zugriff verbraucht sie und verlangsamt sie.
- Prüfe vor dem Verschieben von Daten auf ein anderes Laufwerk, welches physische Laufwerk hinter dem Buchstaben liegt: F kann ein virtuelles Laufwerk sein, dessen Datei auf der microSD liegt, sehr langsam und mit Verschleißrisiko.
- Registriere die Anfangswerte vor jeder Änderung, um den freigegebenen Platz zu berechnen.

2. **Identifiziere die Kandidaten.**
- Bereinigung: `$env:TEMP`, `C:\Windows\Temp`, Cache von Browsern und Tools, Paket-Cache, Vorschauen, bereits installierte Updates. Nur regenerierbarer Inhalt.
- Verschieben nach F: nur kalte Daten, also Archiv, Backup, alte Dokumente und bereits geladene Installer, die kein Prozess nutzt.
- Verschiebe niemals Cache, temp, Browserprofile, installierte Programme oder Pagefile nach F: das Pagefile bleibt auf C.
- Nicht anfassen: laufende OpenBot-Daten, Systemdateien, installierte Programme, Treiber, persönliche Daten, Laufwerk E.
- Ist eine Datei gesperrt oder gehört zu einem aktiven Prozess, überspringe sie: erzwungenes Löschen korrumptiert den Zustand der Anwendung.

3. **Bereinige.**
- Schließe oder bitte, unnötige Apps zu schließen.
- Nutze `Remove-Item -Recurse -Force -ErrorAction SilentlyContinue` nur innerhalb der identifizierten temp/cache-Ordner.
- Nutze `-Force` nicht auf Systemordnern oder ungeprüften Pfaden.
- Prüfe das Ergebnis und summiere die freigegebenen Bytes.

4. **Verschiebe nach F nur kalte Daten, mit Junction.**
- Bestätige, dass der Ordner nicht von einem aktiven Prozess genutzt wird: ist er in Nutzung, stoppe die Kopie und lasse alles unversehrt, statt zu erzwingen.
- Prüfe, dass F genügend freien Platz hat.
- Berechne die Größe: `Get-ChildItem <src> -Recurse -Force | Measure-Object Length -Sum`.
- Kopiere unter Erhalt der Attribute: `robocopy <src> <dst> /E /COPY:DAT /DCOPY:DAT /R:1 /W:1`.
- Verifiziere Anzahl der Dateien und Gesamtgröße (oder Hash) zwischen Quelle und Ziel. Weichen sie ab, stoppe und lasse alles wie es ist: ohne identische Kopie kannst du nicht zurück.
- Benenne das Original in `<nome>.old` um und erzeuge den Link: `New-Item -ItemType Junction -Path <src> -Target <dst>`.
- Prüfe, dass der Originalpfad funktioniert und die Daten lesbar sind.
- Lösche `.old` erst nach dem OK des Nutzers: es ist das Sicherheitsnetz.

5. **Protokoll und Zusammenfassung.**
- Schreibe das Detail (Anfangs- und Endwerte, Aktionen, Fehler) ins Log auf F und wiederverwende die vorhandene Datei, wenn es eine gibt.
- Schreibe keine Zugangsdaten, Schlüssel oder persönlichen Daten ins Log.
- Sende genau eine kurze Nachricht: RAM gesamt und frei, freier Platz auf C und F, freigegebener Platz, was verschoben oder übersprungen wurde.

6. **Neustart.**
- Ist ein Neustart nötig, schlage ihn vor und erkläre warum: starte nicht allein neu, weil du sonst die Arbeit des Nutzers unterbrichst.
- Lies nach dem Neustart das Log und bestätige das Ergebnis, bevor du die Arbeit als abgeschlossen erklärst.

7. **Wiederkehr, nur auf Anfrage.**
- Registriere einen geplanten Task alle 12 Stunden, z. B. mit `Register-ScheduledTask` und `New-ScheduledTaskTrigger -Once ... -RepetitionInterval (New-TimeSpan -Hours 12)`, mit angepassten Rechten.
- Lass das Skript nicht-interaktiv laufen und mit Log auf F.
- Prüfe am Ende mit `Get-ScheduledTask` und `Get-ScheduledTaskInfo`, dass der Task existiert und das Ergebnis `0` ist.

## Wie das Ergebnis gewünscht ist
- Nur eine kurze Nachricht auf Italienisch: gemessene Werte, freigegebener Platz, gemachte Aktionen und übersprungene Dinge.
- Das technische Detail bleibt im Log auf F.
- Keine irreversible Änderung ohne OK: kein automatischer Neustart, kein Löschen der Kopie `.old`.
- Auf F nur kalte Daten; lebende Daten und Pagefile bleiben auf C.
- E immer ausschließen.

## Prüfung
- Lies das Log erneut und prüfe, dass es keine Fehler enthält.
- Prüfe, dass jede Junction auf das Ziel zeigt und der Originalpfad zugänglich ist.
- Vergleiche RAM und freien Platz auf C und F erneut: die Differenz muss dem Bericht entsprechen.
- Ist ein Schritt fehlgeschlagen, erkläre ihn und lasse das System im vorherigen Zustand.