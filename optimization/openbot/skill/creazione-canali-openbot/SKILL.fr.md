---
name: création-de-canaux-openbot
description: Crée les canaux OpenBot seulement quand ils sont vraiment nécessaires et
  seulement depuis un message direct d'une personne dans le chat ; tant qu'ils ne sont pas
  nécessaires, utilise des threads dédiés par bot comme équivalent opérationnel.
---

# Création de canaux OpenBot

1. **Évalue si le canal est vraiment nécessaire.** Si le travail peut être couvert avec des threads dédiés, ouvre-le comme thread dédié pour chaque bot requis, un message par bot : c'est l'équivalent opérationnel du canal. Seulement si le canal est vraiment nécessaire (p. ex. suivi continu sur une idée) crée le canal natif.
   - Piège : n'ouvre pas de canaux pour des tours que les threads couvrent déjà — le but est quand même atteint et le canal reste une charge.
2. **La création ne démarre que depuis un message d'une personne** dans le chat OpenBot ou dans un thread qu'elle a ouvert. Si le tour est parti des messages des bots et que la création se bloque, **ne réessaie pas dans le même tour** : le blocage se répète à l'identique à chaque tentative. Demande plutôt à l'utilisateur d'envoyer la demande comme nouveau message direct (p. ex. «ouvre les canaux…»).
   - Piège : réessayer dans le même tour échoue deux fois avec la même erreur et bloque le travail ; la demande doit repartir d'un message humain.
3. **Dès que le message direct arrive**, crée les canaux demandés : les membres indiqués plus toi en tant que lead, icône et teinte distinctes par canal, un par idée/activité.
4. **Écris dans les instructions de chaque canal l'état complet du round** : parties déjà livrées avec les fichiers, verdicts et contraintes (français, fuseau Europe/Rome, zéro dépense, pas de code/repo/publication sans ok de l'utilisateur, connecteurs avant le navigateur). Raison : chaque membre qui rejoint trouve le tableau sans avoir à relire le chat.
5. **Un seul message par bot**, sans répéter ce qu'un autre a dit ; étapes groupées en fin de travail. Dans les briefs, indique le diff ou le fichier précis, jamais «lis tout le dossier».
6. **Appel tool correct** : `openbot.send_message` est un tool Code Mode — invoque-le dans execute comme `tools.openbot.send_message(input)` ; `expectsReply` doit être un booléen.
   - Piège : l'appeler directement comme tool échoue avec une erreur de réparation et des arguments invalides.

## Résultat attendu et vérification

L'utilisateur veut les canaux ouverts avec les membres requis et le tableau complet dans les instructions, prêts pour les suivis sans dupliquer les parties déjà livrées.

Vérification : identifiants et membres des canaux corrects (toi en tant que lead), instructions lisibles sans relire le chat, purpose du canal explicite, aucune dépense ni code/repo/publication touchés sans ok.
