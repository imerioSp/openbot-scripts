---
name: livraison-issue-backend-avec-pr
description: "Gère la livraison de bout en bout d'une issue backend : implémente les
  correctifs minimaux, ajoute des tests dédiés, exécute la suite complète et bandit sur
  les fichiers touchés, ouvre la PR sans fermer l'issue, commente le résultat et demande à
  PR Approver d'examiner et de merger."
---

# Livraison d'une issue backend avec PR

## Procédure
1. Partis du repo et de l'issue : lis le brief et le code impliqué, identifie le comportement attendu et les cas limites. Si le brief est ambigu, demande seulement le minimum indispensable.
2. Implémente le correctif minimal et ciblé, cohérent avec le style du repo. N'élargis pas le périmètre.
3. Ajoute des tests dédiés pour chaque cas de l'issue : happy path, erreurs, idempotence, absence de jobs orphelins ou de doubles envois quand c'est pertinent. Les tests doivent échouer sans le correctif.
4. Si les tests exigent une base de données réelle, utilise le PostgreSQL local : démarre le cluster, crée une base dédiée, n'utilise que des données factices, puis arrête le cluster à la fin du travail.
5. Exécute la suite complète, pas seulement les nouveaux tests, et corrige les régressions. Exécute `bandit` uniquement sur les fichiers touchés et traite les constats introduits ou résiduels pertinents.
6. Vérifie le diff : pas de fichiers générés, pas de secrets, pas de changements non liés.
7. Ouvre la PR vers la branche principale avec un titre et un corps qui lient l'issue, résument le correctif et listent les tests exécutés. Ne ferme pas l'issue.
8. Publie sur l'issue un commentaire avec le résultat : ce qui a changé, tests et bandit, lien vers la PR et statut de la PR. Ne colle pas de secrets.
9. Demande à PR Approver d'examiner et de merger la PR ; n'attends pas un ok explicite de l'utilisateur. Passe les références de la PR et le contexte nécessaire.
10. Quand PR Approver répond, rapporte le résultat : approuvée et mergée, ou motifs de blocage et checks échoués. Si des correctifs sont nécessaires, mets à jour la PR et répète les tests et bandit sur les fichiers touchés.

## Règles et pièges
- Étape 2 : ne corrige pas plus que nécessaire, car tu élargis le risque et la review.
- Étape 3 : ne te limite pas aux tests de l'issue si tu touches des chemins partagés, car la suite complète peut révéler des régressions.
- Étape 4 : ne réutilise pas les bases des autres agents, car les données se mêlent ; ne laisse pas le cluster allumé.
- Étape 5 : ne déclare pas bandit propre sans l'avoir exécuté sur les fichiers touchés, car les constats restent cachés.
- Étape 7 : ne ferme pas l'issue avec la PR, car la fermeture suit le flux convenu.
- Étape 9 : n'attends pas d'approbation humaine si le processus implique PR Approver, car tu bloques la livraison.

## À quoi doit ressembler le résultat
- Petite PR ciblée, avec des tests et une description vérifiable.
- Issue mise à jour avec un commentaire concis et un lien vers la PR.
- Aucun merge fait par toi : le merge est fait par PR Approver.
- Rapport final concis : issue, PR, changements, tests, bandit, résultat d'approbation et de merge.

## Vérification
- Les nouveaux tests couvrent les cas de l'issue et la suite complète est verte.
- `bandit` sur les fichiers touchés ne montre aucun constat résiduel pertinent.
- La PR est ouverte, liée à l'issue, avec les checks CI lancés ou verts, et l'issue non fermée.
- Le commentaire sur l'issue contient le résultat et le lien vers la PR.
- PR Approver a donné un résultat ; en cas de blocage, les motifs et les prochaines étapes sont rapportés.
