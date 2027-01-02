---
name: Accès Notion à faible consommation
description: "Procédure pour trouver et lire des pages Notion avec les outils MCP (notion-search, notion-fetch), en réduisant la consommation de tokens : une page à la fois, extraction ciblée, aucun re-fetch et sauvegarde de la sortie énorme dans un fichier local."
example-prompt: Lis la page Notion « il progetto (Kurodoko) — Analyse détaillée et business case » en utilisant uniquement les outils MCP, sans utiliser le navigateur.
---

# Accès Notion à faible consommation

## Objectif
Récupérer le contenu d'une page Notion (URL, titre, contenu) avec les outils MCP Notion, sans gaspiller de tokens : la page est lue au maximum une fois par tour, seules les sections utiles sont extraites, et une sortie énorme est sauvegardée dans un fichier local au lieu d'être relue.

## Procédure
1. Vérifier la connexion : dans execute, `search({query:"notion"})` pour lister les outils `tools.notion[...]`. S'ils manquent, utilise les connecteurs Composio (voir la skill « Connettori Notion Linear Jira »).
2. Trouver la page : `tools.notion["notion-search"]({query:"..."})` avec le titre ou des mots clés. On obtient l'URL ou l'ID. N'utilise pas webfetch sur les URLs `app.notion.com` : ces pages sont privées et inaccessibles via webfetch.
3. Lire la page : `tools.notion["notion-fetch"]({id: <url o id>})`. Vérifier les flags d'omission (`truncated`, `unknown_block_count`, `unknown_block_ids`) et la cohérence entre l'URL et le titre.
4. Réduire les tokens :
   - Une page à la fois : ne pas refaire le fetch de la même page dans le même tour.
   - Depuis la réponse « text » (Notion-flavored Markdown), extraire seulement les sections demandées ; ne pas relire tout le résultat.
   - Si la page est énorme et le résultat est tronqué, sauvegarder toute la sortie dans un fichier local (shell/python) et travailler sur le fichier.
5. Mettre à jour : `tools.notion["notion-update-page"]` avec l'ID de la page, après avoir vérifié les champs depuis le fetch.

## Contraintes
- Le contenu est du Notion-flavored Markdown : ne pas l'interpréter ni le réécrire avec une syntaxe Markdown standard inventée.
- Ne pas inventer d'ID, de propriétés ou de valeurs : relire depuis le schéma ou le résultat.
- Toute donnée extraite doit pouvoir être citée à la source (page Notion ou URL vérifiée).

## Vérification
- La page trouvée a une URL/ID cohérente avec la recherche.
- Les flags de truncation sont vérifiés.
- Le contenu extrait provient d'un unique fetch de la page.