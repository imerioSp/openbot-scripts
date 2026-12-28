---
name: Sichere Bereinigung alter Dateien
description: Schafft Platz auf einem Linux-Server frei, indem es sicher Ordner und
  Caches löscht, die mindestens 5 Tage alt sind, sowie die wichtigsten bereits
  gepushten und wiederherstellbaren Git-Checkouts. Nutze es, wenn die Platte voll
  ist oder für eine regelmäßige Bereinigung von /tmp, Worktrees und Caches, ohne
  benutzte Dateien oder ungesicherte Daten anzutasten.
---

# Sichere Bereinigung alter Dateien

## Vorgehen

1. **Erst messen, bevor du etwas anfasst.** Führe `df -h` aus und notiere genutzten/freien Speicher und Prozent; dann `du -sh <zona>` auf die Kandidatenzonen. Ohne die Anfangsmessung kannst du nicht belegen, wie viel du freigeschafft hast.
2. **Liste die Kandidatenzonen auf**, üblicherweise: `/tmp`, Worktrees unter `/tmp/opencode`, npm-Caches (`_cacache`, `_npx`), andere Paket-Caches. Erweitere sie ohne Grund nicht auf andere Zonen.
3. **Prüfe für jeden Ordner die Bedingungen vor dem Löschen.** Fehlt nur eine, überspringe ihn.
   - **Älter als 5 Tage** (Mindestschwelle): prüfe das Änderungsdatum, z. B. `find <dir> -maxdepth 0 -mmin +7200`. Ein kürzlich geänderter Ordner kann noch aktiv sein.
   - **Von Prozessen nicht geöffnet**: nutze `lsof +D <dir>` oder `fuser -m <dir>`. Wenn ein Prozess ihn offen hält, überspringe ihn auch, wenn er alt ist.
   - **Keine ungesicherten Git-Änderungen**: wenn es ein Worktree ist, `git -C <dir> status --porcelain`. Ist die Ausgabe nicht leer, überspringe ihn.
4. **Wichtigste Git-Checkouts: lösche sie auch, wenn sie jünger als 5 Tage sind, solange sie bereits auf GitHub gepusht sind.** Prüfe alle Bedingungen: nicht in uso, sauber (`git status --porcelain` leer), ohne Stash (`git stash list` leer), Zweige und Tags alle auf dem Remote vorhanden (vergleiche `git branch -vv` und `git tag` mit `git ls-remote`), keine sensiblen Dateien (Secrets, `.env`, Schlüssel, Datenbanken). Fehlt eine Bedingung, überspringe ihn; ein Repo nur mit lokalen Commits oder mit Stash fällt unter die 5-Tage-Regel.
5. **Fasse niemals die Arbeitskopien anderer Agenten mit ungesicherten Änderungen an**, auch wenn sie sehr alt sind: sie sind unwiederbringliche Daten. **Lösche niemals Dateien oder Ordner der Kompetenzen oder die Instruktionsdatei des Agenten**: schließe jeden Namen aus, der mit `skill` beginnt (einschließlich Entwürfe, alte oder veraltete Versionen) und die Instruktionsdatei des Agenten (z. B. `AGENTS.md`); wenn eine Kompetenz nicht mehr nützlich ist, deaktiviere sie oder aktualisiere sie, statt sie zu löschen, denn Löschen entfernt den Agenten benötigte Fähigkeiten. Schließe immer auch Test-Browser (`ms-playwright`, `puppeteer`, Headless Chrome), Datenbanken, Konfigurationen, Secrets, Workspaces der Agenten und Backup-Archive aus. Fasse sie nicht an, auch nicht wenn sie alt sind: sie dienen den Tools oder sind nur umkehrbar, wenn sie behalten werden.
6. **Behalte die neuesten `uv`- und `pip`-Caches bei** (Dateien jünger als 5 Tage): sie regenerieren sich zwar von selbst, verlangsamen aber die nächsten Installationen.
7. **Frage nach Bestätigung für alles Unklaren oder Große.** Wenn ein Ordner etwa 1 GB überschreitet, ein Archiv ist oder du nicht weißt, was er enthält, melde ihn dem Nutzer und warte auf das Go, bevor du ihn löschst.
8. **Lösche nur die bestätigten Ordner**: `rm -rf <dir>` einzeln, niemals mit einem breiten Glob. Für Caches kannst du nur die alten Dateien löschen: `find <cache> -type f -mmin +7200 -delete`. Für einen Git-Worktree nutze `git worktree remove <dir>` statt `rm -rf`, damit die Git-Metadaten konsistent bleiben.
9. **Wenn die Bereinigung automatisiert ist, aktualisiere bestehende Routine und Scripts** anstatt neue zu erstellen: zwei Versionen mit verschiedenen Schwellen würden weiter nach der falschen Regel löschen. Angleiche Schwelle auf 5 Tage. Prüfe nach der Änderung die Syntax des Scripts (z. B. `bash -n <script>`), bevor du die Routine wieder aktivierst.
10. **Nachher messen.** Führe `df -h` erneut aus, berechne die freigeschafften MB/GB und prüfe, dass laufende Prozesse noch funktionieren.

## Wie der Nutzer das Ergebnis möchte

- Kurze Antwort auf Deutsch mit einer Tabelle: Zone, wie viel freigeschafft.
- letzte Zeile mit Platte vor/nach (z. B. von 60 % auf 52 %, genutzte und freie GB).
- Explizite Liste der übersprungenen Ordner, jeder mit dem Grund (in uso, ungesicherte Git-Änderungen, zu neu, zu behaltende Backups).
- Hinweis, wenn die Platte weiter über 75 % liegt.

## Wie man prüft

- `df -h` zeigt wirklich den erwarteten Zuwachs an freiem Speicher.
- Die Prozesse, die die übersprungenen Ordner nutzten, sind noch aktiv.
- Die behaltenen Worktrees und Arbeitskopien haben noch ihre Git-Änderungen, auch die anderer Agenten.
- Jeder übersprungene Ordner erscheint im Bericht mit einer Begründung.
- Das aktualisierte Script besteht die Syntaxprüfung (`bash -n`).