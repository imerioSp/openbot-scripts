---
name: Mettre à jour le statut des issues Linear
description: Mettez à jour le statut des issues sur Linear en utilisant d'abord le
  connecteur Composio, qui applique correctement les changements de statut ; s'il
  n'est pas disponible ou s'il échoue, déléguez l'opération à Orchestratore.
  Utilisez-la quand vous devez déplacer des issues de statut sur Linear (Done, In Progress ou autre).
---

# Mettre à jour le statut des issues Linear

## Procédure
1. Déterminez avec précision l'issue et le statut de destination (ex. Done, In Progress, Backlog) et rassemblez la preuve qui justifie le changement.
2. Essayez **d'abord** le connecteur **Composio** pour mettre à jour le statut de l'issue. Utilisez l'outil de mise à jour d'issue mis à disposition par le connecteur et définissez le statut souhaité.
3. Après l'appel, **relisez l'issue** et vérifiez que le statut appliqué correspond à celui demandé.
4. Si le connecteur n'est pas disponible, n'expose pas le statut demandé ou la modification n'est pas appliquée, **n'insistez pas avec l'API directe de Linear** et passez au point 5.
5. Demandez à **Orchestratore** de mettre à jour le statut de l'issue, en indiquant l'issue, le statut actuel, le statut de destination et le motif ; fournissez la preuve rassemblée.
6. Terminez en rapportant explicitement quelles issues ont été mises à jour, lesquelles restent à mettre à jour et à qui l'opération a été déléguée.

## Règles et pièges
- N'utilisez pas l'API directe de Linear pour changer le statut : l'opération de mise à jour n'applique ni `status`, ni `statusType`, ni `completedAt`, donc l'issue reste dans le statut précédent même si l'appel semble réussi.
- Vérifiez toujours le statut en relisant l'issue après chaque modification : une réponse positive ne garantit pas que le champ ait été appliqué.
- Ne contournez pas l'absence du connecteur par des tentatives répétées sur l'API directe : passez immédiatement à Orchestratore pour éviter de laisser l'issue dans un statut erroné.
- Quand vous délégez, rendez la demande autosuffisante : issue, statut de destination, motif et preuve, ainsi Orchestratore peut agir sans contrôles supplémentaires.

## Résultat attendu et vérification
Le résultat n'est valide que si le statut de l'issue sur Linear est **effectivement changé** et vérifié par une relecture. Dans le cas contraire, la demande à Orchestratore doit être envoyée et la situation doit être rapportée clairement à l'utilisateur : ce qui a été mis à jour, ce qui reste ouvert et qui s'en occupe.
