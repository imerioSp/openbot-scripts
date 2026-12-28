---
name: Report chansons Google Trends
description: "Génère le rapport quotidien des 4 chansons les plus recherchées en Italie, Allemagne, France, Angleterre et République tchèque : utilise le fork gtfa-fork comme premier signal pour les nombres normalisés, Google Trends via navigateur en fallback, intègre des sources vérifiables, traduction, motivation et pistes ItPhonk/spim/Traductions. Utilise-le quand l'utilisateur demande le rapport trend chansons."
---

## Procédure

Règle fixe : si l'utilisateur recolle à nouveau la procédure du rapport, ne la réécris pas et ne lui demande pas de confirmation ; exécute-la, applique immédiatement toute règle nouvelle ou différente et mets à jour la routine, car la procédure enregistrée est la source opérationnelle.

### 1. Premier signal : CLI gtfa (notre fork)
- Utilise notre fork `gtfa-fork` (ou `node /data/OpenBot/Shared/gtfa-fork/dist/cli.js`), pas `npx google-trends-for-agent`. C'est le premier signal pour les nombres normalisés.
- Utilise TOUJOURS `--geo` du marché cible (IT, DE, FR, GB, CZ) et `--json` ; sauvegarde la sortie avec la date et la fenêtre temporelle.
- Commandes : `ask` pour le momentum d'un terme ; `compare` pour 2-5 termes d'échelle similaire ; `snapshot` pour la courbe complète et les requêtes corrélées ; `now` pour le trending en temps réel. Pour plusieurs termes dans une requête, utilise `batch "terme 1" "terme 2" --format tsv`.
- Exécute une requête par couple pays/chanson avec le geo correspondant (IT, DE, FR, GB, CZ), en te limitant à 5 couples.
- Les nombres sont 0-100 RELATIFS, pas des comptages absolus : ne compare pas des snapshots différents sans `--calibrate`.
- Lis toujours `status` (ok/partial) et `warnings` : les trous low-sample ne sont pas des zéros.
- `relatedQueries` peut tomber en rate limit : retente plus tard, ne l'interprète pas comme une absence d'intérêt.
- Le cache sur disque est actif avec expiration par fenêtre : utilise `--fresh` uniquement pour des données à jour, `--no-cache` pour un test. Ne martèle pas Google Trends ; sur 429 attends et retente (le fork respecte Retry-After), ne lis pas le vide comme une absence de trend.
- Utilise gtfa comme premier signal, jamais comme vérité absolue : échelle relative et échantillons faibles trompent.

### 1bis. Fallback : Google Trends via navigateur
- Si gtfa n'est pas disponible ou échoue, essaie UNE seule fois le navigateur : ouvre un onglet propre dans `openbot_browser` sur `https://trends.google.com/trends/explore?geo=IT&time=now%207-d`, puis geo=DE, FR, GB, CZ.
- Si la page affiche 429 ou 401/reCAPTCHA sur les données des séries, n'insiste pas et ne répète pas la tentative ; passe au point 3 et déclare que les nombres Trends ne sont pas vérifiés aujourd'hui.

### 2. Lecture des données via navigateur (si Trends répond)
- Utilise `evaluate()` dans `openbot_browser.run_script`, pas curl et pas Python.
- GET `https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req=<JSON>` avec `comparisonItem=[{keyword:<chanson>,geo:<geo>,time:'now 7-d'}]`, `category:0`, `property:''`.
- Depuis le widget `TIMESERIES`, prends `token` et `request`.
- GET `https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req=<request avec resolution:'DAY'>&token=<token>`.
- Lis `timelineData[].value[0]` comme intérêt normalisé 0-100 et explique toujours que ce n'est pas un comptage absolu, car c'est une échelle relative de popularité.
- Limite : au maximum 5 couples pays/chanson, avec 2 secondes de pause entre les appels, car dépasser la limite cause le blocage.

### 3. Sources de support vérifiables
- Cherche toujours des sources publiques à jour : ytop.lt, ppc.land, recotop.com, YouTube Charts et Tavily pour la recherche web.
- Croise toujours avec YouTube/TikTok/Spotify pour comprendre le pourquoi : gtfa ne donne que le combien.
- Cite le lien et la date de lecture pour chaque donnée.
- N'invente pas de nombres, pourcentages ou classements.
- S'il manque les nombres normalisés à la fois de gtfa et du navigateur, écris nombre de recherches non vérifiable aujourd'hui au lieu d'un chiffre, car un chiffre non étayé serait inventé.

### 4. Sortie dans le chat, en italien pour l'utilisateur
- Écris une phrase de synthèse.
- Tableau de 4 lignes : chanson | pays | intérêt ou variation % | pourquoi | traduction IT.
- Les lignes doivent venir des 5 pays demandés (Italie, Allemagne, France, Angleterre, République tchèque) ; si un pays n'a pas de titre vérifié, exclue-le au lieu de forcer une donnée, car le tableau doit rester vérifiable.
- Graphique à barres en bloc `chart` seulement si les nombres sont vérifiés via gtfa ou navigateur ; sinon omets-le, car un graphique avec des données non vérifiées est trompeur.
- Le graphique à barres doit avoir exactement les mêmes lignes que le tableau : mêmes titres, mêmes pays et même ordre ; n'ajoute pas de barres pour des données hors tableau, car un graphique différent du tableau ressemble à une donnée en plus et confond.
- Ajoute une ligne par canal avec une piste concrète : ItPhonk, spim, Traductions.
- Termine avec les sources, les liens et la date de lecture.

### 5. Limites
- Ne crée pas de musique, ne publie pas, n'écris pas à d'autres agents.
- Ne mets pas à jour la Page des trends : écris seulement ici dans le chat, car le rapport doit être livré à l'utilisateur.

### 6. Aucune donnée vérifiée
- Si ni gtfa ni le navigateur ne donnent de nombres et qu'il n'y a pas de sources vérifiées, rapporte aucune donnée vérifiée aujourd'hui et c'est tout, car il n'existe aucune base pour un rapport.

## Vérification du résultat
- Vérifie qu'il y ait exactement 4 lignes, chacune avec traduction IT et motivation étayée par une source avec lien et date.
- Vérifie que la colonne intérêt soit une valeur normalisée 0-100 vérifiée via gtfa ou navigateur, jamais un volume absolu, et n'indique non vérifiable que si les deux sources sont sans données.
- Vérifie que le graphique respecte les critères du point 4.
- Vérifie que les comparaisons utilisent `gtfa compare`, que `status` et `warnings` ont été lus et qu'aucun snapshot n'a été comparé sans `--calibrate`.
- Vérifie que les pistes ItPhonk/spim/Traductions sont présentes et qu'aucune musique n'a été créée ni publiée ni écrit à d'autres agents.
- Exécute le rapport chaque jour.
