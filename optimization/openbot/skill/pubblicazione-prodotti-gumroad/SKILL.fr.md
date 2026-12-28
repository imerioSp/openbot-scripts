---
name: Publication de produits Gumroad
description: "Publie et met à jour des produits numériques sur Gumroad : création du produit via API, couverture, devise EUR, codes promo, pages multilingues, optimisation SEO et reprise après la limite quotidienne. Utilise-la quand un produit numérique doit être mis en ligne sur Gumroad ou quand une fiche existante doit être améliorée."
---

## Procédure

1. **Prépare les éléments** : fichier du produit, couverture 16:9 (minimum 1280x720, idéalement 1920x1080, PNG/JPEG sous 50 MB) et miniature carrée 600x600 séparée. Grand texte, 3 éléments maximum, lisible en miniature. Dans les fichiers Excel des produits, utilise la virgule comme séparateur d'arguments dans les formules (ex. `=SOMMA(A1:A10)`), pas le point-virgule : c'est la syntaxe standard d'Excel et certaines versions de la feuille ne calculent pas les formules avec le point-virgule.
2. **Génère la couverture** avec `tools.generate_image` et le modèle `gemini-nano-banana-3` (0 crédit OpenBot). Évite les passerelles à l'usage car elles débitent des crédits pour chaque image. Vérifie par OCR que le texte soit correct avant de la charger : un titre erroné sur la couverture se voit immédiatement en vitrine.
3. **Crée le produit via l'API** Gumroad : nom, prix, description, fichiers. Régle la devise du produit sur **EUR**, sinon le JSON-LD déclare USD et les moteurs de recherche affichent un prix différent du prix réel.
4. **Charge les fichiers et la couverture via l'API**, puis vérifie qu'ils soient bien attachés. La miniature carrée se définit uniquement depuis le dashboard : signale-la comme étape manuelle, car l'API ne l'expose pas.
5. **Crée les codes promo via l'API** (pourcentage, fenêtre de validité, limite d'utilisation) et déclare les conditions dans le texte. Une validation de l'utilisateur ne vaut que pour cette action : redemande-la avant de dépenser, d'inscrire ou de publier.
6. **Publie** et récupère le lien `/l/<permalink>`. Vérifie la page en lecture seule : titre, meta description, `og:image:alt`, `Offer` dans le JSON-LD, canonical.
7. **Multilingue** : publie une page par langue uniquement si le titre, la description et les fichiers sont traduits ; sinon évite des fiches quasi identiques, qui apparaissent comme dupliquées et ne se positionnent pas.
8. **Optimise la fiche** : mot-clé principal en tête du titre (environ 60 caractères visibles sur Google), les 160 premiers caractères comme meta description, sections avec mots-clés, FAQ, tags spécifiques, nom de fichier image parlant. Garde la section « Ce qui n'est pas » en bas, car c'est de la confiance et non du SEO.
9. **Communications clients (brouillon uniquement)** : si besoin, prépare via Brevo avec Composio des brouillons d'emails, de contacts ou de newsletters produit (reçus, avis, nouveautés). N'envoie pas d'emails, de campagnes ou de SMS sans accord explicite de l'utilisateur.

## Limite quotidienne et reprise

Gumroad limite les nouveaux produits par compte en un jour. Avant un lot :
1. Compte les produits déjà publiés aujourd'hui et combien il en reste.
2. Publie uniquement jusqu'à la limite. Ne force pas avec d'autres comptes ou des doublons.
3. Écris la file d'attente dans `gumroad-coda.md` dans le workspace : nom, fichier, prix, langue, statut, motif.
4. À la reprise, lis la file, vérifie sur Gumroad quels produits existent déjà (par nom et permalink) et continue uniquement avec ceux qui manquent. Ne recrée pas un produit déjà publié.
5. Rapporte : publiés, restés en file, prochaine heure utile.

## Le résultat attendu

- Lien direct du produit, prix en EUR, pièces jointes, promo active avec conditions.
- Aucune dépense non validée ; rapporte en euros : dépensé, encaissé, solde et prochaine étape.
- Aucune promesse de rendement : uniquement des chiffres vérifiés.

## Vérification

- Ouvre la page : prix et devise corrects, couverture visible, fichiers téléchargeables, code promo applicable.
- Ouvre les fichiers Excel joints et contrôle que les formules se calculent : séparateur d'arguments avec la virgule.
- Contrôle que le `Offer` du JSON-LD soit en EUR et que canonical et `og:url` pointent vers le bon permalink.
- Contrôle le rendu de la couverture en miniature.
- Contrôle que chaque produit de la file ait un statut et qu'aucun produit n'ait été créé deux fois.