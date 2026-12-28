---
id: local-skill-import-md-notion-subpages
name: Importar .md como subpáginas Notion
description: Escanea páginas Notion en busca de enlaces a archivos .md locales, los importa como subpáginas Notion bajo el hub de proyecto correcto y sustituye los enlaces por menciones nativas de Notion.
---

## Propósito
Escanea las páginas Notion de los proyectos para detectar enlaces a archivos `.md` locales (`/data/OpenBot/Shared/*.md`), los importa como subpáginas Notion bajo el hub de proyecto correcto y sustituye los enlaces por menciones nativas de Notion (`<mention>`).

## Cuándo usar
Cuando hay archivos `.md` en `/data/OpenBot/Shared/` enlazados desde páginas Notion y hay que volverlos nativos en Notion.

## Pasos (genéricos, reutilizables)
1. Escanea las páginas Notion de cada hub de proyecto en busca de enlaces `/data/OpenBot/Shared/*.md`.
2. Para cada enlace encontrado, lee el archivo `.md` correspondiente desde la shell.
3. Determina el hub de proyecto correcto a partir de la página que hace la referencia.
4. Crea una subpágina Notion con el contenido del archivo `.md` bajo ese hub usando `notion-create-pages`.
5. Sustituye el enlace `.md` en la página Notion por una mención nativa usando `notion-update-page` con `content_updates` (`old_str` → `new_str`, `replace_all_matches: true`).
6. Verifica que no quede ningún enlace `.md` local, salvo los excluidos por el plan.

## Exclusiones
Los archivos excluidos por el plan (ej. `kuromasu-pre-analisi-2026-12-26.md`) no deben importarse y sus enlaces quedan como están.