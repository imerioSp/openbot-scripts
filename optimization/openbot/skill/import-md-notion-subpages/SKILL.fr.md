---
id: local-skill-import-md-notion-subpages
name: Importa .md come sottopagine Notion
description: "Importe les pages Notion avec sous-pages depuis des fichiers Markdown : lecture parallèle des pages, extraction ciblée des contenus, sauvegarde de l'output énorme en fichier local et mise à jour des règles des agents."
---

## Scopo
Scansiona le pagine Notion dei progetti per link a file `.md` locali (`/data/OpenBot/Shared/*.md`), li importa come sottopagine Notion sotto l'hub di progetto corretto e sostituisce i link con menzioni native Notion (`<mention>`).

## Quando usare
Quando ci sono file `.md` in `/data/OpenBot/Shared/` linkati da pagine Notion e vanno resi nativi su Notion.

## Passi (generici, riutilizzabili)
1. Scansiona le pagine Notion di ogni progetto hub per link `/data/OpenBot/Shared/*.md`.
2. Per ogni link trovato, leggi il file `.md` corrispondente dalla shell.
3. Determina l'hub di progetto corretto dalla pagina che fa il riferimento.
4. Crea una sottopagine Notion con il contenuto del file `.md` sotto quell'hub usando `notion-create-pages`.
5. Sostituisci il link `.md` nella pagina Notion con una menzione nativa usando `notion-update-page` con `content_updates` (`old_str` → `new_str`, `replace_all_matches: true`).
6. Verifica che nessun link `.md` locale rimanga, tranne quelli esclusi per piano.

## Esclusioni
I file esclusi per piano (es. `kuromasu-pre-analisi-2026-12-26.md`) non vanno importati e i loro link restano.
