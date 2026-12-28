---
name: Fix CI di PR Dependabot
description: Corregge il CI rosso di una PR Dependabot (audit npm, conflitti con
  main, branch sbagliato) lavorando sempre sull'head branch della PR, con fix
  minimi, niente downgrade breaking e verifica locale prima del push.
---

## Procedura

1. Ispeziona la PR prima di toccare qualcosa: `gh pr view <n> --json headRefName,mergeable,mergeable_state,statusCheckRollup` e `gh pr diff <n>`. Lavora solo sull'head branch della PR: un fix su un branch nuovo non aggiorna la PR.
2. Portati sull'head branch con `gh pr checkout <n>`.
3. Individua lo step rosso (check o log del job). Se è l'audit, riproduci con `npm audit --audit-level=high`.
4. Prima di correggere un advisory, verifica se esiste già su main (`git fetch origin main`, poi audit su main). Se c'è, dillo esplicitamente e correggi comunque sul branch della PR.
5. Per un advisory di dipendenza transitiva, aggiungi in `package.json` un `overrides` della dipendenza vulnerabile a una versione patchata dello stesso major, poi rigenera il lockfile con `npm install`. Non accettare il downgrade breaking proposto da npm; se l'override non è compatibile, spiega cosa si rompe invece di applicarlo.
6. Se il branch è in conflitto (`mergeable_state` DIRTY), fai `git merge origin/main`: mai rebase o force push. Risolvi i conflitti privilegiando le versioni di main e rigenera il lockfile con `npm install`.
7. Verifica in locale sul branch prima del push: `npm ci`, `npm audit --audit-level=high`, lint, build, test.
8. Controlla che il messaggio del commit descriva davvero il diff; se no, allinealo.
9. Pusha in fast-forward sull'head branch (`git push origin HEAD:<head-branch>`), senza force, e lascia girare il CI.

## Risultato atteso

- Un solo push fast-forward sull'head branch della PR, nessun force push, nessun branch parallelo.
- Fix minimo e sostenibile: override patchato invece di downgrade breaking.
- Risposta finale concisa in italiano: causa, fix applicato, verifiche locali, commit e branch, stato del CI, cosa manca a chi deve mergiare.
- Nessun deploy senza ok esplicito.

## Come verificare

- `gh pr view <n> --json headRefName,mergeable,statusCheckRollup` mostra l'head giusto, PR mergeable e check verdi.
- `npm audit --audit-level=high` esce pulito; `npm ci`, lint, build e test verdi in locale.
