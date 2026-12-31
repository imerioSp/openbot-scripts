---
name: Déploiement avec approbateurs
description: Porte un déploiement en production après preview vérifiée, contrôles
  et approbations prévues, avec rollback prêt ; pour il progetto il faut les ok de
  Test Engineer et CodeReviewBot. Utilise-la pour promouvoir une preview ou un
  deployment Vercel/Cloudflare en production.
---

# Déploiement avec approbateurs

## Entrée
- Projet, environnement, URL ou id du déploiement candidat. S'il manque, prends le dernier déploiement prêt de la preview.

## Avant le déploiement
1. Identifie le commit et le SHA du candidat. Compare-le à la production actuelle. Règle : ne promeus pas un candidat ambigu, car le rollback et la vérification doivent renvoyer à un SHA précis.
2. Vérifie les checks CI : aucun rouge, aucun check en attente bloquant. Si le blocage dépend d'une cause externe au projet, ne fais pas de merge tant que la cause n'est pas résolue, car la CI reste la source de vérité pour le merge.
3. Ouvre la preview et fais un smoke test court : accueil, page principale, assets, console, mobile. Pour le détail, utilise la skill `Smoke test preview`. Règle : ne saute pas le smoke test, car un déploiement « réussi » peut quand même servir une page cassée.
4. Vérifie qu'il n'y a pas de migrations destructives ou de changements d'env non déclarés. Règle : arrête-toi s'ils apparaissent, car ils peuvent rendre le rollback incomplet ou risqué.
5. Si la CI est bloquée par des causes externes, vérifie le build de production en local et publie ou réutilise la preview. Règle : le build local vérifié ne remplace que la preuve de build, car la CI reste nécessaire pour le merge mais ne doit pas bloquer la mise en production.

## Approbation
- Prépare un récapitulatif (aussi avec `openbot.ask_ui`) contenant : ce qui part en production, SHA, URL de la preview, risques, plan de rollback et recommandation. Règle : inclus toujours le plan de rollback, car il faut une issue immédiate si la production se dégrade.
- Pour les déploiements il progetto, collecte les ok explicites de Test Engineer et CodeReviewBot après des checks verts ou, si la CI est bloquée par des causes externes, après build local vérifié et smoke test de la preview. Sans les deux ok, arrête-toi et rapporte le blocage.
- Une approbation ne vaut que pour ce déploiement. Si le SHA change, collecte de nouveau les approbations requises, car un nouvel artefact peut introduire des régressions différentes.
- Quand la preview, les contrôles (ou la vérification locale en cas de blocage CI externe) et les approbations prévues sont en ordre, procède sans attendre une autre confirmation de l'utilisateur ni le déblocage externe. Règle : ne demande pas de confirmations supplémentaires, car les approbations requises et le plan de rollback sont déjà le gate prévu.
- Dans une routine, procède uniquement si les approbations requises sont déjà présentes dans le contexte de la routine ; sinon rapporte et arrête-toi, car la routine ne peut pas remplacer un gate manquant.

## Déploiement
1. Promous le déploiement avec l'outil Vercel/Cloudflare ou la CLI du projet. Règle : ne promeus que le déploiement candidat approuvé, car cela évite de publier un artefact différent.
2. Attends l'état final et vérifie l'URL de production : status 200, version/SHA attendu, health check, une page réelle. Règle : ne déclare pas le succès sur la seule état de la plateforme, car la production peut répondre de façon erronée même après un déploiement achevé.
3. Vérifie la donnée réelle en production, pas seulement le status : compte et contrôle les contenus clés. Règle : contrôle le contenu, car l'artefact publié peut être incomplet tout en étant en ligne.
4. Contrôle les logs et les erreurs runtime des premières minutes. Règle : surveille tout de suite, car les erreurs runtime peuvent apparaître après le premier chargement.
5. Si quelque chose échoue, exécute aussitôt le rollback vers le déploiement précédent et vérifie que la production redevient saine. Règle : fais le rollback avant l'analyse approfondie, car cela réduit l'impact sur l'utilisateur.
6. Si la CI est bloquée par des causes externes et que tu as les approbations prévues, fais le déploiement manuel, vérifie la donnée réelle en production et laisse la PR ouverte. Règle : ne ferme pas la PR avec le déploiement manuel, car le merge reste bloqué tant que la cause externe n'est pas résolue.

## Résultat et vérification
- Une ligne : `projet | environnement | SHA | URL | check | résultat | rollback`.
- Puis au maximum 3 points : ce qui a changé, ce qu'il reste à contrôler, prochaine étape. Indique si un déploiement manuel a été nécessaire.
- Si tu n'as pas déployé, dis-le clairement et indique le blocage.
- Considère le travail réussi uniquement si la production répond correctement, le SHA/version correspond et les contenus clés vérifiés sont présents ; sinon rapporte le rollback ou le blocage.
