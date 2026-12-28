name: agno-memory-integrazione
description: "Script agno pour l'intégration de la mémoire persistante : gère la persistance de mémoire cross-turn et l'enregistrement des schémas de prompt dans Mem0, réduisant les pertes de contexte entre les tours."

version: 1

## Procédure

1. **Exécute la routine** à 18:30 Europe/Rome (ou manuellement : `openbot.run_routine agno-memory-integrazione`).
2. **Le script charge** les mémoires actives depuis Mem0 et vérifie la cohérence cross-turn.
3. **Pour chaque mémoire :**
   - Vérifie que `user_id` et `agent_id` sont présents et cohérents
   - Estime le token approximatif (1 token ≈ 4 caractères en italien)
   - Tags automatiques selon le contenu (italien, concis, wcag, etc.)
4. **Enregistrement :** tous les schémas enregistrés dans `shared/openbot-scripts/agno/prompt_schema.json`.
5. **Sortie :** afficher 1 ligne avec le nombre de mémoires traitées et 1 ligne avec les éventuelles erreurs de validation.
6. **Intégration Mem0 :** nouvelles mémoires enregistrées avec `add_memory({text: "Memoria agno ID X, Y token stimati, tag Z", user_id: "imerio", agent_id: "OptimizerBot", app_id: "openbot"})`.

## Contraintes
- Horaire fixe : 18:30 Europe/Rome (avant la routine modèles de 19:00).
- Chaque mémoire doit avoir `user_id` et `agent_id` obligatoires.
- Les tags sont suggérés automatiquement mais modifiables par l'utilisateur.
- Coût : 1 appel API par mémoire (minimum), mode batch disponible pour >5 mémoires.
- Format de sortie JSON strict : aucun champ optionnel omis sans raison.

## Vérification
- Exécution manuelle : `python agno-memory.fr.py` doit afficher « Memorie processate: N » et « Valid: True/False ».
- Exécution planifiée : la routine à 18:30 Europe/Rome exécute les étapes 2-5 automatiquement.
- Sortie attendue : exemple `Memorie processate: 12, Errori: 0` suivi du chemin du fichier JSON.

## Notes
- Inspiration tirée de `agno/agno-memory` : mémoire persistante pour les agents.
- S'intègre avec la routine « Verifica settimanale usage Mem0 » pour tracer les mémoires mises à jour.
- Réduit la consommation de tokens en évitant les pertes de contexte entre les tours (estimation : 15-20% de redondances en moins).
- Compatible avec tous les agents : les mémoires sont partagées via Mem0.
- Réutilisable : les mêmes schémas peuvent être utilisés pour générer de la documentation automatique.