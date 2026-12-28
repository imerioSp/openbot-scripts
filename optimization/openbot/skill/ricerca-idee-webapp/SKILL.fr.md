---
name: ricerca-idee-webapp
description: "Procédure pour trouver et évaluer des idées de produit petites et réalisables (site web, app Android/iOS ou les deux, jeux inclus). Utilise-la quand tu dois proposer de nouvelles idées avec sources, forme conseillée et premier pas de validation."
---

# Recherche d'idées web app

## Objectif
Proposer peu d'idées concrètes, non dupliquées, avec preuve de demande.

## Procédure
0. **Cible et format avant de chercher** : s'ils ne sont pas déjà clairs, demande en une seule question à qui l'idée sert (p. ex. particuliers, hobbyistes, jeunes) et sous quelle forme (site, app Android/iOS ou les deux). Ne propose pas d'idées génériques ni répète la recherche en espérant qu'elle convienne : sans cible et format, chaque idée est un tir à l'aveugle.
1. **Contraintes** : 1 personne + agents AI, quelques semaines, pas de gros capitaux/licences/données sensibles.
2. **Balayage** : cherche des problèmes réels (community, trends, forums) et des signaux de demande ; note les sources. Inclue toujours aussi les jeux pour app mobile et pour web comme catégorie valide à évaluer, avec les autres types de produit.
   - **gtfa** : quand tu valides la demande avec gtfa, utilise toujours `--geo IT` (ou le marché cible) et `--json`, en sauvegardant date et fenêtre ; sans géographie et format, les résultats ne sont pas reproductibles.
   - **Nombres** : les valeurs sont 0-100 relatives, pas des comptages absolus, et deux snapshots se comparent seulement avec `--calibrate`, car échelles et échantillons différents trompent.
   - **État** : lis `status` et `warnings` ; les trous low-sample ne sont pas des zéros.
   - **Requêtes** : mets en cache et distancias les appels, car `relatedQueries` peut tomber en rate limit ; si cela arrive, retente plus tard au lieu de conclure qu'il n'y a pas d'intérêt.
   - **Croisement** : vérifie avec YouTube/TikTok/Spotify, car gtfa dit le combien, pas le pourquoi, et c'est seulement un premier signal.
3. **Filtre** : niche peu encombrée, problème clair, qui paierait.
4. **Fiche idée** : problème, cible, concurrents/prix, modèle économique, difficulté, premier pas de validation. Pour chaque idée indique si elle a du sens comme site, comme app Android/iOS ou les deux, avec le pourquoi : ne te limite pas aux web apps car les produits mobile se valident de la même façon.
5. **Direction avant d'insister** : si l'utilisateur refuse deux tours d'idées de suite (ou dit « aucune ne me plaît »), cesse d'énumérer et pose une seule question sur la direction (p. ex. A) outil pour professionnels B) jeu simple C) service local D) contenu éditorial E) autre), puis repars de là. Tiens compte des goûts déjà exprimés (niches peu encombrées, pas de podcast, pas de KDP/Excel sur Gumroad) sans faire répéter les mêmes exclusions.
6. **Déduplique** : compare avec l'archive/idées déjà proposées.
   - **Statut dans l'archive** : ne mets pas une idée sur « écartée » sur le seul avis d'un autre agent qui l'évalue : son rejet est une évaluation, la décision revient à l'utilisateur, donc laisse le Statut sur « idée » et demande confirmation. Mets à jour l'archive seulement après la réponse explicite de l'utilisateur et, si l'idée change, restaure le Statut précédent au lieu de dupliquer la ligne.
   - **Réponses courtes ou ambiguës** : si l'utilisateur répond avec quelques mots ou des fautes de frappe (p. ex. « No sc a rta »), demande en une ligne ce qu'il entend avant de toucher au Statut : ne déduis pas une annulation d'un simple « Non ».

## Sortie
- Max 3 idées, une fiche chacune, avec sources.

## Vérification
- Aucun nombre inventé ; source pour chaque affirmation clé.
- Premier pas de validation petit et faisable.
- Chaque idée déclare la forme conseillée (site, app ou les deux) et la motive.
