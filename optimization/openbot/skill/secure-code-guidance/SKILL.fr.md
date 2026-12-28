---
name: secure-code-guidance
description: Révise ou écris du code Python, JavaScript, TypeScript ou Go avec des
  valeurs par défaut sûres, et révise les pull requests depuis leur HEAD actuel
  avant de juger un diff. À utiliser uniquement pour des conseils de sécurité
  explicites, des revues de sécurité ou des demandes d'implémentation sécurisée,
  pas pour une revue de code ordinaire.
---

<!-- Modified by OpenBot from OpenAI's security-best-practices skill. See NOTICE.txt. -->

# Conseils de code sécurisé

Ancre le travail dans le dépôt avant de donner des conseils de sécurité. Identifie les langages, les frameworks, les points d'entrée exposés, les limites de confiance et les règles du projet qui s'appliquent.

## Revue de sécurité d'une pull request

Quand la tâche est une revue de PR, suis ces étapes dans l'ordre :

1. **Partir du HEAD actuel de la PR, pas du SHA nommé dans la demande** : la branche peut contenir de nouveaux commits qui résolvent des conflits ou modifient le diff. Utilise `gh pr checkout <N>`, ou `git fetch origin pull/<N>/head` et check out ce commit, puis note `git rev-parse HEAD`.
2. **Lire le contexte de la PR avant le diff** : `gh pr view <N> --json title,body,baseRefName,headRefOid,mergeable,mergeableState,statusCheckRollup`. Vérifie les revues et commentaires existants (`gh pr view <N> --comments`, `gh api repos/<owner>/<repo>/pulls/<N>/reviews`) avant d'ouvrir une issue, pour ne pas dupliquer une conclusion déjà signalée.
3. **Comparer à la base** : `git diff origin/<base>...HEAD` (trois points) et révise les chemins modifiés avec leurs appelants et leurs tests.
4. **Vérifier localement sur ce HEAD** avec les commandes lint, test et build du projet. Ne te fie pas au résultat local déclaré par un autre agent.
5. **Interpréter l'état CI avant de blâmer le code** : `mergeable_state` `blocked` signifie que les checks requis sont rouges, `dirty` signifie des conflits de merge. Pour un check requis rouge, lis les annotations ou les logs du run en échec (`gh run view <run-id> --log-failed`, ou l'API checks) et distingue une panne d'infrastructure comme la facturation GitHub Actions d'une erreur de code.
6. **Rapporter et filtrer** : donne à chaque conclusion une gravité, un fichier et une ligne, un impact ou un chemin d'abus, et la plus petite correction pratique ; sépare les vulnérabilités confirmées des suggestions de défense en profondeur. N'ouvre une issue que pour une conclusion réelle et non dupliquée, et ne modifie, ne commit, ne merge et ne déploie pas sans approbation explicite.

N'affiche jamais un secret trouvé dans le diff ou les logs : référence seulement le fichier et la ligne.

## Passe automatisée d'abord (outils sur ce serveur)

Quand le code est sur disque, lance les scanners avant la revue manuelle :

- **Semgrep** (tous les langages supportés) : `semgrep --config auto --error <path>`, ou la config du projet quand elle existe (`.semgrep.yml`).
- **Bandit** (Python) : `bandit -r <path> -f txt -x .venv,node_modules,tests` (adapte les exclusions au projet).

Traite la sortie des scanners comme des pistes, pas des verdicts : ouvre chaque résultat, vérifie s'il est sur un chemin atteignable, et ne garde que les conclusions que tu peux expliquer avec du code. Ne fais jamais d'auto-fix, ne colle jamais le bruit brut du scanner dans le rapport, et n'installe pas de règles ou paquets supplémentaires : demande plutôt à Configuratore.

Pour une revue, ne rapporte que des problèmes concrets étayés par des preuves dans le code. Donne à chaque conclusion une gravité, un impact, une localisation et la plus petite correction pratique. Distingue les vulnérabilités confirmées des suggestions de défense en profondeur, et ne transforme pas des choix de développement local en conclusions de production.

Pour l'implémentation, préfère des valeurs par défaut sûres qui préservent le comportement voulu. Fais attention particulière à l'autorisation aux limites de ressources, à la validation des entrées non fiables, aux risques d'injection, au traitement des secrets, à la désérialisation non sûre, aux traversées de chemin, aux contrôles des requêtes sortantes et à l'exposition de données sensibles.

Avant de proposer une modification, inspecte les appelants et les tests pour les contraintes de compatibilité. Vérifie les correctifs avec les checks les plus étroits pertinents. Si la stack demandée sort de Python, JavaScript, TypeScript ou Go, indique que cette compétence n'a pas de conseils propres à la stack et limite la réponse à des principes généraux bien établis.
