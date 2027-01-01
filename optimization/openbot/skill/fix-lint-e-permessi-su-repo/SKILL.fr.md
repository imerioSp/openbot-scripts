---
name: Correction de lint et permissions de dépôt
description: Corrige les erreurs de lint (ruff, EXE001, mypy) sur des dépôts clonés avec core.fileMode false, en restaurant les bits exécutables via git index et en appliquant des corrections minimales. À utiliser quand le CI signale des scripts non exécutables ou des avertissements mypy répétés sur une branche d'audit.
---

## Procédure

1. **Diagnostic** : lancez le linter/verifier du dépôt (ex. `ruff check`, mypy) sur la branche et collectez la liste complète des problèmes. Regroupez par catégorie (EXE001, I001 import, formatage, mypy).
   - Règle : si le CI signale des dizaines/hundreds de "scripts non exécutables", vérifiez `git config core.fileMode` : si c'est `false`, les bits exécutables ont été perdus pendant le clonage et le problème concerne l'index, pas le code.

2. **Bits exécutables via index** : pour chaque script signalé, lancez `git update-index --chmod=+x <file>` (ou une boucle `for` sur les fichiers signalés par ruff/EXE001).
   - Règle : utilisez `update-index --chmod=+x` et non `chmod +x` local, car avec `core.fileMode false` le chmod local n'est pas enregistré par git et le CI continuerait à échouer.

3. **Import et formatage** : appliquez les fixes automatiques (`ruff check --fix` pour I001, puis `ruff format`) et vérifiez avec un `ruff check` propre.

4. **Mypy avec correction minimale** : pour les avertissements répétés sur des points génériques (ex. attribut optionnel retourné par une API stdlib), appliquez la correction la moins invasive qui résout : une `assert` pour le narrowing, ou des annotations explicites sur les modules touchés.
   - Règle : privilégiez l'assert de narrowing aux modifications invasives (refactor, wrapper, types personnalisés) : la correction reste minimale, lisible et réversible.

5. **Commits séparés par catégorie** : un commit pour chmod+I001, un pour le formatage, un pour mypy : facilite la revue et le retour en arrière.

6. **Attribution des problèmes** : avant d'attribuer les problèmes à la branche, vérifiez s'ils existent également sur `main` (lancez le verifier sur main ou comparez les runs CI).
   - Règle : de nombreux erreurs de lint sont préexistants sur main et la branche ne les expose que parce qu'elle exécute d'abord le verifier : les déclarer évite d'attribuer à tort la faute à la branche.

7. **Vérification finale** : lancez le verifier/CI sur la branche jusqu'au vert ; après le merge vérifiez que le CI sur `main` est vert.

8. **Report** : au coordinateur passez la liste des hashs de commit, la catégorie de fix pour chacun, l'état du verifier et la note sur ce qui était préexistant sur main.

## Résultat attendu

- `ruff check` et mypy sans erreurs ; CI de la PR verte et CI sur `main` verte après le merge.
- Corrections minimales et catégorisées, sans refactoring superflu.

## Vérification

- `git ls-files -s` montre le mode `100755` sur les scripts touchés.
- Rerun local verifier propre avant le push.
- Run CI de la PR et de `main` après le merge avec succès.