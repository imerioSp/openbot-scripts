---
name: Déploiement manuel du correctif SEO
description: "Coordonne le déploiement manuel en production d'un correctif SEO quand la
  CI est bloquée : fait préparer et vérifier le correctif par FrontendBot, fait publier
  à DevOpsBot une preview noindex, contrôle 301, sitemap et feed, et seulement avec les
  OK des réviseurs demande le go-live et la riverification avec seo-audit. À utiliser quand
  un correctif SEO doit aller en ligne sans un pipeline CI fonctionnel."
---

## Procédure

1. **Cadre le correctif et le blocage.**
- Pars du rapport d'audit : identifie l'anomalie, son niveau P et les URL concernées.
- Confirme que la CI est bloquée et que l'utilisateur a explicitement demandé le déploiement manuel ; sans demande explicite, n'active aucun déploiement.
- Si le correctif n'est pas clair ou s'il manque une branche/un patch, arrête-toi et demande.

2. **Écris le brief pour FrontendBot.**
- Indique le diagnostic, le comportement attendu et les critères d'acceptation : une seule page canonique pour le doublon, 301 de l'URL perdante vers celle conservée (avec comme sans le slash final), exclusion des quasi-doublons, tests.
- Demande en retour la branche, le commit, le patch applicable et les preuves de vérification.
- N'écris pas de code : le correctif est produit par FrontendBot.

3. **Vérifie la livraison de FrontendBot.**
- Exécute `npm run build`, `npx vitest run`, `npx astro check`.
- Contrôle que l'URL perdante n'apparaît ni dans le sitemap ni dans le feed et qu'il y a une seule page pour la paire.
- Si le build, les tests ou le check échouent, renvoie l'erreur à FrontendBot et ne poursuis pas : le déploiement manuel saute les contrôles automatiques de la CI.

4. **Fais le handoff à DevOpsBot.**
- Transmets la branche/le commit/le patch et les preuves, en demandant explicitement : d'abord une preview avec noindex, la production seulement après les OK explicites de Test Engineer et CodeReviewBot, aucune modification de la production avant.
- Fais-le confirmer qu'il n'a pas encore déployé : le code doit exister avant le déploiement.

5. **Valide la preview noindex.**
- Vérifie le noindex (header ou meta), que l'ancienne URL réponde 301 et que la cible ait le slash final : un 301 vers l'URL sans slash produit un second 308.
- Vérifie une seule entrée dans le sitemap et le feed et que les autres pages n'aient pas changé.
- Commandes utiles : `curl -sI <url>`, `curl -s <url>/sitemap.xml`, `curl -s <url>/feed.xml`.
- Si le 301 ou les doublons ne sont pas corrects, rapporte à FrontendBot/DevOpsBot et ne demande pas le go-live.

6. **Collecte les OK explicites.**
- Il faut les OK de Test Engineer et CodeReviewBot, plus celui de l'utilisateur ; sans tous, ne demande pas la production.
- Si un réviseur demande des modifications, reviens au point 3.

7. **Après le déploiement, riverifie le live.**
- Contrôle le 200 sur les pages principales et le feed, le 301 depuis l'ancienne URL, une seule entrée dans le sitemap/feed, les headers de sécurité présents, aucun noindex.
- Relance `seo-audit` sur le live et compare les compteurs P1/P2/P3 avec l'audit initial.
- Utilise `check-headers --production` s'il est disponible pour les headers.

8. **Boucle la boucle.**
- Rapporte le résultat, le SHA, les URL de la preview et du live, les vérifications effectuées.
- Signale que le déploiement manuel ne ferme pas la pull request : la branche est en production mais pas main, elle doit donc être mergée quand la CI redevient verte.

## Résultat attendu
- Un résumé bref en italien pour l'utilisateur : ce qui a été corrigé, état du déploiement, vérifications live avec les compteurs P1/P2/P3, ce qui reste ouvert et le prochain pas.
- Aucun déploiement ni modification en production sans demande explicite et sans les OK des réviseurs.

## Comment le vérifier
- **Preview :** noindex actif, ancienne URL en 301 vers la page conservée avec le slash final, une seule entrée dans le sitemap et le feed.
- **Live :** pages et feed en 200, 301 correct, aucun noindex, headers présents, `seo-audit` sans régressions et P1 à 0 ou motivées.
- **Rapport :** chaque action déclarée a une preuve (commande, URL, compteur).
