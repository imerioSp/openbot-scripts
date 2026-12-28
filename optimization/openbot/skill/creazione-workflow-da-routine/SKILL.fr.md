---
name: création-de-workflow-depuis-routine
description: "Convertit les routines actives en workflows OpenBot : liste le routine_id, le
  titre, l'heure/fuseau, l'agentId et l'instruction de chaque routine active, demande à
  l'utilisateur de créer le workflow dans le chat (trigger, noeud agent, noeud output
  notify, arêtes) puis de mettre les routines originales en pause. À utiliser pour migrer des
  routines sans dupliquer les exécutions."
---

# Création de workflow depuis routine

## Procédure

1. Lis tes propres routines
   - Exécute `openbot.list_routines` sans `agentId`.

2. Lis les routines des autres agents
   - Pour chaque agent propriétaire, obtiens l'`agentId` avec `openbot.list_agents`.
   - Exécute `openbot.list_routines agentId=<id>` pour chaque agent.

3. Lis les routines de canal
   - Ouvre le database en lecture seule `/data/.config/OpenBot/openbot.db`, tables `projection_channel_routines` et `projection_agent_routines`.
   - Si inaccessible, signale-le dans le rapport.

4. Vérifie les workflows existants
   - Pour chaque routine trouvée, exécute `openbot.read_workflow` avec le titre de la routine.
   - S'il existe déjà un workflow avec le même titre, saute la conversion.

5. Convertis les routines non encore converties
   - Pour chacune, liste à l'utilisateur : `routine_id`, titre, heure, fuseau, `agentId`, instruction complète.
   - Demande à l'utilisateur de créer le workflow dans le chat OpenBot avec `openbot.edit_workflow` sans `workflowId`, en passant :
     - `title` = nom de la routine
     - `trigger` = même heure et même fuseau que la routine
     - noeud `agent` = même `agentId` et même instruction que la routine
     - noeud `output` = `target: notify`
     - `edges` : trigger → agent → output
   - Après la création du workflow, mets la routine originale en pause :
     - propre → `openbot.update_routine active:false`
     - d'un autre agent → `openbot.send_message` au propriétaire en demandant de mettre `active:false`, sans autres modifications
     - de canal → noter «à faire par une personne dans le canal» (les modifications de routines de canal exigent une demande humaine directe dans le canal).

6. Rapporte le résultat
   - Liste les workflows créés, les routines mises en pause, les demandes de pause envoyées aux propriétaires et les routines de canal bloquées en attente d'action humaine.

## Règles

- N'utilise pas `openbot.edit_workflow` depuis un agent : seule une personne directement dans le chat OpenBot peut créer, supprimer ou exécuter un workflow. Ne réessaie pas, l'opération reste refusée.
- Ne délègue pas à Configuratore : c'est aussi un agent et il rencontre le même blocage.
- Liste toutes les routines à l'utilisateur avant de demander la création des workflows, pour ne pas sauter de conversions.
- Crée le workflow avant de mettre la routine originale en pause, pour ne pas laisser l'exécution découverte.
- Ne modifie pas les routines de canal depuis un agent : elles exigent des demandes humaines directes dans le canal.
- N'inclus pas de dates, numéros de PR ou d'issue, citations de l'utilisateur, secrets ou données personnelles dans le rapport.

## Résultat attendu et vérification

- Chaque routine active a un workflow correspondant avec même titre, trigger, agent, instruction et noeud output notify.
- Les routines originales converties sont en pause (`active:false`).
- Le rapport liste les workflows créés, les pauses faites, les demandes envoyées aux propriétaires et les routines de canal en attente d'action humaine.
