---
name: checklist-rimozione-provider
description: "Supprime un provider AI de tous les points, pas seulement des fichiers
  de configuration, et vérifie avant de le déclarer supprimé. Utilise-la quand un
  provider doit être désactivé ou retiré d'OpenBot/OpenCode."
---

# Checklist suppression de provider

## Résultat attendu
Le provider a disparu de chaque point, pas seulement des fichiers, et la déclaration "supprimé" est vérifiée.

## Procédure
1. Cherche le provider partout : `opencode.json`, provider-runtimes, catalogue OpenBot, clés API enregistrées, serveurs MCP, variables d'environnement et modèles principaux/fallback de chaque agent.
2. Vérifie aussi les réglages de l'app, pas seulement les fichiers : provider, modèles et clés peuvent rester dans l'UI.
3. Avant de toucher, note chaque chemin trouvé et mets de côté une copie des entrées.
4. Supprime dans l'ordre : agents (principal et fallback), catalogue/runtime, clés, fichiers résiduels.
5. Vérifie après : aucun agent ne l'utilise, le catalogue ne l'énumère pas, aucune clé ne reste.
6. Seulement alors déclare "supprimé", en énumérant les points vérifiés et ceux que tu n'as pas pu contrôler.

## Contraintes
- Ne supprime pas des données que tu ne sais pas reconstituer : déplace-les dans une sauvegarde.
- Si un point n'est pas vérifiable, dis-le au lieu de déclarer l'opération complète.
- Ne partage jamais de clés ou de secrets dans le chat.

## Vérification
Une recherche finale du nom ou de l'id du provider ne renvoie rien dans les chemins contrôlés.