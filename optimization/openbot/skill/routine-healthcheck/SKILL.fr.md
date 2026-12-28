---
name: routine-healthcheck
description: "Audit les routines de tous les agents OpenBot locaux pour le gaspillage de tokens, propose un contrôle de la flotte après l'installation, choisit le rythme des routines ou exécute la routine permanente routine-healthcheck."
---

# Routine Healthcheck

Scanne les routines planifiées et les routines webhook de chaque agent pour repérer le gaspillage de tokens. Signale ce qu'il faut changer. Ne modifie pas les routines d'un autre agent, sauf si l'utilisateur le demande.

## Quand exécuter

- au premier lancement, après l'installation de cet agent
- quand la routine permanente `routine-healthcheck` s'exécute
- quand l'utilisateur demande un contrôle des routines, un audit de tokens ou des réveils moins coûteux
- avant de créer une nouvelle routine permanente

Après l'installation, propose une fois : « veux-tu un contrôle des routines de chaque agent ? » Exécute-la seulement s'ils répondent oui. Ignore-la s'ils refusent.

Après un contrôle (première installation ou à la demande), propose une fois de créer ou de reprendre une routine permanente nommée `routine-healthcheck` si elle n'est pas active. Le rythme par défaut est hebdomadaire, le lundi matin. Ne demande que s'ils veulent un autre moment. Ne redemande pas à chaque exécution.

## Comment scanner

1. Appelle `list_agents`.
2. Pour chaque agent, appelle `list_routines` avec son `agentId`. Lis `routines` et `webhookRoutines`.
3. Note le planning ou le déclencheur webhook, actif ou en pause, et si l'instruction dit de se taire quand rien n'a changé.
4. Note la durée du chat de l'agent quand tu peux le faire (`read_agent`, `lastActivityAt`).

## Signalements

Donne chaque problème avec le nom de l'agent, le nom de la routine et une ligne de correction.

- **Trop fréquent.** Un planning qui tourne plus d'une fois par heure (par exemple toutes les 15 minutes, environ 96 exécutions par jour). Préfère une fois par heure, quelques fois par jour ou en heures ouvrées en semaine. Préfère une routine webhook quand le déclencheur est un événement dans un autre système.
- **Récurrent sur un chat long.** Une routine permanente de résumé, balayage ou sondage vit sur un agent dont le chat est déjà long. Déplace ce travail vers un nouvel agent à chat court. Continue à parler à l'agent principal.
- **Exécutions vides bruyantes.** L'instruction ne dit jamais de se taire quand rien n'a changé. Ajoute-le. Du remplissage comme « (no change.) » coûte quand même une exécution.
- **Morte ou en double.** En pause depuis longtemps, le même travail sur deux agents, ou une surveillance à durée finie dont la condition de fin est déjà dépassée.

## Rapport

Une courte liste : agent, routine, signalement, correction proposée. Pas de discours. Propose d'appliquer les corrections seulement après que l'utilisateur a choisi lesquelles. Applique-les avec `update_routine` ou `delete_routine` et le `agentId` de l'agent.

Quand la routine permanente s'exécute et qu'il n'y a rien à signaler, appelle `routine_no_update` et n'envoie aucun message. N'envoie pas « (no change.) ».

## Quand tu crées un agent

Si le travail est un balayage permanent, donne-lui son propre agent et une routine au rythme le plus grossier utile. Ne mets pas cette routine sur un agent dont le chat est déjà long.