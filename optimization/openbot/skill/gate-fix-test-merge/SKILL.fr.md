---
name: Gate fix, test, merge
description: "Imposons l'ordre fix, test, review, merge sur une pull request :
  aucun merge tant que la régression sur le nouveau commit n'est pas verte et que la
  review positive n'est pas publiée sur la PR. Utilise-la quand tu coordonnes review,
  fix, test et merge d'une PR, ou quand une PR a été mergée trop tôt."
---

# Gate fix, test, merge

Objectif : une PR n'arrive en merge qu'après que les fix sont dedans, que la régression tourne sur le commit définitif et que la review positive est publiée sur la PR.

## Le gate

1. **Fix** : toutes les corrections demandées sont pushées. Énumère les commits de fix et qui les a faits.
2. **Test** : la CI et la régression tournent sur le SHA du dernier commit du branch. Un run vert sur un vieux commit ne vaut rien.
3. **Review** : la review positive est publiée sur la PR sur GitHub, pas seulement rapportée en chat.
4. **Merge** : uniquement si le run vert est sur ce SHA, la review est sur la PR et `mergeable_state` est `clean`. Si quelqu'un a pushé après, le gate se rouvre.
5. Après le merge : vérifie que main soit vert sur le commit de merge.

## Procédure

1. Ouvre la PR et note le SHA head (`git rev-parse HEAD` ou la page de la PR).
2. Compare le SHA à celui du dernier run de CI vert. S'ils ne coïncident pas, attends ou relance.
3. S'il y a encore des fix en cours, bloque le merge et dis-le clairement : « merge en attente des fix sur <X> ».
4. Attribue chaque test rouge au responsable juste, avec l'erreur et le fichier.
5. Avant de demander le merge, vérifie la PR : si la review positive n'existe qu'en chat, ne demande pas l'approbation et fais-la publier sur GitHub, parce que PR Approver ne peut pas débloquer ce qu'il ne voit pas sur la PR.
6. Si le compte MCP correspond à l'auteur de la PR, GitHub bloque l'auto-approbation : publie la review comme `COMMENT` et laisse l'`APPROVE` formel à PR Approver ; si aucune approbation n'est enregistrable, utilise le bypass admin prévu par le ruleset (décision A2) sans arrêter le gate, à condition qu'il n'y ait pas de review négatives.
7. Demande le merge squash uniquement avec la CI verte et `mergeable_state=clean` ; un état non propre indique des conflits ou des blocages, alors arrête-toi et rapporte la raison.
8. Si la PR a déjà été mergée trop tôt : ne la réouvre pas, ouvre une PR de suivi avec le fix et cite la précédente.
9. Réaligne le branch sur main avant le dernier run, pas après.

## Règles

- Jamais « merge et je règle le suite » : le merge n'est pas une étape d'avancement.
- Ne déclare pas vert sans un run qui affiche le bon SHA.
- Si l'équipe est en conflit sur le merge, c'est le titulaire du projet qui décide, pas toi.
- Si CodeQL est rouge sur un test qui vérifie une URL, compare `urllib.parse.urlparse(url).hostname` au lieu de `"host" in url`, parce que le substring match se déclenche comme une alerte high de sanitisation.

## Vérification

- Le run vert affiche le SHA mergé.
- La review positive est visible sur la PR sur GitHub.
- `mergeable_state` est `clean` avant le merge.
- main reste vert après le merge.
- Rapport : PR, SHA, état des fix, tests, review et merge, responsable de chaque blocage.
