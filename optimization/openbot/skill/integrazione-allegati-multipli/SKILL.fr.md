---
name: Intégration multi-pièces jointes
description: "Intègre plusieurs pièces jointes (JSON, JSONL, CSV) dans une base de données ou un dataset en un seul tour, un fichier à la fois avec des checkpoints : valide, compare les doublons, enregistre les enregistrements et rapporte les comptages par fichier. Utilise-la quand plusieurs fichiers arrivent à fusionner ou quand un tour long avec beaucoup de pièces jointes peut échouer à mi-chemin."
---

# Intégration multi-pièces jointes

## Résultat attendu

Toutes les pièces jointes valides sont intégrées sans doublons, et un fichier cassé ou un tour interrompu ne perd pas le travail déjà fait ni n'oblige l'utilisateur à renvoyer les fichiers.

## Procédure

1. **Inventaire.** Énumère chaque pièce jointe avec nom, taille et nombre d'enregistrements attendu. Si un fichier n'est pas lisible ou est tronqué, signale-le et poursuis avec les autres.
2. **Un fichier à la fois.** Valide la structure avant de toucher la base de données : parsing réussi, champs obligatoires présents, types cohérents. Un fichier non valide est sauté avec la raison, il ne bloque pas les autres.
3. **Clé de déduplication.** Décide la clé avant d'insérer (id externe, URL, nom+ville, hash de l'enregistrement) et compare chaque enregistrement à la fois avec la base de données et avec ce que tu as déjà inséré dans ce tour.
4. **Checkpoint.** Après chaque fichier sauvegardé sur disque, enregistre un petit état : fichier traité, enregistrements insérés et sautés, timestamp. Si le tour meurt, le retry repart de là sans dupliquer.
5. **Insertion par lots, une transaction par fichier.** Tout le fichier ou rien : ne laisse pas un fichier intégré à moitié.
6. **Vérification finale.** Compte les enregistrements dans la base avant et après et compare avec le checkpoint. Rapporte pour chaque fichier : lus, valides, insérés, doublons sautés, erreurs.

## Contraintes

- Après une erreur partielle, ne demande pas à l'utilisateur de renvoyer les fichiers : reprends depuis le checkpoint.
- Ne te fie pas aux comptages déclarés : compte les enregistrements réels.
- Un doublon est sauté, pas mis à jour, si l'utilisateur n'a pas demandé un merge.
- Ne colle pas les pièces jointes entières dans le rapport : seulement les comptages et quelques exemples.
- Si une pièce jointe contient des données personnelles, ne les copie ni dans le checkpoint ni dans le rapport.

## Vérification

- Base de données : enregistrements totaux = enregistrements initiaux + insérés, et aucun doublon sur la clé.
- Pour chaque fichier il existe un checkpoint marqué terminé, ou la raison du rejet.
- Le rapport contient les cinq comptages par fichier.