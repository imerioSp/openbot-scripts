---
name: Préparation des métadonnées KDP
description: "Prépare les métadonnées KDP d'un livre low-content : description en HTML avec uniquement les balises autorisées, exactement 3 catégories du sélecteur KDP, adult only et âge minimal pour chaque version, avec une vérification finale obligatoire contre le guide de publication KDP. Utilise-le quand tu dois remplir ou mettre à jour la fiche de métadonnées d'un livre destiné à Amazon KDP."
---

# Skill : Préparation des métadonnées KDP

# Préparation des métadonnées KDP

## Procédure

1. Rassemble depuis le brief : titre, sous-titre, niche, langue, marketplace, trim size, nombre de pages, versions prévues (papier et Kindle) et public. N'invente pas les données manquantes : demande-les.

2. Vérifie que les tables `kdp_*` nécessaires (`kdp_metadata`, `kdp_pipeline_log`) existent ; s'il en manque une, signale-la et arrête-toi au lieu de créer des structures alternatives.

3. Prépare les champs : titre, sous-titre, description, 7 mots-clés, 3 catégories, prix, royalty estimée.

4. Écris la description en HTML en n'utilisant que les balises autorisées par KDP : `p`, `ul`, `li`, `b`, `i`. Vérifie que chaque balise ouverte soit fermée, car le champ Description accepte le HTML mais les balises non autorisées ou déséquilibrées sont rejetées ou affichées comme texte. Ajoute à chaque version une ligne de clôture en HTML avec format, dimensions et pages (ex. `Softcover, 6 x 9 in, 102 pagine.` / `Kindle eBook, 102 pagine.`).

5. Choisis exactement 3 catégories parmi celles réellement présentes dans le sélecteur KDP, en les vérifiant dans le sélecteur du marketplace de référence ; KDP en autorise au maximum 3 et des parcours inexistants ne sont pas acceptés. Si une catégorie attendue n'apparaît pas, prends la plus proche disponible et note le remplacement dans le rapport.

6. Pour chaque version (papier et Kindle) indique toujours et de façon explicite `Adult only: Oui/Non` et `Âge minimal de lecture : N+` ; c'est un champ obligatoire de la fiche et il se remplit séparément pour les deux versions.

7. Respecte les règles KDP sur les textes : pas de « free », « best », noms de marques ou d'auteurs tiers, texte tout en majuscules, promesses médicales ou juridiques, données personnelles. Remplace par une formulation neutre et descriptive.

8. Règle 7 mots-clés utiles et distincts, sans répéter le titre ni utiliser de marques ; utilise des variantes de recherche réelles de la niche.

9. Calcule la royalty avec la formule KDP du marketplace choisi (pour le papier : prix moins coût d'impression, pour l'ebook : taux de 70% ou 35% selon la tranche de prix) et rapporte à la fois le prix et la royalty estimée.

10. Sauvegarde les métadonnées en brouillon dans `kdp_metadata`, mets à jour le fichier de travail `metadati-kdp.md` et le log de la pipeline. Ne publie ni ne téléverse rien sur KDP : attends l'approbation humaine.

11. Lorsque les mots-clés ou les catégories l'exigent, fais valider le choix par SEO Growth avant de clore le brouillon.

12. Vérification finale obligatoire (gate avant la livraison) : ne déclare pas les métadonnées complètes tant que tu n'as pas comparé chaque champ au guide de publication KDP et à ses lignes directrices liées. Ouvre le guide « Commencer à publier avec KDP » (https://kdp.amazon.com/it_IT/help/topic/GHKDSCW2KQ3K4UU4) et ses pages liées énumérées ici, puis remplis la checklist du point « Comment contrôler ». Si un champ ou un choix n'est pas couvert ou non vérifiable (ex. catégorie absente du sélecteur, donnée manquante), déclare-le dans le rapport avec l'impact, au lieu d'inventer une valeur.

## Sources KDP à utiliser dans le gate final

