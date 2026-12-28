name: activepieces-ottimizza-flussi
description: "Script Activepieces : alternative légère à Composio, réduit l'overhead et la consommation de tokens pour les opérations d'automatisation, avec ~75% d'applications en moins par rapport à Composio."

version: 1

## Procédure

1. **Exécute la routine** à 19:00 Europe/Rome (ou manuellement : `openbot.run_routine activepieces-ottimizza-flussi`).
2. **Le script répertorie** les automatisations actives et vérifie les chevauchements avec d'autres services (ex. Buffer vs Metricool).
3. **Pour chaque automatisation :**
   - Vérifie s'il existe un chevauchement avec d'autres services de planification de réseaux sociaux
   - Si oui, propose de conserver l'un ou l'autre selon les fonctionnalités
   - Met à jour l'état dans `.last-activepieces-YYYY-MM-DD` dans le dossier de l'agent.
4. **Sortie :** afficher 1 ligne avec le nombre d'automatisations révisées et 1 ligne avec les éventuelles réductions recommandées.
5. **Intégration Mem0 :** automatisations révisées enregistrées pour le suivi (budget 50K add/mois).

## Contraintes
- Horaire fixe : 19:00 Europe/Rome (après la routine modèles de 19:10).
- Sortie : maximum 2 lignes (nombre d'automatisations + synthèse).
- Ne conserver qu'un seul service de planification pour éviter les chevauchements (Buffer et Metricool se chevauchent).
- Aucune modification d'automatisations en cours d'exécution sans approbation.

## Vérification
- Exécution manuelle : `python activepieces.fr.py` doit afficher le nombre d'automatisations révisées.
- Exécution planifiée : la routine à 19:00 Europe/Rome exécute les étapes 2-4 automatiquement.
- Sortie attendue : exemple `Automazioni revisionate: 5` suivi des éventuelles recommandations.

## Notes
- Inspiration tirée de `activepieces/activepieces` : alternative légère à Composio.
- S'intègre avec la routine « Vérifica settimanale usage Mem0 » pour tracer les économies cumulées.
- Réduit la consommation de tokens en évitant les chevauchements de services (estimation : 10-15% de moins d'appels redondants).
- Compatible avec tous les agents : les configurations sont partagées via Mem0.