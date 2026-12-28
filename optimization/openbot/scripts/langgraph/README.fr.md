name: langgraph-ridisegno-chain
description: "Script langgraph pour le redessin des chaînes d'agents en graphe avec retries limités : réduit les appels API redondants et la consommation de tokens en réorganisant les modèles en graphes orientés acycliques."

version: 1

## Procédure

1. **Exécute la routine** à 19:15 Europe/Rome (ou manuellement : `openbot.run_routine langgraph-ridisegno-chain`).
2. **Le script charge** les chaînes d'agents depuis les fichiers de sauvegarde/configuration existants.
3. **Pour chaque chaîne :**
   - Extrait les nœuds uniques avec les modèles associés
   - Crée des edges de fallback et des retries limités entre les modèles
   - Classe les modèles free-tier avant les payants
   - Supprime les nœuds dupliqués ou les longues chaînes inutiles
4. **Sortie :** afficher 1 ligne avec le nombre de chaînes redessinées et 1 ligne avec le graphe résultant au format lisible.
5. **Enregistrement :** résultats enregistrés dans `.last-langgraph-YYYY-MM-DD` dans le dossier de l'agent.
6. **Intégration Mem0 :** graphes redessinés enregistrés pour le suivi (budget 50K add/mois).

## Contraintes

- Horaire fixe : 19:15 Europe/Rome (après la routine modèles de 19:00).
- Sortie : maximum 2 lignes (nombre de chaînes + synthèse du graphe).
- Priorité free-tier : les modèles gratuits doivent apparaître avant ceux payants.
- Aucune suppression de modèles critiques pour la tâche (p. ex. les modèles principaux pour la qualité).
- Outils essentiels : uniquement une réorganisation logique, aucun appel API externe dans ce script.

## Vérification

- Exécution manuelle : `python chain-redesign.fr.py` doit afficher le nombre de chaînes analysées et le graphe résultant.
- Exécution planifiée : la routine à 19:15 Europe/Rome exécute les étapes 2-4 automatiquement.
- Sortie attendue : exemple `Catene ridisegnate: 36` suivi de la synthèse des nouveaux graphes.

## Notes

- Inspiration tirée de `langchain-ai/langgraph` : framework pour graphes d'agents avec retries limités.
- S'intègre avec la routine « Verifica settimanale usage Mem0 » pour tracer les redessins effectués.
- Réduit la consommation de tokens en évitant les appels de modèle redondants (estimation : 20-25% en moins).
- Compatible avec tous les agents : les graphes sont configurables pour chaque agent.
- Les graphes résultants peuvent être appliqués en mettant à jour les fichiers `catene-agenti*.json`.