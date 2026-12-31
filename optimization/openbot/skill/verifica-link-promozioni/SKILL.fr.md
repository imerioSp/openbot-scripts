---
name: Vérification des liens de promotions
description: "Vérifie les liens des promotions et des cadeaux en ouvrant vraiment la
  page : confirme que l'offre existe, écarte les pages génériques ou non pertinentes et
  marque comme non vérifiées celles bloquées. Utilise-la avant d'enregistrer un
  candidat."
---

# Vérification des liens de promotions

## Procédure
1. Partir du candidat avec l'URL, la marque, le titre et le type obtenus par la recherche.
2. Canonicaliser l'URL (retirer les paramètres de tracking et les fragments) et l'utiliser comme clé de dédoublonnage.
3. Ouvrir l'URL avec une vraie requête HTTP vers la page : ne pas se fier au seul snippet de recherche, car le snippet peut décrire une offre expirée ou différente de celle publiée.
4. Faire une requête par domaine à la fois, avec une pause de 2-5 secondes, et respecter robots.txt.
5. Suivre les redirects et noter le statut final et l'URL finale.
6. Interpréter le statut : 200 → continuer ; 404/410 → écarter ; 429, captcha, blocage ou timeout → ne pas contourner, marquer `source_unverified` avec `confidence` low ou écarter, et signaler le blocage.
7. Contrôler l'URL finale : elle doit être la page de la promo, pas la homepage, le login, la zone compte ou une page générique de catégorie.
8. Lire le contenu de la page : vérifier que l'offre soit réellement là (produit, prix ou gratuité, conditions, livraison, échéance, utilisable depuis l'Italie). Un 200 avec « non trouvé » ou un contenu non pertinent est un soft-404 : écarter.
9. Si la promo est présente et valide, construire le record Offer + CashbackDetails (`cashback_details` imbriqué) avec uniquement les données lues sur la page.
10. Champ non vérifiable → `null` + `confidence` low ; ne jamais inventer de données, prix ou liens. `notes_flags` autorisés : `price_to_verify`, `manual_review`, `shipping_risk_low`, `source_unverified`, `trial_renewal`.
11. Avant d'enregistrer, chercher dans le DB partagé OpenBot le même `source_id`, l'URL canonique ou marque+titre+type ; s'il existe, sauter, ou ne mettre à jour qu'avec de meilleures données vérifiées, pour qu'une seconde run ne crée pas de doublons.
12. Enregistrer dans la table il progetto des candidats si elle existe, sinon créer seulement `progetto_candidates` avec les champs du record plus `candidate_id`, `source_id`, `run_id`, `saved_at`. Ne pas modifier ni supprimer d'autres tables.
13. Ne pas renseigner les champs assignés par le batch : `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
14. Ne pas écrire `data/offers.json`, ne pas publier et ne pas modifier le site.

## Exclusions
- Écarter concours et tirages, cashback sous 100 %, réductions et coupons, offres expirées ou non utilisables depuis l'Italie, et les doublons.
- Si provider, recherche, browser ou DB sont absents ou en erreur, ne pas enregistrer de résultats partiels : signaler et s'arrêter.
- Aucun achat, aucune inscription, aucun paiement, aucun envoi de formulaire ; aucune donnée personnelle.

## Résultat attendu
- Seulement des candidats vérifiés enregistrés dans le DB ; chaque écart avec l'URL et le motif.
- Rapport dans le chat en italien, sec, 15 lignes maximum : date, provider utilisé, requêtes HTTP et recherches web par rapport au budget, trouvés/valides/doublons/écartés/erreurs, physiques/numériques/cashback 100 %, tableau et `run_id`, blocages. Si rien n'est trouvé, une ligne avec 0 offres et le motif.

## Vérification
- Chaque record enregistré a une URL finale 200, la page de la promo et l'offre réellement présente.
- Aucun champ rempli sans avoir été lu ; les non vérifiables sont `null` avec confidence low.
- Une seconde run le même jour produit zéro doublon.
- Le rapport indique le budget réellement utilisé et chaque blocage rencontré.
