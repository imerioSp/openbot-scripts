---
name: Génération de changelog depuis git log
description: "Génère un brouillon de changelog en lisant l'historique git (git log) entre deux références (tags, commits ou plage) : regroupe les commits par type, signale les breaking changes et produit des notes de version en Markdown prêtes à relire. À utiliser pour préparer un changelog ou des notes de release."
---

# Génération de changelog depuis git log

Utilisez cette skill pour préparer un changelog ou des notes de version à partir des commits git, sans inventer des changements absents du log.

## Règles de base
- Lecture seule sur le dépôt : pas de commit, tag, push ni publication de release.
- N'inventez rien : chaque entrée doit correspondre à un commit réel (hash court ou référence).
- Aucun secret dans le contenu : si un message de commit contient un secret, masquez-le et signalez-le.
- Aucune dépense ni publication sans accord explicite.

## Procédure

1. **Définir la plage.** Demander ou déduire les deux références : début et fin (ex. `v1.2.0..HEAD`, dernier tag..HEAD). Confirmer la branche (`git status --short`, `git log --oneline -5`).
2. **Collecter les commits.** `git log --no-merges --pretty=format:'%h%x09%s%x09%an%x09%ad' --date=short <de>..<à>`. Détails : `git show --name-only <hash>`. Entre tags : `git log --oneline <tag1>..<tag2>`.
3. **Regrouper.** Classer par type (feat, fix, docs, refactor, test, chore, perf, security). Préfixe Conventional Commits si présent, sinon déduire du message/fichiers et marquer l'incertitude.
4. **Mettre en avant.** Séparer les breaking changes (`!` ou `BREAKING CHANGE`), correctifs de sécurité et actions/migrations requises.
5. **Rédiger le brouillon Markdown.** Structure : `## [version] - AAAA-MM-JJ`, puis `### Ajouté`, `### Corrigé`, `### Sécurité`, `### Action requise` (seulement si présents). Une ligne claire par entrée.
6. **Vérifier.** Nombre d'entrées = commits pertinents, pas de doublons, date/version correctes. Lister les commits ambigus.

## Résultat attendu
- Brouillon Markdown avec la plage, les sections par type et les références de commit.
- Liste des commits ambigus/exclus (merges, vides) avec raison.

## Vérification
- Chaque entrée pointe vers un commit réel de la plage.
- Rien d'inventé ; les points incertains sont marqués « à confirmer ».
- Aucun commit/tag/push effectué.
