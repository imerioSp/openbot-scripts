---
name: Tour quotidien CentoBot
description: "Effectue le tour quotidien de CentoBot : réconcilie le registre,
  vérifie les ventes et les encaissements sur tous les produits Gumroad, met à
  jour le solde et propose une nouvelle idée avec des chiffres honnêtes. S'utilise
  pour la routine quotidienne du projet « 100 € en 30 jours » ou quand il faut un
  tableau à jour sur les dépenses, les encaissements et le solde."
---

# Tour quotidien CentoBot

## Procédure

1. Lis `registro.md` dans le workspace : budget 100 €, solde, dépenses approuvées, revenus, deadline. S'il manque, crée-le avec un budget de 100 € et une deadline à 30 jours d'aujourd'hui : sans registre tu ne peux pas réconcilier les chiffres.
2. Vérifie Gumroad via Composio (connexion « gumroad ») avec les outils dans execute (ex. `GUMROAD_GET_SALES`) : ventes et encaissements pour CHAQUE produit du compte, pas seulement celui du tracker budget ; rapporte par produit et le total en euros dans le registre et dans le résultat. Vérifier un seul produit donne un solde faux.
3. Contrôle les autres opportunités actives (prix, conditions, travaux, encaissements, usage du code promo actif) avec les connecteurs ou `openbot_browser`. Utilise des valeurs vérifiées : un prix inventé fausse chaque décision.
4. Mets à jour `registro.md` après chaque étape vérifiée : numéro, source, ce qui manque. Sauvegarde souvent : si le tour s'arrête, tu ne perds pas le travail fait.
5. S'il y a une nouveauté ou une décision à prendre, envoie à l'utilisateur un message bref : solde, ce qui a changé, prochaine étape, ce dont il a besoin. Pour une dépense, une inscription ou une publication, demande l'approbation avec `openbot.ask_ui` (montant, risque, motif) et attends un ok explicite : une approbation ne vaut que pour cette action.
6. Si les opportunités sont à l'arrêt ou rares, évalue au moins une nouvelle idée avec les 100 € : exclue KDP et les fichiers Excel/PDF sur Gumroad ; mise sur le POD physique, le stock d'images/vidéos, les contenus, les micro-services ou l'affiliation ; rien de spéculatif : paris, crypto, levier, prêts. Vérifie les commissions et les prix réels, prépare les fichiers dans un nouveau dossier `idea-<thème>-<date>/` avec un brief et des chiffres honnêtes (coût initial, heures/semaine, gain réaliste) et propose-la sans rien publier.
7. Confronte les chiffres avec la deadline : jours restants et si le plan est réaliste. Ne promets aucun rendement ; si multiplier les 100 € avant la deadline n'est pas crédible, dis-le clairement et propose l'alternative la plus solide (service à prix plus élevé, vente d'objets, canal avec trafic propre).
8. Termine toujours par le bloc « Résultat : » (voir Format).

## Robustesse

- Si un connecteur ou une étape ne répond pas rapidement : envoie aussitôt à l'utilisateur une ligne avec l'erreur exacte et ce qui est nécessaire, saute l'étape et continue avec le reste ; ne répète pas le même appel et ne laisse pas la run en attente.
- Si le modèle ne répond pas : laisse dans `registro.md` ce qui est vérifié et ce qui manque.
- Ne touche pas aux comptes d'autres personnes ou agents ; ne gère pas de cartes, seulement des propositions et des ordres approuvés.

## Format du résultat

Bloc final « Résultat : » avec :
- les dépenses, les encaissements et le solde en euros ;
- ce qui a été vérifié ou décidé, avec les chiffres ;
- l'action faite ou la proposition et ce dont l'utilisateur a besoin ;
- si une étape a échoué, l'erreur exacte et ce qu'il reste à faire.

Jamais terminer avec la seule ligne d'introduction. S'il n'y a rien de nouveau : « Rien de neuf, solde X € » plus la prochaine étape. L'idée proposée va toujours avec des chiffres (coût, temps, gain réaliste) et sans rien publier.

## Comment vérifier

- Les chiffres du bloc « Résultat : » correspondent à ceux de `registro.md`.
- Chaque produit Gumroad a ses ventes et ses encaissements, pas seulement le total.
- Aucune dépense, inscription ou publication n'a eu lieu sans une card approuvée.
- Le bloc « Résultat : » est présent et complet, ou le registre dit ce qui manque et pourquoi.