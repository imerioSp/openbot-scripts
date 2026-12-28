---
name: Nettoyage des trackers Linear, Jira, Notion
description: "Routine de nettoyage périodique de Linear, Jira et Notion : supprime uniquement les tâches vraiment clôturées ou abandonnées depuis plus de 7 jours sans modifications, archive l'historique récent et préserve le backlog et les fonctionnalités prévues. Utilise-la quand l'utilisateur demande de nettoyer les trackers ou de mettre en place une routine quotidienne."
---
# Nettoyage des trackers Linear, Jira, Notion

## Objectif
Ne supprimer que les tâches vraiment clôturées ou abandonnées, conserver l'historique utile et ne pas toucher au travail encore prévu.

## Critères de classification
Applique toujours `updated` (dernière modification), pas la date de création.

| Classe | Condition | Action |
|---|---|---|
| Supprime | Statut final (Done, Closed, Canceled, Won't Do, Duplicate) ou abandonnée, et aucune modification depuis plus de 7 jours | Suppression |
| Archive | Clôturée ou terminée depuis 7 jours ou moins | Archivage |
| Laisse | Backlog, Todo, En cours, In review, planifiée, fonctionnalité prévue, avec assigné actif ou liens ouverts | Aucune action |
| Dubout | Critères peu clairs, commentaires ou pièces jointes pertinents, liens vers des items ouverts | Signale, ne pas toucher |

Règle : une tâche ancienne mais encore modifiée ou planifiée n'est pas candidate, car l'âge seul n'indique pas un abandon.

## Procédure

1. **Connecte-toi via MCP** aux connecteurs Linear, Jira et Notion. N'utilise le navigateur ou les API directes que si le connecteur n'offre pas l'opération, car le connecteur est la voie la plus rapide et sûre.

2. **Inventorie en lecture seule** pour chaque plateforme : filtre par statut final ou abandonné et `updated` antérieur à 7 jours. Pour chaque item, note : id, titre, statut, dernière modification, nombre de commentaires, pièces jointes, sous-tâches, liens et assigné.

3. **Classifie** chaque item dans le tableau Supprime / Archive / Laisse / Dubout, en séparant les résultats par plateforme.

4. **Vérifie chaque candidate avant de supprimer** : ouvre le détail et contrôle commentaires, pièces jointes, sous-tâches, pages enfants, items liés et références depuis d'autres items. La suppression est permanente et emporte commentaires et historique, donc un titre prometteur ne suffit pas.

5. **Fais un dry-run** : affiche le tableau avec les compteurs et les actions proposées, puis demande une confirmation explicite. Ne supprime rien sans un accord de l'utilisateur ni sans une règle déjà approuvée.

6. **Exécute d'abord les archivages**, qui sont réversibles, puis les suppressions. Note pour chaque id l'issue (fait, sauté, erreur).

7. **Vérifie après l'opération** : recompte les items, contrôle d'éventuelles erreurs de permissions ou de verrouillage et confirme que le backlog et les fonctionnalités prévues sont intacts. Si tu as supprimé des items, vérifie par une recherche qu'ils n'existent plus. Enregistre les ids examinés dans le log partagé pour éviter de les reproposer dans les tours suivants.

8. **Rapporte** un tableau final par plateforme avec supprimés, archivés, laissés, doutes et demandes à l'utilisateur.

## Règles par plateforme

- **Linear** : archive les Done récentes ; supprime uniquement les annulées, les doublons exacts et les templates d'onboarding jamais utilisés. Dans les doublons, conserve l'item canonique et relie les autres avant de les supprimer, sinon tu perds le contexte.

- **Jira** : préfère l'archivage à la suppression. Ne supprime pas un parent avec des subtasks ouverts ou récemment clôturés, car l'opération peut impliquer les enfants. Vérifie les bugs au statut final et sans mise à jour depuis plus de 7 jours. Si le connecteur Jira n'offre pas l'archivage des issues, ne le remplace pas par la suppression sans le consentement explicite de l'utilisateur : propose l'archivage et procède à la suppression seulement après une confirmation claire. Après l'opération, vérifie par une recherche que les issues n'existent plus et enregistre les ids examinés dans le log partagé pour éviter de les reproposer dans les tours suivants.

- **Notion** : utilise la corbeille (récupérable) au lieu de la suppression définitive. Ne supprime pas une page avec des pages enfants ou des bases inline sans les avoir inspectées, car elle emporte des contenus liés.

## Routine quotidienne

- Fais un tour par jour, de préférence hors horaires de travail (Europe/Rome).
- À chaque tour, analyse uniquement les items au statut final modifiés depuis le dernier tour et ceux qui dépassent maintenant les 7 jours, pour éviter un travail répété.
- Tiens un log des ids déjà examinés : la routine doit être idempotente et ne pas reproposer les mêmes items.
- Applique automatiquement uniquement les règles approuvées ; tout le reste reste en dry-run avec demande de confirmation.
- Si la plateforme renvoie des erreurs de verrouillage ou de permissions, interrompt cette branche et signale-le au lieu de forcer.

## Format du résultat

```
Plateforme | Id | Titre | Statut | Dernière modification | Classe | Action | Issue
```
Termine par les totaux par classe et les questions ouvertes.

## Checklist finale

- [ ] Critère basé sur la dernière modification et le statut final
- [ ] Chaque candidate inspectée avant la suppression
- [ ] Historique clôturé récent archivé, non supprimé
- [ ] Backlog et fonctionnalités prévues intacts
- [ ] Confirmation enregistrée pour les suppressions
- [ ] Rapport avec issues et doutes