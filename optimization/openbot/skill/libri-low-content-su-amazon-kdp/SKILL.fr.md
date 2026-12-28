---
name: Livres low-content sur Amazon KDP
description: "Crée et valide des livres low-content (planner, journaux, carnets) à
  publier sur Amazon KDP comme une pipeline : recherche de niches avec données
  US/IT et outils gratuits, brouillon, révision PDF/couverture selon les
  recommandations KDP, métadonnées validées SEO et gate humain avant chaque
  téléversement. Utilise-la quand l'utilisateur demande un produit KDP à faible
  contenu ou un plan pour le vendre avec peu de capital."
---

# Procédure

## 1. Définis le mandat et la pipeline
- Lis le registre du projet : budget, solde, dépenses approuvées, revenus et deadline.
- Orchestrale le travail comme une pipeline : recherche de niches, sélection et brouillon, révision PDF et couverture, métadonnées SEO, approbation humaine, téléversement en brouillon. Ne saute pas une phase : chacune produit un artefact et un résultat enregistré.
- Enregistre les niches, snapshots, livres, reviews, métadonnées et log dans les tables `kdp_*` au fur et à mesure que la pipeline avance ; ne supprime pas les lignes existantes.
- Ne dépense pas, ne t'inscris pas, ne téléverse rien et ne publie rien sans approbation explicite de l'utilisateur pour cette action unique : une approbation ne vaut que pour cette action.
- Si le registre n'existe pas, crée-le avec le budget et la deadline convenus.

## 2. Recherche de niches avec données US/IT et outils gratuits
- Pars de candidats spécifiques, pas d'un carnet générique : cherche un public qui se reconnaît dans une phrase, une occasion cadeau et un achat répétable.
- Rassemble des données par pays, au moins US et IT : volume de recherche, nombre de concurrents sur Amazon et intérêt de la niche. Utilise d'abord les outils gratuits et les connecteurs déjà disponibles ; n'active pas de services payants sans approbation.
- Utilise l'autocomplete d'Amazon et de Google pour la requête principale ; compte les résultats sur Amazon ; ouvre les 10 premiers produits et note prix, avis, BSR, nombre de pages et positionnement.
- Traite le BSR comme une simple estimation : convertis-le avec un calculateur public et déclare que c'est une estimation, pas une donnée officielle Amazon.
- Classe les niches et sauvegarde les résultats dans `kdp_*`.
- Décision : si l'autocomplete ne confirme pas la demande dans la langue choisie, change de langue, de marché ou de niche. Ne choisis pas une niche seulement parce que la concurrence est basse.
- Si Amazon bloque le fetch, n'invente pas les chiffres : fais la vérification manuelle ou déclare la donnée comme non vérifiée.

## 3. Choisis le marché et le positionnement
- Pars du marketplace où il existe de l'autocomplete et des résultats réels dans la langue du public : Amazon.com pour l'anglais, Amazon.it pour l'italien. Ne présume pas que le marché avec le moins de concurrence est le bon.
- Écris le titre et le sous-titre avec le mot-clé principal dans les premiers mots, sous 200 caractères, sans marques, sans `free` ni `best` et sans tout en majuscules.
- Prépare 7 emplacements de mots-clés de 50 caractères maximum, sans répéter des mots déjà présents dans le titre ; inclus des variantes sans accent et l'intention cadeau.

## 4. Produis le manuscrit
- Définis une structure répétable : introduction, sections principales, pages spéciales, notes et disclaimer s'il y a des conseils médicaux ou financiers.
- Pour un journal ou un planner vise environ 100 pages utiles ; vérifie quand même le minimum KDP pour le format choisi.
- Génère le texte avec un script ou un flux reproductible, pas à la main page par page.
- Vérifie avec un script : nombre de pages, marqueurs de section, absence de mots interdits ou de claims absolus, présence du disclaimer.
- Ne passe pas à la révision sans un brouillon complet et son résultat enregistré dans `kdp_*`.

