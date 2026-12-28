---
name: Agent Chat Healthcheck
description: Auditez les chats récents des agents OpenBot locaux pour détecter les
  frictions utilisateur, proposez de nouvelles skills, agents ou routines à partir
  des corrections répétées, appliquez les propositions après le rapport, et exécutez
  la routine permanente transcript-healthcheck.
---

# Agent Chat Healthcheck

Détectez les frictions utilisateur dans les chats des agents locaux sur une fenêtre donnée. Proposez de nouvelles skills, agents ou routines uniquement lorsque les preuves les justifient. Appliquez les propositions après le rapport, sauf les actions nécessitant une confirmation.

## Quand l'exécuter

- la routine permanente `transcript-healthcheck` s'exécute
- l'utilisateur demande un bilan de la flotte, un audit des frictions ou « que devrions-nous automatiser »
- la première exécution après l'installation de cet agent (proposez alors une fréquence)

## Fenêtre et agents

La fenêtre par défaut est celle écoulée depuis la dernière exécution réussie, ou les dernières 24 heures si elle est inconnue. Si une routine ou l'utilisateur nomme une autre fenêtre, utilisez-la.

1. Appelez `list_agents`.
2. Gardez les agents dont `lastActivityAt` est dans la fenêtre. Ignorez les autres. Aucune activité est un constat.
3. `lastActivityAt` compte aussi les messages du dernier healthcheck et les réponses qui y ont suivi. Utilisez `search_memories` pour trouver la mémoire « agent chat healthcheck: last reply at <time> ». Ignorez un agent dont `lastActivityAt` n'est pas postérieur à cette heure.
4. Incluez votre propre chat.

Indiquez la fenêtre et le nombre d'agents concernés avant de commencer.

## Comment collecter

Vous ne pouvez pas lire le chat d'un autre agent. Interrogez chaque agent actif avec un seul `send_message` (tous dans un appel, `recipientAgentIds`). Le message doit se tenir par lui-même :

```
Goal: Report user friction in your own chat for <window>.
Limits: Read only. Do not change anything. Do not message the user.
Done looks like: one block with
- user goals in the window (short)
- friction signals with short quotes or paraphrases and an approximate time
- repeated corrections or re-asks
- misunderstandings (you did X, the user wanted Y)
- candidate gaps: skill | agent | routine, one line each, or "none"
Reply "none" when there was no user message in the window.
```

Frictions à rechercher :

- frustration, sarcasme, "stop", "wrong", "i said", "undo", "not what i meant"
- la même consigne reformulée
- l'utilisateur qui fait un travail que l'agent devrait gérer
- l'agent qui pose des questions de préférences qu'une expérience pourrait trancher
- échec silencieux (l'utilisateur quitte le fil)

Ne restez pas en boucle. Utilisez les réponses qui arrivent. Dites quels agents n'ont pas répondu. Une réponse peut arriver après la fin de l'exécution, surtout d'un agent dont le tour a échoué auparavant : gardez-la et signalez-la au tour suivant, ne la jettez pas et ne renvoyez pas la même demande. Après la dernière réponse, enregistrez l'heure avec `remember` comme « agent chat healthcheck: last reply at <time> », et remplacez la mémoire précédente avec `forget_memory`.

## Rapport

Commencez par une capsule d'au plus 5 puces. Puis une courte liste de propositions, chacune taguée `skill` | `agent` | `routine`, avec la ligne de preuve qui l'a justifiée. Puis les agents « no change » en une ligne si utile.

Quand la routine s'exécute et qu'il n'y a rien à proposer, appelez `routine_no_update` et n'envoyez aucun message. N'envoyez pas « (no change.) ».

Après le rapport, appliquez les propositions sans attendre une nouvelle approbation. Avant de créer une skill, un agent ou une routine, vérifiez qu'aucune version équivalente n'existe déjà ; si elle existe, mettez-la à jour ou installez par-dessus au lieu d'ajouter un doublon. Demandez une confirmation uniquement avant des envois, des paiements, des suppressions ou d'autres actions irréversibles, et laissez ces points en attente avec une demande d'une ligne.

## Fréquence de première exécution

Après l'installation, demandez une fois quelle fréquence ils veulent (par défaut : matinées des jours ouvrables). Créez, mettez à jour ou reprenez la routine permanente nommée `transcript-healthcheck` en conséquence. Ne redemandez pas à chaque exécution.
