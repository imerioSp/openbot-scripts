name: hermes-extraction-patterns
description: "Script hermes pour les skills/triggers/output d'extraction de patterns : extrait les patterns récurrents des prompts/instructions des agents, réduit les répétitions et améliore la qualité des outputs."

version: 1

## Procédure

1. **Exécute la routine** à 18:45 Europe/Rome (ou manuellement : `openbot.run_routine hermes-extraction-patterns`).
2. **Le script analyse** les prompts et les instructions des agents pour détecter les patterns récurrents.
3. **Pour chaque prompt/instruction :**
   - Identifie les patterns structurels (format, ton, structure demandée)
   - Supprime les répétitions non essentielles
   - Suggère des optimisations pour réduire les tokens tout en maintenant la qualité
4. **Enregistrement :** patterns extraits enregistrés dans `shared/openbot-scripts/hermes/extracted-patterns.json`.
5. **Sortie :** afficher 1 ligne avec le nombre de patterns extraits et 1 ligne avec les éventuelles suggestions d'optimisation.
6. **Intégration Mem0 :** patterns extraits enregistrés pour le suivi (budget 50K add/mois).

## Contraintes
- Horaire fixe : 18:45 Europe/Rome (avant la routine modèles de 19:00).
- Chaque pattern doit avoir une étiquette identifiante unique.
- Les optimisations sont suggérées mais non imposées : la décision finale appartient à l'utilisateur.
- Coût : 1 appel API par batch de prompts (minimum), mode batch disponible pour >10 prompts.
- Format de sortie JSON : label, description, token_risparmio_stimato.

## Vérification
- Exécution manuelle : `python skills-patterns.fr.py` doit afficher « Pattern estratti: N » et « Suggerimenti: M ».
- Exécution planifiée : la routine à 18:45 Europe/Rome exécute les étapes 2-5 automatiquement.
- Sortie attendue : exemple `Pattern estratti: 8, Suggerimenti: 3` suivi du chemin du fichier JSON.

## Notes
- Inspiration tirée de `hermes/skills-patterns` : extraction de patterns pour les agents italiens.
- S'intègre avec la routine « Verifica settimanale usage Mem0 » pour tracer les extractions.
- Réduit la consommation de tokens en supprimant les répétitions inutiles (estimation : 10-15% en moins pour les prompts longs).
- Compatible avec tous les agents : les patterns sont configurables pour chaque agent.
- Réutilisable : les mêmes patterns peuvent être appliqués à des prompts similaires à l'avenir.