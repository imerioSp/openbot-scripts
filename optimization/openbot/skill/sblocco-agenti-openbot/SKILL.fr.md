---
name: Deblocage des agents OpenBot
description: "Débloque les agents OpenBot arrêtés par une erreur interne du service :
  vérifie d'abord les erreurs locales avec Configuratore, puis signale à la
  plateforme et demande un redémarrage à l'utilisateur, enfin relance les tâches
  restées en attente. Utilise-la quand un agent répond 'Internal service failure'
  ou qu'un tour échoue pour une erreur de service."
---

# Débloquer les agents OpenBot pour une erreur interne du service

## Quand l'utiliser
- Un agent est `blocked` avec `Internal service failure`.
- Un tour a échoué à cause d'une erreur de stockage ou de service et la demande de l'utilisateur est restée sans réponse.
- Ne pas l'utiliser pour des erreurs de configuration locale déjà connues.

## Procédure
1. Note les tâches restées en attente : agents bloqués, tours échoués, demandes utilisateur sans réponse.
2. Demande à Configuratore de vérifier les erreurs locales sur le serveur. Attends la réponse. N'inspecte pas les logs et ne répare pas le service toi-même.
3. Si Configuratore trouve des erreurs locales, laisse-le les résoudre ou indique l'étape suivante ; ne demande pas de redémarrage tant que la cause n'est pas claire.
4. S'il n'y a pas d'erreurs locales, dis à l'utilisateur qu'il s'agit d'une erreur de service OpenBot. Demande-lui de signaler le problème à l'équipe plateforme et de redémarrer le service. Fournis le lien https://github.com/openbot-hub/openbot/issues/new/choose et un rapport avec l'erreur, les agents concernés, la vérification de Configuratore et le timestamp.
5. Si l'utilisateur le demande, tu peux aussi demander du support à Orchestratore pour confirmer le blocage et les actions possibles.
6. Après le redémarrage déclaré par l'utilisateur, envoie des messages de vérification aux agents bloqués. Attends une confirmation explicite ; ne considère pas un agent débloqué sans réponse.
7. Si un agent confirme qu'il est débloqué, relance immédiatement les tâches restées en attente. Rassemble les résultats et signale les actions manuelles ou les limites éventuelles.
8. Si personne ne répond, informe l'utilisateur que le service n'est peut-être pas revenu en ligne et attends une confirmation ou une nouvelle réponse.
9. Ne répare pas le service ni les logs ; ne modifie pas les routines des autres agents sans demande explicite.

## Vérification
- Chaque agent auparavant bloqué a répondu ou a exécuté la tâche restée en attente.
- Les résultats sont rapportés avec les preuves et les actions manuelles résiduelles.