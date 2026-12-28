---
name: Connekteurs Notion, Linear et Jira
description: "Utiliser les connekteurs Composio pour lire et écrire sur Notion, Linear et Jira quand les connekteurs MCP directs ne sont pas exposés ou renvoient une erreur, en évitant de se bloquer et en respectant les formats exigés par Linear."
---

# Connekteurs Notion, Linear, Jira

## Procédure
1. Vérifie les connekteurs MCP directs (Notion, Linear, Jira). S'ils ne sont pas exposés ou renvoient une erreur, passe aux connekteurs Composio pour lire et écrire (ne bloque pas).
2. Avant de créer des pages Notion ou des issues Linear, vérifie les noms exacts des champs requis par le schéma du tool. N'utilise pas `title` pour `notion_create_pages` (champ inconnu).
3. Linear : n'utilise que des étiquettes déjà existantes. Récupère d'abord les étiquettes disponibles de l'équipe et réutilise celles-ci ; `addLabels` échoue si l'une n'existe pas.
4. Linear : passe `teamId` sous forme d'UUID (un identifiant court/un nom n'est pas accepté).
5. Linear : pour les couleurs, n'utilise que des valeurs hexadécimales.
6. Si un tool MCP n'est pas disponible dans la session, sauvegarde les livrables dans `Shared` comme brouillon prêt et importe/publie via Composio, sans attendre.
7. Quand tu notifies d'autres bots : un seul message par bot, règle Composio, `priority false`, aucune demande de réponse.

## Gestion des erreurs
- Erreur de validation (`unknown field`, `teamId must be a UUID`, `color must be a hexadecimal color`, étiquette introuvable) : corrige le champ et réessaie une fois ; si elle persiste, rapporte l'erreur exacte et le payload utilisé.
- N'invente jamais d'ID/slug/sujets : relis-les depuis le schéma ou depuis le résultat précédent.

## Vérification
- Aucune erreur de validation sur les champs ci-dessus.
- Pages/issues créées ou mises à jour et lien ou ID noté dans le livrable.
- Un seul message envoyé par bot (si nécessaire).
