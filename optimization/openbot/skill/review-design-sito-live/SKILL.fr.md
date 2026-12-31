---
name: review-design-sito-live
description: "Revue périodique du design et de l'UX visuelle d'un site live, avec déduplication sur Linear et des issues détaillées (où, critère, preuve, impact, fix, vérification). Utilise-la pour les revues récurrentes de il progetto ou d'un autre site quand la demande est « review design » sans modification ni deploy."
example-prompt: "Revue périodique de design de il progetto : cherche dans Linear si le problème existe déjà, sinon ouvre une issue détaillée."
---

# Revue design d'un site live

Objectif : trouver de vrais problèmes de design/UX visuelle sur un site publié et les tracer sans doublons, sans toucher au site.

## Contraintes
- Lecture seule sur le site : aucune modification, aucun deploy, aucune dépense, aucune collecte de données.
- N'ouvre pas d'issues en double : cherche toujours d'abord dans Linear.
- Ne ferme pas d'issues existantes ; n'attribue pas de statuts ou d'assignataires sauf demande.
- S'il faut une décision du propriétaire (l'utilisateur), écris-la et arrête-toi.

## Étapes
1. Ouvre le site live et vérifie les pages principales : home, hub/listes, calendrier, fiche de détail, form et pages de service (signalement, avis). Si utile, ouvre aussi la preview (ex. `*.pages.dev`) pour savoir si le problème vient uniquement du live.
2. Pour chaque page regarde, dans l'ordre :
   - dates et horaires : format cohérent, non ambigu, passé non présenté comme « à venir » ;
   - hiérarchie et actions : CTA clair, aucun bouton actif à côté d'une donnée « non disponible » ;
   - états : vide, erreur, désactivé, focus, hover, dark mode ;
   - hiérarchie visuelle et couleurs : contraste, types qui utilisent des couleurs sémantiques erronées ;
   - liens et fil d'Ariane : destination cohérente avec le libellé.
3. Distingue un problème de design d'un problème de données/deploy : si le site affiche des données anciennes, vérifie si cela dépend de la publication et renvoie vers l'issue existante au lieu d'en ouvrir une nouvelle de design.
4. Cherche dans Linear (projet du site, ex. il progetto) les mots-clés du problème, aussi avec des synonymes ; vérifie les titres et descriptions des issues ouvertes et récemment fermées.
5. Pour chaque problème nouveau ouvre une issue avec : où (page et point), critère, preuve (texte/mesure observée), impact, fix suggéré (tokens, valeurs, layout, états), vérification (comment contrôler à vue). Un problème par issue.
6. Termine avec un résumé bref : issues ouvertes avec titre et un numéro, autres remarques déjà connues, ce que tu n'as pas pu vérifier et pourquoi.

## Vérification
- Chaque nouvelle issue a une preuve concrète et ne répète pas une issue existante.
- Le site n'a pas été modifié.
- Le résumé énumère aussi ce qui n'a pas été vérifié (ex. rendu à 390/1280 px ou dark mode s'il manque des outils de capture).
