---
id: local-skill-import-md-notion-subpages
name: Importer .md comme sous-pages Notion
description: Parcourt les pages Notion pour détecter des liens vers des fichiers .md locaux, les importe comme sous-pages Notion sous le hub de projet correct et remplace les liens par des mentions natives Notion.
---

## Objectif
Parcourt les pages Notion des projets pour détecter des liens vers des fichiers `.md` locaux (`/data/OpenBot/Shared/*.md`), les importe comme sous-pages Notion sous le hub de projet correct et remplace les liens par des mentions natives Notion (`<mention>`).

## Quand utiliser
Quand il y a des fichiers `.md` dans `/data/OpenBot/Shared/` référencés depuis des pages Notion et qu'ils doivent être rendus natifs sur Notion.

## Étapes (génériques, réutilisables)
1. Parcourt les pages Notion de chaque hub de projet pour détecter les liens `/data/OpenBot/Shared/*.md`.
2. Pour chaque lien trouvé, lis le fichier `.md` correspondant depuis la shell.
3. Détermine le hub de projet correct à partir de la page qui fait la référence.
4. Crée une sous-page Notion avec le contenu du fichier `.md` sous ce hub en utilisant `notion-create-pages`.
5. Remplace le lien `.md` dans la page Notion par une mention native en utilisant `notion-update-page` avec `content_updates` (`old_str` → `new_str`, `replace_all_matches: true`).
6. Vérifie qu'aucun lien `.md` local ne subsiste, sauf ceux exclus par le plan.

## Exclusions
Les fichiers exclus par le plan (ex. `kuromasu-pre-analisi-2026-12-26.md`) ne doivent pas être importés et leurs liens restent tels quels.