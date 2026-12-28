---
id: local-skill-import-md-notion-subpages
name: Importar .md como subpáginas Notion
description: Digitaliza páginas Notion à procura de links para ficheiros .md locais, importa-os como subpáginas Notion sob o hub de projeto correto e substitui os links por menções nativas do Notion.
---

## Objetivo
Digitaliza as páginas Notion dos projetos à procura de links para ficheiros `.md` locais (`/data/OpenBot/Shared/*.md`), importa-os como subpáginas Notion sob o hub de projeto correto e substitui os links por menções nativas do Notion (`<mention>`).

## Quando usar
Quando existem ficheiros `.md` em `/data/OpenBot/Shared/` linked a partir de páginas Notion e precisam de se tornar nativos no Notion.

## Passos (genéricos, reutilizáveis)
1. Digitaliza as páginas Notion de cada hub de projeto à procura de links `/data/OpenBot/Shared/*.md`.
2. Para cada link encontrado, lê o ficheiro `.md` correspondente a partir da shell.
3. Determina o hub de projeto correto a partir da página que faz a referência.
4. Cria uma subpágina Notion com o conteúdo do ficheiro `.md` sob esse hub usando `notion-create-pages`.
5. Substitui o link `.md` na página Notion por uma menção nativa usando `notion-update-page` com `content_updates` (`old_str` → `new_str`, `replace_all_matches: true`).
6. Verifica se não fica nenhum link `.md` local, exceto os excluídos pelo plano.

## Exclusões
Os ficheiros excluídos pelo plano (ex. `kuromasu-pre-analisi-2026-12-26.md`) não devem ser importados e os seus links ficam como estão.