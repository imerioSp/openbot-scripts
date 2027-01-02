---
name: Compétence de importation
description: Compétence permettant de rechercher et d'évaluer de nouvelles compétences à importer dans les agents OpenBot : analyse du dépôt, vérification de la licence et des exigences, tests dans des situations réelles, vote et décision, adaptation du fork, enregistrement MCP, mise à jour des règles de l'agent et revue finale.
---

## Procédure

1. **Recherche et analyse** : trouver de nouveaux référentiels ou packages proposés en tant que compétences, vérifier leur licence, leur structure et leur documentation.
2. **Vérification des exigences** : s'assurer que la compétence répond aux besoins d'OpenBot : modularité, frontmatter clair, scripts réutilisables, prise en charge de l'i18n.
3. **Tests dans des situations réelles** : tester la compétence dans des scénarios d'agents réels, vérifier qu'elle fonctionne comme attendu et qu'elle ne casse pas les flux de travail existants.
4. **Vote et décision** : proposer la compétence au coordinateur avec un score ; le coordinateur l'approuve ou demande des modifications en fonction des critères (coût nul, aucun déploiement sans ok explicite, pas de contacts externes).
5. **Fork et adaptation** : si approuvé, créer un fork, adapter le code aux conventions OpenBot, mettre à jour les fichiers frontmatter et i18n.
6. **Enregistrement MCP** : enregistrer la nouvelle compétence dans le système MCP, mettre à jour les règles de l'agent et la documentation.
7. **Deuxième revue** : effectuer une revue finale pour confirmer que tout est en ordre avant la publication.