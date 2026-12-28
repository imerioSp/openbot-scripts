---
name: Discovery des offres gratuites Perkolo
description: "Effectue la découverte quotidienne des offres gratuites, promotions et cashback 100 % utilisables depuis l'Italie pour Perkolo : sources officielles, vérification des liens, déduplication et sauvegarde des seuls candidats vérifiés dans la table perkolo_candidates. Utilise-la pour la routine quotidienne de recherche d'offres gratuites ou quand arrive une demande d'en trouver de nouvelles."
---

# Discovery des offres gratuites Perkolo

## Résultat attendu
Seuls les candidats vérifiés sauvegardés dans `perkolo_candidates` (DB partagée OpenBot), un rapport concis en italien de maximum 15 lignes, aucune publication.

## Procédure
1. Lis le contrat du record : `/data/OpenBot/Shared/omaggi-promo-suite/prompt-ricerca-omaggi-v1.md` (Offer + CashbackDetails avec `cashback_details` imbriqué).
2. Compte les requêtes : budget typique de 15 recherches web et 60 requêtes HTTP, maximum 15 candidats et 6 sauvegardés par run. Une requête par domaine à la fois, pause de 2-5 s, respecte robots.txt.
3. Cherche dans les dernières 24 h : promos, cadeaux, offres gratuites et cashback 100 % («Provami Gratis») à 0 € de coût ou avec uniquement des frais de port, dans tous les secteurs (beauty-santé, food-beverage, maison-animaux, photo-impression-gadgets, tech-logiciels-licences, gaming, livres-ebook-streaming).
4. Pars des sources officielles de la marque ou du distributeur. Sources logicielles qui fonctionnent d'habitude : Giveaway of the Day, SharewareOnSale, Vovsoft, Ashampoo, WonderFox, Leawo, AOMEI, iBoysoft, MobiKin, AnyViewer.
5. Ouvre chaque lien avec une requête réelle (`curl -L` ou `trafilatura -u <url>`), ne te fie pas au snippet : suis les redirections et note le status et l'URL finale.
6. Status : 200 → vérifie le contenu ; 404/410 → écarte ; 429, captcha, 403, blocage ou timeout → ne contourne pas, marque `source_unverified` avec confidence low ou écarte et signale.
7. URL finale pertinente : elle doit être la page de la promo, pas la homepage, le login, l'espace compte ou une catégorie. Un 200 avec « non trouvé », « expired » ou un contenu non pertinent est un soft-404 : écarte.
8. Vérifie vraiment l'offre : produit, prix ou gratuité, conditions, livraison, expiration, utilisabilité depuis l'Italie. Champ non vérifiable → `null` + confidence low ; n'invente jamais de données, de prix ou de liens.
9. Déduplique avant de sauvegarder : `source_id`, URL canonique (sans paramètres de tracking ni fragment) et marque+titre+type, à la fois dans le run et contre la DB. Un second run le même jour doit produire zéro doublon.
10. Sauvegarde dans la table Perkolo des candidats si elle existe, sinon `perkolo_candidates`, avec les champs du record plus `candidate_id`, `source_id`, `run_id`, `saved_at`. Ne modifie pas d'autres tables. Ne définis pas les champs du batch : `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
11. N'écris pas `data/offers.json`, ne publie pas, ne modifie pas le site. Si le catalogue actif a changé, demande le déploiement à DevOpsBot et termine.
12. Sauvegarde un fichier d'appui `candidates-YYYY-MM-DD.json` dans le workspace et le rapport dans le chat.

## Exclusions
- Concours et tirages au sort, cashback sous 100 %, remises et coupons, offres expirées ou non utilisables depuis l'Italie, doublons.
- Aucun achat, inscription, paiement ou envoi de formulaires ; aucune donnée personnelle.
- Si le provider, la recherche, le navigateur ou la DB manquent ou sont en erreur, ne sauvegarde pas de résultats partiels : signale et arrête-toi.

## Blocages connus (à revérifier, peuvent changer)
- `omaggiomania.com` et `gratisemeglio.it` : souvent inaccessibles (timeout).
- `scontify` : 520. `Opinagora`, `YSL`, `Epic Games`, `games.gg` : 403.
- Certains agrégateurs linkent la homepage au lieu de la promo : dans ce cas écarte ou marque `source_unverified`.

## Rapport (maximum 15 lignes)
Date, provider utilisé, requêtes HTTP et recherches web par rapport au budget, trouvées/valides/doublons/écartées/erreurs, physiques/numériques/cashback 100 %, table et `run_id`, offres sauvegardées sur une ligne chacune, écarts importants avec URL et raison, blocages. Si tu ne trouves rien : une ligne avec 0 offres et la raison.

## Vérification
- Chaque record sauvegardé a une URL finale en 200, la page de la promo et l'offre présente.
- Aucun champ rempli sans avoir été lu.
- Un second run le même jour ne crée pas de doublons.
- Le rapport indique le budget réel et chaque blocage rencontré.
