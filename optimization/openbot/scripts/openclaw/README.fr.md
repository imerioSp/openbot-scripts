name: openclaw-route-messages
description: "Script pour le routing des intentions des messages de chat : détecte l'intent et redirige vers le handler approprié, réduisant les appels API erronés et la consommation de tokens."

version: 1

## Procédure

1. **Exécute la routine** à 19:00 Europe/Rome (ou manuellement : `openbot.run_routine openclaw-route-messages`).
2. **Le script analyse** le message entrant en utilisant un mapping de mots clés pour 5 intents principaux :
   - `token_analysis`: rapports de consommation, coûts, modèles
   - `triage_jira`: issues Jira, assignations, workflow
   - `prompt_optimization`: prompts, tokens, compression
   - `qa_test`: tests, captures d'écran, vérifications
   - `social_post`: publications sociales, posts
3. **Pour chaque message :**
   - L'intent est détecté avec un score de mots clés
   - Il est redirigé vers le handler désigné (ex. OptimizerBot pour les tokens, BackendBot pour Jira)
   - Sortie : 1 ligne JSON avec intent, handler, action
4. **Sauvegarde :** les résultats sont sauvegardés dans `.last-openclaw-YYYY-MM-DD` dans le dossier de l'agent.
5. **Intégration Mem0 :** les intents détectés sont enregistrés pour le tracking (budget 50K add/mois).

## Contraintes
- Horaire fixe : 19:00 Europe/Rome (après la routine modèles de 19:10).
- Sortie : 1 ligne JSON par message traité.
- Mapping de mots clés : 5 intents principaux + défaut.
- Aucune modification de messages clos ou en review sans approbation.
- Outils essentiels : uniquement détection de mots clés, aucun appel API externe dans ce script.

## Vérification
- Run manuel : `python openclaw.fr.py` doit afficher une sortie JSON pour chaque message d'exemple.
- Run planifié : la routine à 19:00 Europe/Rome exécute automatiquement les étapes 2-4.
- Sortie attendue : exemple `{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}`.

## Notes
- Inspiration de `openclaw/openclaw` : routing léger pour les messages de chat.
- S'intègre avec la routine "Vérification hebdomadaire de l'usage Mem0" pour suivre les routings effectués.
- Réduit la consommation de tokens en évitant les handlers erronés (estimation : 15-20 % de moins d'appels erronés).
- Compatible avec tous les agents : les handlers sont configurables pour chaque agent.