---
name: CI-Fix einer Dependabot-PR
description: Korrigiert das rote CI einer Dependabot-PR (npm audit, Konflikte mit
  main, falscher Branch) und arbeitet dabei immer am Head-Branch der PR, mit
  minimalen Fixes, kein breaking downgrade und lokaler Prüfung vor dem Push.
---

## Verfahren

1. Prüfe die PR, bevor du etwas anfasst: `gh pr view <n> --json headRefName,mergeable,mergeable_state,statusCheckRollup` und `gh pr diff <n>`. Arbeite nur am Head-Branch der PR: ein Fix auf einem neuen Branch aktualisiert die PR nicht.
2. Wechsle auf den Head-Branch mit `gh pr checkout <n>`.
3. Identifiziere den roten Step (Check oder Log des Jobs). Wenn es das audit ist, reproduziere mit `npm audit --audit-level=high`.
4. Prüfe vor der Korrektur eines Advisory, ob er schon auf main existiert (`git fetch origin main`, dann audit auf main). Wenn ja, sag es explizit und korrigiere trotzdem auf dem Branch der PR.
5. Für ein Advisory einer transitiven Abhängigkeit füge in `package.json` einen `overrides` der verwundbaren Abhängigkeit auf eine gepatchte Version desselben Major hinzu und regeneriere dann das Lockfile mit `npm install`. Akzeptiere nicht den von npm vorgeschlagenen breaking downgrade; wenn der Override nicht kompatibel ist, erkläre, was bricht, statt ihn anzuwenden.
6. Wenn der Branch in Konflikt steht (`mergeable_state` DIRTY), mach `git merge origin/main`: niemals rebase oder force push. Löse die Konflikte mit Vorrang der main-Versionen und regeneriere das Lockfile mit `npm install`.
7. Prüfe lokal auf dem Branch vor dem Push: `npm ci`, `npm audit --audit-level=high`, lint, build, test.
8. Prüfe, ob die Commit-Meldung den Diff wirklich beschreibt; wenn nicht, richte sie aus.
9. Push im fast-forward auf den Head-Branch (`git push origin HEAD:<head-branch>`), ohne force, und lass das CI laufen.

## Erwartetes Ergebnis

- Ein einziger fast-forward Push auf den Head-Branch der PR, kein force push, kein paralleler Branch.
- Minimaler und nachhaltiger Fix: gepatchter Override statt breaking downgrade.
- Knappe finale Antwort auf Deutsch: Ursache, angewandter Fix, lokale Prüfungen, Commit und Branch, CI-Status, was fehlt, wer mergen muss.
- Kein deploy ohne explizites ok.

## Wie man prüft

- `gh pr view <n> --json headRefName,mergeable,statusCheckRollup` zeigt den richtigen Head, die mergebare PR und grüne Checks.
- `npm audit --audit-level=high` endet sauber; `npm ci`, lint, build und test lokal grün.
