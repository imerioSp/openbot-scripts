---
name: livraison-design-maquette
description: Procédure pour produire des fiches de design et des maquettes HTML/CSS statiques pour des web apps (tokens, layout, composants et états, checklist visuelle et vérification à l'œil). Utilise-la quand une maquette ou une fiche de design pour une web app doit être livrée.
---

# Livraison design et maquette

Objectif : livrer des fiches de design et des maquettes statiques (HTML/CSS) avec tokens, layout, composants et états, plus une checklist visuelle. Aucun code de production, aucun déploiement, aucun texte final.

## Contraintes
- Seul du matériel statique et relisible : pas de logique applicative.
- Le microcopy final, les textes légaux et l'audit d'accessibilité complet relèvent d'autres rôles : utilise des placeholders signalés et nomme qui s'en occupe.
- Ne publie pas, ne déploie pas, ne dépense pas, ne collecte pas de données.

## Étapes
1. Clarifie uniquement ce qui est nécessaire : objectif, public, contenus disponibles et marque. S'il manque quelque chose, propose un défaut sensé et signale-le.
2. Remplis la fiche de tokens : couleurs primaires/sémantiques et contraste, typographie et échelles, espacement de base (4px), rayons, ombres, focus ring, états (vide, erreur, focus, hover, disabled, chargement). Hérite des tokens existants du projet au lieu de les inventer.
3. Définis le layout et la hiérarchie : points de rupture (ex. 320, 768, 1280 px), composants réutilisables, états pour chaque composant.
4. Produis la maquette en HTML statique dans un dossier par projet sous /data/OpenBot/Shared. Inclus les états principaux, pas seulement le cas favorable.
5. Écris une checklist visuelle : quoi regarder, où, critère, comment vérifier à l'œil (desktop, mobile, zoom 200%, dark mode si prévu).
6. Termine par : l'objectif de la proposition, les tokens/valeurs utilisés, comment vérifier à l'œil, ce qui n'a pas été vérifié (ex. appareils réels, styles calculés) et qui doit faire l'étape suivante.

## Vérification
- La maquette s'ouvre sans erreurs et tous les états prévus sont là.
- La checklist est en français et indique comment contrôler à l'œil.
- Aucun fichier de production, aucun déploiement, aucune dépense.
