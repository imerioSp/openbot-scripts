---
name: Riallineare PR con conflitti
description: "Realigniert eine pull request mit Konflikten zu main: Merge von main in den Branch, Auflösung von Code, Dokumentation und Lockfile, Regenerierung der PDF-Baseline und vollständige Reverifikation vor dem Repush. Nutze sie, wenn eine PR mergeable_state dirty hat, die Checks wegen Konflikten nicht starten oder der Branch zurückgeblieben ist."
---

# PR mit Konflikten realinen

## Ziel

Eine PR mit Konflikten in einen mergebaren Zustand bringen: Branch auf `main` ausgerichtet, Konflikte ohne Arbeitsverlust gelöst, Checks grün auf dem aktualisierten Head.

## Workflow

1. **Realer Zustand, bevor du etwas anfasst**
   - Lies die PR (Nummer, Head, Base, `mergeable_state`) und die erforderlichen Checks.
   - `git fetch origin` und prüfe, wie viele Commits sie zurückliegt: `git log --oneline HEAD..origin/main`.
   - Ist der Branch bereits hinter main, aber ohne Konflikte, mach zuerst das Branch-Update über UI/API und springe zur Verifikation.

2. **Bereite einen sauberen Clone vor**
   - Arbeite auf einem Clone des Repos, nicht auf den Workspace-Ordnern.
   - `git checkout <branch>` und `git merge origin/main` (kein Rebase auf geteilten Branches, die schon als PR offen sind, außer auf ausdrückliche Anfrage: Rebase erfordert Force Push).

3. **Löse einen Konflikt nach dem anderen**
   - Code: verstehe die Absicht beider Seiten (`git log`/Blame auf den Blöcken) und behalte die Semantik, nicht nur die Syntax. Wenn main etwas umbenannt hat, konvergiere auf den main-Namen und aktualisiere die Call Sites.
   - Dokumentation und Text: behalte beide Ergänzungen, wenn sie sich nicht widersprechen.
   - Lockfile und Generiertes: nicht von Hand lösen. Regeneriere mit dem Package Manager des Repos und prüfe, dass der Diff nur das Lockfile berührt.
   - Wenn eine Datei binär oder generiert ist (PDF-Baseline, Snapshot): regeneriere sie mit dem Repo-Skript, mergie die Binärdatei nicht.

4. **Vollständige Reverifikation**
   - Lint, Typecheck, Unit, lokale Builds.
   - Integration-/E2E-Tests, die das Repo verlangt.
   - Regeneriere die PDF-Baseline/den Snapshot, wenn es ein dediziertes Skript gibt, und prüfe den Diff: er darf nur die erwarteten Änderungen enthalten.
   - Wiederhole die Checks, die die verpflichtende CI ausführt, damit die PR nicht wieder rot wird.

5. **Push und Warten**
   - Normaler Push (`git push`), kein Force Push, wenn nicht autorisiert.
   - Warte auf die neuen Checks auf dem aktualisierten Head: die verpflichtenden Checks gelten auf dem aktualisierten Merge Commit, nicht auf dem alten.
   - Aktualisiere die PR/den Verantwortlichen mit: PR, gelöste Konflikte, betroffene Dateien, Check-Ergebnis.

## Regeln

- Niemals Force Push, niemals Merge oder Schließung der PR ohne ausdrückliches OK des Titelinhabers.
- Wenn der Konflikt eine Logik betrifft, die du nicht kennst, halte an, melde die Dateien und frage den Code-Verantwortlichen: ein klarer Block ist besser als eine erfundene Lösung.
- Melde: PR-Nummer, Ergebnis, SHA, Blockierungsgrund, wenn sie blockiert bleibt.

## Erfolgsverifikation

Die PR ist `mergeable`, die verpflichtenden Checks sind grün auf dem letzten Head und der Diff zu main enthält nur die beabsichtigte Arbeit.
