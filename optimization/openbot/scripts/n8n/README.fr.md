name: n8n-workflow-ottimizzazione
description: "Script n8n pour optimisation de workflow : réduit les nœuds redondants et la consommation de tokens dans les chaînes d'automatisation, avec dry-run mode pour tester les modifications avant de les appliquer."

version: 1

## Procédure

1. **Exécute la routine** à 19:10 Europe/Rome (ou manuellement : `openbot.run_routine n8n-workflow-ottimizzazione`).
2. **Le script charge** les workflows n8n depuis le dossier `n8n/` et analyse la structure des nœuds.
3. **Pour chaque workflow :**
   - Identifie les nœuds dupliqués ou redondants (mêmes fonctions, sorties identiques)
   - Vérifie les chemins de fallback non nécessaires
   - Suggère des regroupements de nœuds liés
4. **Sortie en dry-run :** affiche la modification proposée sans l'appliquer (utilise le flag `--dry-run`).
5. **Sortie finale :** afficher 1 ligne avec le nombre de nœuds analysés et 1 ligne avec le nombre de nœuds suggérés pour suppression/regroupement.
6. **Intégration Mem0 :** les workflows optimisés sont enregistrés pour le tracking (budget 50K add/mois).

## Contraintes
- Horaire fixe : 19:10 Europe/Rome (après la routine modèles de 19:00, avant langgraph 19:15).
- Sortie : maximum 2 lignes (nombre de nœuds analysés + suggérés).
- Mode dry-run obligatoire pour la première exécution : vérifier les modifications avant de les appliquer.
- Aucune suppression de nœuds critiques pour la tâche (ex. nœuds de déclenchement ou finaux).
- Outils essentiels : seule réorganisation logique, aucun appel API externe dans ce script.

## Vérification
- Run manuel : `python3 n8n/token-report-workflow.json` (ou script équivalent) doit afficher l'analyse des nœuds.
- Run planifié : la routine à 19:10 Europe/Rome exécute automatiquement les étapes 2-5.
- Sortie attendue : exemple `Nœuds analysés : 24, Suppressions suggérées : 6, Regroupements suggérés : 4`.

## Notes
- Inspiration de `n8n/token-report-workflow.json` : workflow pour les rapports de tokens et les automations.
- S'intègre avec la routine "Vérification hebdomadaire de l'usage Mem0" pour suivre les optimisations.
- Réduit la consommation de tokens en évitant les nœuds redondants (estimation : 15-20 % de moins d'appels erronés).
- Compatible avec tous les agents : les workflows sont configurables pour chaque agent.
- Toujours utiliser `--dry-run` au premier run pour vérifier les modifications proposées.

## Avertissements
- Les fichiers JSON n8n contiennent des configurations complexes : faire une sauvegarde avant les modifications automatiques.
- Les modifications proposées par le script doivent être vérifiées manuellement avant d'être appliquées au workflow actif.
- En cas de doute, conserver la configuration originale et demander une révision à @Orchestratore.