---
name: prüfung-der-opencode-umgebung
description: Führt eine grundlegende Prüfung der OpenCode-Umgebung durch (Python, Node, npm,
  OpenCode- und git-Versionen, Provider-Schlüssel, verfügbare Tools), ohne etwas zu installieren,
  und behebt dann kleinere Probleme wie fehlende Aliase oder ein fehlendes Standardmodell.
  Verwende sie, wenn du den Zustand der Umgebung prüfen oder kleine Konfigurationsprobleme
  lösen musst.
---

## Verfahren

1. **Sammle die Versionen**: führe `python3 --version`, `node --version`, `npm --version`, `opencode --version`, `git --version` aus und notiere Plattform und Architektur.
   - Regel: prüfe `command -v python` separat; wenn es fehlt, `python3` aber existiert, notiere nur den fehlenden Alias, kein Python-Problem.
2. **Prüfe die Provider-Schlüssel**: lies `opencode.json` und kontrolliere, dass jeder konfigurierte Provider seinen Schlüssel hat, ohne ihn auszudrucken.
   - Regel: eine leere Ausgabe von `opencode auth list` ist kein Ausfall, wenn die Schlüssel in der Konfigurationsdatei stehen.
3. **Verifiziere die Modelle**: vertraue bei openrouter und groq nicht den Listen in der Datei, weil die Modelle aus dem dynamischen Katalog kommen; bestätige jeden Provider mit einem echten Aufruf.
4. **Liste die verfügbaren Tools**: Harness-Tools und aktive MCP-Server; kennzeichne erwartete, aber fehlende.
5. **Prüfe die Ressourcen**: Speicherplatz und verfügbarer RAM, nur wenn angefragt oder nützlich, um ein Problem zu erklären.
6. **Fasse zusammen**: liste die gefundenen Probleme kurz auf, unterscheide blockierende und kleinere; im Nur-Prüfungsmodus ändere nichts.

## Wenn du etwas beheben musst

7. **Erkläre zuerst**: eine Zeile dazu, was du ändern wirst; berühre keine Daten oder Dateien ohne Notwendigkeit.
8. **Backup**: kopiere `opencode.json` vor jeder Änderung in eine `.bak`-Datei.
9. **Alias `python`**: wenn er fehlt und `python3` existiert, erstelle ihn (z. B. Symlink in einem PATH-Verzeichnis), statt ein weiteres Python zu installieren.
10. **Standardmodell**: setze das gewählte Modell in `opencode.json`, dann einen OpenCode-Starttest ausführen.
11. **Bestätige die Provider**: mache einen echten Aufruf erneut; wenn der Provider antwortet, authentifiziere nicht neu.
12. **Fasse die gelösten Punkte zusammen**, einer pro Zeile, mit was kaputt war und wie du es verifiziert hast.

## Erwartetes Ergebnis

- Format: eine kurze Liste auf Deutsch mit Versionen, Providern und Tools; dann die Probleme; dann, nach den Korrekturen, die gelösten Punkte.
- Verifikation: `python --version` antwortet, OpenCode startet mit dem Standardmodell, jeder Provider hat auf einen echten Aufruf geantwortet.
- Zeige und verschiebe keine Schlüssel oder Secrets.
