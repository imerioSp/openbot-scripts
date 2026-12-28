name: smolagents-ottimizza-prompt
description: "Script pour optimiser les prompts en utilisant un toolset essentiel (smolagents) : réduit les tokens et le coût tout en maintenant la qualité. Réutilise la logique de compression de hermes-agent."

version: 1

## Procédure

1. **Exécute la routine** à 18:30 Europe/Rome (ou manuellement : `openbot.run_routine smolagents-ottimizza-prompt`).
2. **Insère le prompt** à optimiser (ou passe un fichier .prompt comme argument).
3. **Le script supprime :**
   - Lignes dupliquées et placeholders excessifs
   - Instructions non essentielles
   - Réduit à 1-2 exemples représentatifs au lieu de nombreux
4. **Définit une limite maximale de tokens** (défaut 2000, réglable).
5. **Sortie :** afficher 1 ligne avec le prompt optimisé et 1 ligne avec l'économie de tokens.
6. **Sauvegarde** la version optimisée dans `.last-smolagents-YYYY-MM-DD` dans le dossier de l'agent.

## Contraintes
- Horaire fixe : 18:30 Europe/Rome (avant la routine modèles de 19:00).
- Sortie : maximum 2 lignes (prompt optimisé + meta).
- Réduction de tokens attendue : minimum 10 %, cible 30 % pour les prompts longs.
- Aucune suppression d'instructions critiques pour la tâche (ex. règles WCAG, formats requis).
- Outils essentiels uniquement : db_query, token_count, format_output.

## Vérification
- Run manuel : `python smolagents.fr.py` doit afficher le prompt optimisé et l'économie de tokens.
- Run planifié : la routine à 18:30 Europe/Rome exécute automatiquement les étapes 2-5.
- Sortie attendue : exemple `Risparmio: 150 token (25% réduction)` suivi du prompt compressé.

## Notes
- Inspiration de `huggingface/smolagents` : framework léger pour les agents avec des outils minimaux.
- S'intègre avec la routine "Vérification hebdomadaire de l'usage Mem0" pour suivre les économies accumulées.
- Compatible avec tous les agents : l'économie s'accumule sur Mem0.