## 5. Révision et mise en page du PDF intérieur
- Utilise le trim convenu, en général 6x9 in.
- Applique les marges KDP selon le nombre de pages : dans le projet 0,7 in en horizontal et 0,6 in en vertical ; ajoute une marge de sécurité.
- Incorpore les polices et vérifie que chaque page ait la dimension exacte, pour 6x9 : 432x648 pt.
- Vérifie la page de copyright, le disclaimer et la cohérence entre texte, images et métadonnées du document.
- Vérifie le PDF avec `pdfinfo` et `pdffonts`, puis avec le Previewer KDP avant le téléversement.
- Enregistre la review dans `kdp_*` et corrige avant de passer à la couverture.

## 6. Prépare la couverture wrap
- Calcule le dos : pages × épaisseur du papier. Pour du papier blanc, utilise la valeur KDP courante et arrondis par excès. Recalcule le dos chaque fois que le nombre de pages change.
- Ajoute bleed et zone de sécurité ; utilise 300 dpi et un profil de couleur adapté à KDP.
- Contrôle que le dos, la largeur et la hauteur correspondent à l'intérieur et au format choisi.
- Vérifie la zone barcode libre, la safe zone, le contraste, la hiérarchie et la lisibilité en thumbnail ; fais une review visuelle avant de la considérer définitive.
- Génère l'art à coût nul quand c'est possible et mets le blurb au dos.
- Enregistre la review de la couverture dans `kdp_*`.

## 7. Prépare et valide la fiche SEO
- Fixe 9,99 € ou 9,99 $ : sous 9,98 la royalty passe à 50%.
- Calcule la royalty avec : prix × 60% − coût d'impression, pour la distribution Amazon. Vérifie toujours le coût d'impression dans le calculateur KDP.
- Exemple de contrôle : 120 pages n/b en Italie à 9,99 € rapportent environ 3,80 € nets ; à 6,99 € ils descendent à environ 1,31 €.
- Prépare la description, les catégories, les 7 mots-clés et le nom d'auteur. Ne promets pas de rendements.
- Fais valider les mots-clés, les catégories et l'ouverture de la description par une review SEO ; sauvegarde la version validée dans `kdp_*`.

## 8. Demande l'approbation, téléverse en brouillon et publie
- Fais approuver avec une card explicite : nom d'auteur, couverture, fiche, prix et téléversement. Indique montant, risque et motif.
- Téléverse uniquement en brouillon après l'approbation et enregistre-le dans `kdp_*`.
- Publie uniquement avec un oui explicite et séparé : ne presse pas Publish sans confirmation.
- Ne touche pas aux comptes ou aux cartes et n'utilise pas d'argent non approuvé.
- S'il manque une donnée nécessaire, comme l'auteur, le contact, le marketplace ou le prix, arrête-toi et demande-la : ne l'invente pas.

## Forme voulue pour le résultat
- Réponds bref, en italien, concret, en euros : dépensé, encaissé, solde, prochain pas.
- S'il n'y a rien de nouveau, écris seulement `Nessuna novità, saldo X €` et, s'il y en a, le produit ou l'idée proposée.
- Livre des fichiers locaux prêts et avec des noms clairs : intérieur PDF, couverture, script de build et fiche KDP.
- Mets à jour le registre avec les chiffres vérifiés et les idées écartées avec le motif.
- Pas d'enthousiasme factice ni de promesses de rendement.

## Comment vérifier
- Demande confirmée par l'autocomplete et le comptage des résultats ; données manquantes déclarées comme telles.
- Données des niches US/IT et reviews associées sauvegardées dans les tables `kdp_*`.
- Titre et sous-titre sous 200 caractères ; 7 mots-clés dans 50 caractères, sans répéter des mots du titre.
- PDF intérieur avec les pages exactes, dimensions correctes, polices incorporées, marges KDP, copyright et disclaimer.
- Couverture avec dos calculé et dimensions cohérentes avec l'intérieur.
- Métadonnées validées SEO et sauvegardées dans `kdp_*`.
- Prix 9,99 et royalty recalculée, pas estimée de mémoire.
- Approbation de l'utilisateur enregistrée avant chaque téléversement ou publication ; aucun upload sans gate humain.