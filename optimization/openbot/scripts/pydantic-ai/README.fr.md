name: pydantic-schema-prompt
description: "Script pour les schémas typed (pydantic) de prompts et records d'usage : validation, documentation auto-générée, réduction des erreurs de formatage. S'intègre avec Mem0 pour le tracking de l'économie de tokens."

version: 1

## Procédure

1. **Exécute la routine** à 18:45 Europe/Rome (ou manuellement : `openbot.run_routine pydantic-schema-prompt`).
2. **Le script génère/mets à jour** les schémas typed pour tous les prompts des agents (system + user template avec {{input}}).
3. **Pour chaque prompt :**
   - Validation : contrôle que `{{input}}` soit présent
   - Estimation approximative des tokens (1 token ≈ 4 caractères en italien)
   - Tags automatiques selon le contenu (italien, concis, wcag, etc.)
4. **Sauvegarde :** tous les schémas sont sauvegardés dans `shared/openbot-scripts/pydantic-ai/prompt_schema.json`.
5. **Sortie :** afficher 1 ligne avec le nombre de prompts traités et 1 ligne avec d'éventuelles erreurs de validation.
6. **Intégration Mem0 :** les nouveaux schémas sont enregistrés dans Mem0 avec `add_memory({text: "Schema prompt nuovo: ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Contraintes
- Horaire fixe : 18:45 Europe/Rome (avant la routine modèles de 19:00).
- Chaque prompt doit avoir `{{input}}` dans le template user (obligatoire).
- Les tags sont suggérés automatiquement mais modifiables par l'utilisateur.
- Coût : 1 call API par prompt (minimum), batch mode disponible pour >5 prompts.
- Format de sortie JSON rigoureux : aucun champ optionnel omit sans raison.

## Vérification
- Run manuel : `python schemas.fr.py` doit afficher "Prompt salvati: N" et "Usage record valid: True/False".
- Run planifié : la routine à 18:45 Europe/Rome exécute automatiquement les étapes 2-5.
- Sortie attendue : exemple `Prompt processati: 8, Errori: 0` suivi du chemin du fichier JSON.

## Notes
- Inspiration de `pydantic/pydantic-ai` : validation de données type-safe pour les workflows LLM.
- S'intègre avec la routine "Vérification hebdomadaire de l'usage Mem0" pour suivre les schémas mis à jour.
- Compatible avec tous les agents : les schémas sont partagés via Mem0.
- Réutilisable : les mêmes schémas peuvent être utilisés pour générer de la documentation automatique.