---
name: Changelog aus git log erzeugen
description: "Erstellt einen Changelog-Entwurf aus der Git-Historie (git log) zwischen zwei Referenzen (Tags, Commits oder Bereich): gruppiert Commits nach Typ, markiert Breaking Changes und liefert Release Notes in Markdown zur Prüfung. Nutzen, wenn ein Changelog oder Release Notes vorbereitet werden sollen."
---

# Changelog aus git log erzeugen

Nutze diese Skill, wenn du einen Changelog oder Release Notes aus Git-Commits erstellen musst, ohne Änderungen zu erfinden, die nicht im Log stehen.

## Grundregeln
- Nur lesen im Repository: keine Commits, Tags, Pushes oder Releases.
- Nichts erfinden: jeder Eintrag muss zu einem echten Commit gehören (kurzen Hash oder Referenz angeben).
- Keine Geheimnisse im Inhalt: enthält eine Commit-Nachricht ein Geheimnis, unkenntlich machen und melden.
- Keine Ausgaben und keine Veröffentlichung ohne ausdrückliches OK.

## Vorgehen

1. **Bereich festlegen.** Zwei Referenzen erfragen/ableiten: Start und Ende (z. B. `v1.2.0..HEAD`, letzter Tag..HEAD). Branch prüfen (`git status --short`, `git log --oneline -5`).
2. **Commits sammeln.** `git log --no-merges --pretty=format:'%h%x09%s%x09%an%x09%ad' --date=short <von>..<bis>`. Details: `git show --name-only <hash>`. Zwischen Tags: `git log --oneline <tag1>..<tag2>`.
3. **Gruppieren.** Nach Typ (feat, fix, docs, refactor, test, chore, perf, security). Conventional-Commits-Präfix nutzen, sonst aus Nachricht/Dateien ableiten und Unsicherheit markieren.
4. **Wichtiges hervorheben.** Breaking Changes (`!` oder `BREAKING CHANGE`), Sicherheitsfixes und nötige Migrationen/Aktionen trennen.
5. **Markdown-Entwurf schreiben.** Struktur: `## [Version] - JJJJ-MM-TT`, dann `### Hinzugefügt`, `### Behoben`, `### Sicherheit`, `### Aktion erforderlich` (nur vorhandene). Eine klare Zeile pro Eintrag.
6. **Prüfen.** Anzahl passt zu relevanten Commits, keine Duplikate, Datum/Version korrekt. Unklare Commits auflisten.

## Erwartetes Ergebnis
- Markdown-Changelog-Entwurf (Datei oder Nachricht) mit Bereich, Abschnitten nach Typ und Commit-Referenzen.
- Liste unklarer/ausgeschlossener Commits (Merges, leere) mit Grund.

## Prüfung
- Jeder Eintrag verweist auf einen echten Commit im Bereich.
- Nichts erfunden; Unsicheres ist als "zu bestätigen" markiert.
- Kein Commit/Tag/Push ausgeführt.
