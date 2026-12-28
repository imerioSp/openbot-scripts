---
name: Nettoyage sécurisé des vieux fichiers
description: Libère de l'espace sur un serveur Linux en supprimant en sécurité les
  dossiers et caches vieux d'au moins 5 jours ainsi que les checkout Git
  principaux déjà pushés et reconstruisibles. Utilise-le quand le disque est
  plein ou pour un nettoyage périodique de /tmp, worktree et caches, sans
  toucher aux fichiers en cours d'utilisation ni aux données non sauvegardées.
---

# Nettoyage sécurisé des vieux fichiers

## Procédure

1. **Mesure avant de toucher quoi que ce soit.** Exécute `df -h` et note l'espace utilisé/libre et le pourcentage ; puis `du -sh <zona>` sur les zones candidates. Sans la mesure initiale, tu ne peux pas démontrer combien tu as libéré.
2. **Liste les zones candidates**, généralement : `/tmp`, worktree sous `/tmp/opencode`, caches npm (`_cacache`, `_npx`), autres caches de paquets. N'élargis pas à d'autres zones sans raison.
3. **Pour chaque dossier, vérifie les conditions avant de le supprimer.** S'il en manque une seule, saute-le.
   - **Plus vieux que 5 jours** (seuil minimal) : vérifie la date de modification, ex. `find <dir> -maxdepth 0 -mmin +7200`. Un dossier modifié récemment peut encore être actif.
   - **Non ouvert par des processus** : utilise `lsof +D <dir>` ou `fuser -m <dir>`. Si un processus le tient ouvert, saute-le même s'il est vieux.
   - **Aucune modification Git non sauvegardée** : s'il s'agit d'un worktree, `git -C <dir> status --porcelain`. Si la sortie n'est pas vide, saute-le.
4. **Checkout Git principaux : supprime-les aussi s'ils sont plus récents que 5 jours, à condition qu'ils soient déjà pushés sur GitHub.** Vérifie toutes les conditions : non utilisés, propres (`git status --porcelain` vide), sans stash (`git stash list` vide), branches et tags tous présents sur le distant (compare `git branch -vv` et `git tag` avec `git ls-remote`), aucun fichier sensible (secrets, `.env`, clés, bases de données). S'il manque une condition, saute-le ; un repo avec des commits uniquement locaux ou avec un stash reste sous la règle des 5 jours.
5. **Ne touche jamais aux copies de travail d'autres agents avec des modifications non sauvegardées**, même très anciennes : ce sont des données irrécupérables. **Ne supprime jamais les fichiers ou dossiers des compétences ni le fichier d'instructions de l'agent** : exclue tout nom commençant par `skill` (y compris brouillons, versions anciennes ou dépassées) et le fichier d'instructions de l'agent (ex. `AGENTS.md`) ; si une compétence n'est plus utile, désactive-la ou mets-la à jour au lieu de la supprimer, car la supprimer retire des capacités nécessaires aux agents. Exclue toujours aussi les navigateurs de test (`ms-playwright`, `puppeteer`, Chrome headless), les bases de données, les configurations, les secrets, les workspace des agents et les archives de sauvegarde. Ne les touche pas même s'ils sont vieux : ils servent aux tools ou ne sont réversibles que s'ils sont conservés.
6. **Conserve les caches `uv` et `pip` récents** (fichiers de moins de 5 jours) : ils se régénèrent seuls mais ralentiraient les prochaines installations.
7. **Demande confirmation pour ce qui est ambigu ou volumineux.** Si un dossier dépasse environ 1 GB, est une archive ou si tu ne sais pas ce qu'il contient, rapporte-le à l'utilisateur et attends son feu vert avant de le supprimer.
8. **Supprime uniquement les dossiers confirmés** : `rm -rf <dir>` un par un, jamais avec un glob large. Pour les caches, tu peux supprimer uniquement les fichiers anciens : `find <cache> -type f -mmin +7200 -delete`. Pour un worktree Git, utilise `git worktree remove <dir>` au lieu de `rm -rf`, ainsi les métadonnées Git restent cohérentes.
9. **Si le nettoyage est automatisé, mets à jour la routine et les scripts existants** au lieu d'en créer de nouveaux : deux versions avec des seuils différents continueraient à supprimer avec la mauvaise règle. Aligne le seuil à 5 jours. Après la modification, vérifie la syntaxe du script (ex. `bash -n <script>`) avant de réactiver la routine.
10. **Mesure après.** Exécute `df -h` à nouveau, calcule les MB/GB libérés et vérifie que les processus en cours fonctionnent toujours.

## Le résultat attendu par l'utilisateur

- Réponse brève en français avec un tableau : zone, combien libéré.
- Ligne finale avec le disque avant/après (ex. de 60 % à 52 %, GB utilisés et libres).
- Liste explicite des dossiers sautés, chacun avec le motif (en cours d'utilisation, modifications Git non sauvegardées, trop récent, sauvegardes à conserver).
- Avertissement si le disque reste au-dessus de 75 %.

## Comment vérifier

- `df -h` montre vraiment l'augmentation attendue d'espace libre.
- Les processus qui utilisaient les dossiers sautés sont toujours actifs.
- Les worktree et copies de travail conservés ont encore leurs modifications Git, y compris celles d'autres agents.
- Chaque dossier sauté apparaît dans le compte rendu avec une motivation.
- Le script mis à jour passe le contrôle de syntaxe (`bash -n`).