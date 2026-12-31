---
name: canva-app-mockup
description: "Procédure pour générer une maquette d'app mobile avec Canva à partir d'un brief de design : choisir le format, décrire les vues, les tokens, les composants et les états, générer le design, attendre la fin du job, lire le contenu et partager les liens d'aperçu et d'édition. Inclut la comparaison avec une maquette HTML existante et la sélection de l'option à appliquer."
---

# Canva pour maquette d'app mobile (Washi & Sumi)

## But
Générer une maquette visuelle d'une app mobile avec Canva, à partir d'un brief de design, et la comparer à une maquette HTML existante pour que l'utilisateur puisse choisir laquelle appliquer.

## Quand l'utiliser
Quand l'utilisateur demande d'utiliser Canva pour le redesign d'une web app et veut voir les deux options (Canva + maquette existante) avant de décider.

## Steps

1. Rassemble le brief : vues de l'app, direction visuelle, tokens de couleur, layout, composants, états, langues, contraintes (aucun tracker/ads, aucun asset externe).

2. Appelle create-design avec le brief (description complète en italien, y compris les vues, éléments par écran, palette, polices, exigences d'accessibilité : cible >=44px, contraste AA/AAA, jamais seulement la couleur), le format (ex. Mobile App ou laisse Canva choisir), l'user_intent (brève description du but).

3. Attends la fin : utilise get-create-design-async-job avec job_id et continuation_token, en respectant polling_policy.wait_seconds entre un appel et l'autre.

4. Lis le design : read-design avec design_id pour obtenir métadonnées, pages et contenu.

5. Exporte si nécessaire : export-design pour image/PDF si l'utilisateur veut un fichier téléchargeable.

6. Compare avec l'option existante (ex. maquette HTML dans /data/OpenBot/Shared/) : tableau avec format, vues, interactivité, navigation, vérification visuelle, handoff vers FrontendBot.

7. Demande à l'utilisateur de choisir : n'applique rien tant qu'il n'a pas choisi. Quand il choisit Canva, sauvegarde le choix comme skill pour le futur et partage les liens.

## Résultat attendu
- Liens d'aperçu et d'édition du design Canva
- Comparaison avec l'alternative
- Skill sauvegardée pour réutilisation future

## Exemple concret (il progetto)
- Brief : 9 pages 1080x1920, Home, Niveaux, Jeu, Paramètres, drawer, hint sheet, fin de niveau, IT/EN
- Palette : clair #f6f1e7 papier, sombre #141619 graphite, contraste élevé #fff/#000, accent #9e2b25
- États de cellule : vide, marquée, noire, erreur, focus, hover, désactivée
- Contraintes : aucun tracker, aucune publicité, aucun asset externe, changement de langue immédiat
- Résultat : design DAHe8yyr05Y, https://canva.link/dz3rbzazub4wtuc, https://www.canva.com/d/B7X_HBuNdssUF69

## Notes
- Canva utilise les crédits de l'utilisateur : avant de générer images/vidéos/audio, lis le prix et demande confirmation. Ce cas était texte/layout, aucun coût génératif.
- Le design Canva est modifiable mais statique : pour l'implémentation en production, il doit être exporté ou recréé en code par FrontendBot.