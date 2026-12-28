---
name: "Best-Practices mehrsprachiges KI-Repo"
description: "Verwenden Sie sie, wenn Sie ein mehrsprachiges GitHub-Repository mit Skripts, Prompts und Skills für KI-Modelle erstellen oder neu organisieren: definiert Struktur, SKILL.md-Frontmatter, i18n-Konventionen, parallele Python-Skripte, aus Repository-Daten generierten Katalog, Validierung, unabhängige Review und Beitragsablauf."
---

# Wann diese Skill verwenden

Verwenden Sie sie, bevor Sie ein öffentliches Repository mit Skripts, Prompts und Skills für KI-Modelle in mehreren Sprachen erstellen, neu organisieren oder daran mitwirken. Sie hilft Ihnen, eine klare Konvention zu definieren, Konsistenz über die Sprachen hinweg zu wahren und das Material für jeden einfach herunterladbar und wiederverwendbar zu machen.

# Schritte

## 1. Repository-Grundlagen

- README pro Sprache: `README.<lang>.md`, Englisch = Standard/Fallback
- Fügen Sie `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore` hinzu
- Aktivieren Sie kostenlose Sicherheit für öffentliche Repos: Dependabot Alerts, Secret Scanning, Push Protection, Code Scanning
- Schützen Sie den Branch `main`: kein direkter Push, nur PRs mit Review und Statusprüfungen

## 2. Skill- und Prompt-Format (Agent Skills `SKILL.md`-Spezifikation)

- Ein Ordner pro Skill: `skill-name/SKILL.<lang>.md`
- Erforderliches YAML-Frontmatter: `name` (gleich dem Ordner, lowercase kebab-case), `description`, `license`, `metadata` (version, author, language)
- Markdown-Body: Zweck/Vorteile, wann verwenden, wie verwenden, Abhängigkeiten, Exit-Codes
- Übersetzen Sie **nur** den beschreibenden Text. Nie Befehle, Codeblöcke, Pfade, Schlüssel/Parameter oder technische Werte

## 3. Mehrsprachig (i18n-Konvention)

- Sprach-Suffix vor der Endung: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md`
- ISO 639-1-Codes: `it`, `en`, `fr`, `es`, `de`, `pt`
- Gleiche Struktur, Überschriften und Abschnittsreihenfolge in allen Sprachen
- Wer das Repository verwendet, kopiert nur die Dateien der benötigten Sprache

## 4. Python-Skripte

- `name.py` kanonisch + Parallelen `name.<lang>.py` im selben Ordner
- Gleiches Verhalten und gleiche CLI-Parameter; ändert sich nur der nutzergerichtete Text (Hilfe, Meldungen, Docstrings/Kommentare)
- Keine externen Abhängigkeiten für Übersetzung oder Ausführung

## 5. Katalog und Website

- Generieren Sie `skills-data.json` aus den Frontmatter mit einem deterministischen Skript, null Abhängigkeiten (zwei Läufe = byte-identisch)
- Die statische Website liest das JSON und rendert pro Sprache: Gruppen, Suche, gefilterter Zähler, Offline-Fallback
- Kein externes CDN, keine Tracker/Cookies, WCAG AA, mobile-first

## 6. Validierung und Review

- Tests (pytest), Lint (ruff), mypy, `py_compile`, `node --check`
- Barrierefreiheit: axe-core, zero serious/critical-Verstöße in allen Sprachen
- Unabhängige Review vor dem Push, mit Meldung `file:line`; Abschlusssweep auf null Restbestände
- Determinismus des Generators verifiziert

## 7. Beitragsablauf

- PR auf Branch → Review → Merge auf geschütztem `main`
- Jeder Statuswechsel/Entscheidung wird im selben Zyklus in Notion repliziert
- Nach jeder Skill-Änderung: JSON regenerieren, `llms.txt` angleichen, Website neu bereitstellen

# Abhängigkeiten

Keine. Diese Best Practices gelten für jedes öffentliche GitHub-Repository.

# Beispiel

Siehe das Repository `openbot-scripts` (github.com/imerioSp/openbot-scripts) und die Website https://openbot-scripts.pages.dev/ als angewendete Referenz.
