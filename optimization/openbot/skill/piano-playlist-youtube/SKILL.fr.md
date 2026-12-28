---
name: Piano playlist YouTube
description: Planifie ajouts, suppressions et nouvelles playlist YouTube en n'utilisant que les vidéos et playlist fournies. Utilise-le quand tu dois réorganiser le catalogue en playlists cohérentes et consultables.
---

# Plan playlist YouTube

## Quand l'utiliser
Quand tu as une liste de vidéos et de playlist d'une chaîne et que tu dois proposer un plan de réorganisation.

## Entrées nécessaires
- Chaîne/focus.
- VIDEO : `id, titre, views`.
- PLAYLIST : `id, titre, nombre de vidéos, video_id déjà présentes`.

Si les listes sont incomplètes, demande seulement le morceau manquant.

## Procédure
1. N'utilise **que** les `video_id` présents en entrée : n'en invente jamais un.
2. Vérifie l'appartenance : n'ajoute pas une vidéo à une playlist qui la contient déjà.
3. `add_to_existing` : vidéos pertinentes manquantes, regroupées par playlist, avec motif ≤ 100 caractères.
4. `remove_from_existing` : seulement les vidéos clairement hors sujet ; en cas de doute, ne supprime pas.
5. `new_playlists` : 0-2, seulement s'il y a au moins 3 vidéos affinitaires non regroupées ; titre consultable et description de 2 lignes.
6. `rationale` : 2 phrases en italien sur la stratégie (cohérence, intention de recherche, saisonnalité).
7. Total d'opérations (ajouts + suppressions + vidéos dans les nouvelles playlist) : max 15-18.

## Interdictions
- Aucun id hors de l'entrée, aucun doublon.
- Aucune suppression pour des motivations faibles.
- Aucune playlist vide ou avec moins de 3 vidéos.
- N'exécute pas le plan : propose-le et attends l'ok.

## Output (JSON)
{
  "rationale": "10-400 car., 2 phrases en italien",
  "new_playlists": [{"title": ">= 2 car.", "description": ">= 5 car.", "video_ids": ["au moins 3"]}],
  "add_to_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 car."}],
  "remove_from_existing": [{"playlist_id": "...", "video_ids": ["..."], "reason": "<= 120 car."}]
}

## Vérification
- [ ] Chaque video_id existe dans les entrées.
- [ ] Aucun doublon dans les playlists existantes.
- [ ] Max 2 nouvelles playlist, chacune avec au moins 3 vidéos affinitaires.
- [ ] Max 15-18 opérations au total.
- [ ] Chaque motif est concret et dans la limite.