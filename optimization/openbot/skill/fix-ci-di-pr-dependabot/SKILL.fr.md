---
name: Correction du CI d'une PR Dependabot
description: Corrige le CI rouge d'une PR Dependabot (audit npm, conflits avec
  main, mauvais branch) en travaillant toujours sur l'head branch de la PR, avec
  des fix minimaux, pas de downgrade breaking et vérification locale avant push.
---

## Procédure

1. Inspecte la PR avant de toucher quoi que ce soit : `gh pr view <n> --json headRefName,mergeable,mergeable_state,statusCheckRollup` et `gh pr diff <n>`. Travaille seulement sur l'head branch de la PR : un fix sur un nouveau branch ne met pas la PR à jour.
2. Mets-toi sur l'head branch avec `gh pr checkout <n>`.
3. Identifie l'étape rouge (check ou log du job). Si c'est l'audit, reproduis avec `npm audit --audit-level=high`.
4. Avant de corriger un advisory, vérifie s'il existe déjà sur main (`git fetch origin main`, puis audit sur main). S'il y est, dis-le explicitement et corrige quand même sur le branch de la PR.
5. Pour un advisory de dépendance transitive, ajoute dans `package.json` un `overrides` de la dépendance vulnérable à une version patchée du même major, puis régénère le lockfile avec `npm install`. N'accepte pas le downgrade breaking proposé par npm ; si l'override n'est pas compatible, explique ce qui casse au lieu de l'appliquer.
6. Si le branch est en conflit (`mergeable_state` DIRTY), fais `git merge origin/main` : jamais de rebase ni de force push. Résous les conflits en privilégiant les versions de main et régénère le lockfile avec `npm install`.
7. Vérifie en local sur le branch avant le push : `npm ci`, `npm audit --audit-level=high`, lint, build, test.
8. Vérifie que le message du commit décrit vraiment le diff ; sinon, aligne-le.
9. Push en fast-forward sur l'head branch (`git push origin HEAD:<head-branch>`), sans force, et laisse le CI tourner.

## Résultat attendu

- Un seul push fast-forward sur l'head branch de la PR, aucun force push, aucun branch parallèle.
- Fix minimal et soutenable : override patché au lieu d'un downgrade breaking.
- Réponse finale concis en français : cause, fix appliqué, vérifications locales, commit et branch, état du CI, ce qui manque à celui qui doit merger.
- Aucun deploy sans ok explicite.

## Comment vérifier

- `gh pr view <n> --json headRefName,mergeable,statusCheckRollup` affiche le bon head, la PR mergeable et des checks verts.
- `npm audit --audit-level=high` sort proprement ; `npm ci`, lint, build et test verts en local.