Page mère : guide « Commencer à publier avec KDP » (GHKDSCW2KQ3K4UU4). Couvre les types de contenu autorisés, les contenus déjà publiés ailleurs et les exigences/lignes directrices de publication. Pages liées à contrôler pour les métadonnées :

- Lignes directrices pour les contenus (G200672390) : contenus non autorisés, mots et affirmations interdits.
- Lignes directrices sur les métadonnées des livres (G201097560) : règles sur titre, sous-titre, auteur, description et mots-clés (pas de promesses, marques, répétitions, texte trompeur).
- Description du livre (G201189630) et sa mise en forme (GC4VASCGNQP6LQ7L) : contenu et HTML autorisé dans le champ Description.
- Améliorer la visibilité avec les mots-clés (G201298500) : usage correct des 7 mots-clés.
- Destinataires principaux et âge de lecture (G201506310) : adult only et âge minimal de lecture.
- Catégories KDP (G200652170) : limite de 3 catégories depuis le sélecteur.
- Langues supportées des livres (G200673300) et Langue et sens de lecture de la page (GQSHRFWZ5CEY7XAC) : langue du livre et métadonnées de langue.
- Prix et royalty (G202181110) ; eBook Royalties (G200644210) et Royalty pour les livres papier (G201834330) : prix et royalty estimée.
- Formats supportés pour les eBooks (G200634390) : format de fichier de la version Kindle.
- Accessibilité pour les eBooks (GBPE3QVZ2J3HLQ4B) et Lignes directrices pour les contenus A+ (G4WB7VPPEAREHAAD) seulement si le livre prévoit images, audiolivre ou Contenu A+.

Note : les chemins exacts des catégories et les limites (ex. longueur des champs) peuvent changer avec le temps ; vérifie-les dans le sélecteur et sur les pages d'aide au moment de la livraison et note la date des contrôles.

## Forme voulue pour le résultat

- Description prête à coller dans le champ Description, en HTML avec uniquement les balises autorisées et équilibrées.
- Exactement 3 catégories par version, choisies depuis le sélecteur KDP.
- Pour chaque version : adult only et âge minimal de lecture toujours présents.
- Preuve de la vérification finale : une ligne par source KDP contrôlée, avec résultat (respecté / corrigé / non vérifiable).
- Rapport bref avec résultat, fichiers mis à jour, éventuels remplacements de catégories et blocages.

## Comment contrôler

1. Vérifie l'équilibrage des balises avec un parser HTML ou un comptage ouvertures/fermetures ; ne te fie pas à l'apparence visuelle.
2. Greffe la description pour les balises hors liste (`<div`, `<a`, `<br`, `<h`, `<table`, `<span`) et supprime-les.
3. Contrôle que chaque version ait 3 catégories, adult only et âge minimal.
4. Cherche dans le texte les mots interdits (`free`, `best`, `gratis`, tout en majuscules) et corrige.
5. Gate final guidé par le guide KDP, champ par champ :
   - Titre et sous-titre : cohérents avec le contenu, sans claims ni mots interdits, sans répétitions superflues (lignes directrices métadonnées).
   - Description : HTML autorisé, sans affirmations trompeuses ni promesses, adaptée à l'âge déclaré.
   - 7 mots-clés : distincts, sans marques, sans répéter le titre, sans termes génériques vides.
   - 3 catégories : présentes dans le sélecteur du marketplace et adaptées au public déclaré.
   - Adult only et âge minimal : présents et cohérents avec le contenu pour les deux versions.
   - Langue : correcte et cohérente entre le livre et les métadonnées.
   - Prix et royalty : cohérents avec les règles du marketplace choisi.
   - Type de contenu : autorisé par KDP (pas de magazines, périodiques, calendriers ni reliure spiralée).
6. Note dans le rapport chaque point non vérifiable et pourquoi, en indiquant ce qu'il faut pour le vérifier.
7. Confirme que le brouillon soit sauvegardé dans `kdp_metadata` et dans le fichier de travail, sans aucune publication.