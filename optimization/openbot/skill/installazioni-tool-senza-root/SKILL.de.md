---
name: Tool-Installationen ohne Root
description: Installiert Tools und Pakete auf einem Server ohne Root mit micromamba
  im Benutzerbereich und Wrappern in einem Verzeichnis, das bereits im PATH liegt.
  Nutze sie, wenn sudo fehlt oder nicht verfügbar ist und Tools wie poppler, qpdf,
  ghostscript, zip, Java oder epubcheck benötigt werden.
---

## Vorgehen

1. **Prüfe die Rechte.** Führe `id -u` und `command -v sudo` aus. Bist du nicht root und fehlt `sudo` oder funktioniert es nicht, arbeite nur im Benutzerbereich. Regel: keine `sudo apt install`-Vorschläge oder -Versuche, wenn es kein sudo gibt, denn es schlägt fehl und kostet Zeit.

2. **Wähle die Zielverzeichnisse.** Halte die Umgebungen unter einem dedizierten Verzeichnis (z. B. `/data/tools`) und exponiere die Binaries in einem Verzeichnis, das bereits im `PATH` liegt (z. B. `/data/.local/bin`). Prüfe mit `echo "$PATH"` und erzeuge fehlende Verzeichnisse mit `mkdir -p`. Regel: kein `export PATH=...` in einer Session, denn es überlebt die nächste Session nicht.

3. **Installiere oder wiederverwende micromamba.** Falls nicht vorhanden, lade das statische Binary (`curl -Ls https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xvj bin/micromamba`) und lege es in `/data/.local/bin`, damit es ohne Aktivierung erreichbar ist. Regel: micromamba benötigt kein Root, anders als apt.

4. **Erzeuge eine Umgebung pro Tool-Familie.** Beispiel: `micromamba create -p /data/tools/pdfenv -c conda-forge poppler qpdf ghostscript zip openjdk -y`. Regel: nicht im base installieren, denn ein kaputtes Paket compromet alle anderen.

5. **Exponiere die Befehle.** Für jedes benötigte Binary erstelle einen Wrapper oder Symlink in `/data/.local/bin`, der auf das Executable der Umgebung zeigt (z. B. über `micromamba run -p /data/tools/pdfenv <cmd>` oder absoluten Pfad). Regel: Setze in den Wrappers die nötigen Variablen (z. B. `JAVA_HOME`), denn Standalone-Tools finden den Interpreter oft nicht.

6. **Verwalte Standalone-Tools.** Für als Archiv vertriebene Programme (z. B. epubcheck): entpacke unter `/data/tools/<name>` und erstelle einen Wrapper in `/data/.local/bin`, der das Script oder Jar mit dem Interpreter der Umgebung aufruft. Regel: kopiere nicht nur das Jar, es verliert die begleitenden Support-Bibliotheken.

7. **Prüfe jedes Tool, bevor du die Installation meldest.** Führe die jeweilige Versionsoption aus (`--version`, `-v`, `-version`). Regel: fange auch stderr ab und prüfe den Exit-Code, denn viele Tools drucken die Version auf stderr oder beenden mit nicht null.

8. **Mache einen minimalen Funktionstest.** Z. B. `pdfinfo` auf ein PDF, `qpdf --check`, `gs -v`, `zip -v`, `epubcheck` auf ein gültiges EPUB. Regel: die bloße Existenz des Binary beweist nicht, dass die gemeinsamen Bibliotheken aufgelöst sind.

9. **Dokumentiere.** Notiere in `AGENTS.md` oder einem README die Umgebungspfade, die erstellten Wrapper und den Prüfbefehl, damit folgende Sessions die Entdeckung nicht wiederholen.

## Format des Ergebnisses

- Antworte auf Italienisch, knapp.
- Erläutere vor jeder Änderung in einer Zeile, was du tun wirst.
- Listet die installierten Tools mit Pfad und verifizierter Version auf.
- Melde, was fehlt oder trotzdem eine Systemaktion erfordert, ohne Systeminstallationen zu verlangen.
- Zeige keine Schlüssel, Token oder Geheimnisse.

## Finale Prüfung

- `command -v <tool>` löst in `/data/.local/bin` auf.
- `<tool> --version` (oder die equivalente Option) liefert die erwartete Version.
- Ein realer repräsentativer Befehl funktioniert (z. B. ein Datei erzeugen oder validieren).
- Wenn die Befehle in einer neuen Shell wiederholt werden, bleibt das Tool erreichbar – Zeichen dafür, dass dauerhafter PATH und Wrapper korrekt sind.