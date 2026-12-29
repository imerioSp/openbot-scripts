---
name: Generación de changelog desde git log
description: "Genera un borrador de changelog leyendo el historial de git (git log) entre dos referencias (tags, commits o rango): agrupa commits por tipo, marca breaking changes y produce notas de versión en Markdown listas para revisar. Úsala cuando haya que preparar un changelog o notas de lanzamiento."
---

# Generación de changelog desde git log

Usa esta skill cuando debas preparar un changelog o notas de versión a partir de commits de git, sin inventar cambios que no estén en el log.

## Reglas básicas
- Solo lectura en el repositorio: no hagas commit, tag, push ni publiques releases.
- No inventes entradas: cada punto debe corresponder a un commit real (incluye hash corto o referencia).
- Sin secretos: si un mensaje de commit contiene un secreto, ocúltalo y repórtalo.
- Sin gastos ni publicaciones sin OK explícito.

## Procedimiento

1. **Define el rango.** Pide o deduce las dos referencias: inicio y fin (ej. `v1.2.0..HEAD`, último tag..HEAD). Confirma la rama (`git status --short`, `git log --oneline -5`).
2. **Recoge commits.** `git log --no-merges --pretty=format:'%h%x09%s%x09%an%x09%ad' --date=short <desde>..<hasta>`. Detalles: `git show --name-only <hash>`. Entre tags: `git log --oneline <tag1>..<tag2>`.
3. **Agrupa cambios.** Clasifica por tipo (feat, fix, docs, refactor, test, chore, perf, security). Usa prefijo Conventional Commits si existe; si no, deduce por mensaje/archivos y marca la incertidumbre.
4. **Resalta lo importante.** Separa breaking changes (`!` o `BREAKING CHANGE`), arreglos de seguridad y migraciones/acciones requeridas.
5. **Redacta el borrador en Markdown.** Estructura: `## [versión] - AAAA-MM-DD`, luego `### Añadido`, `### Corregido`, `### Seguridad`, `### Acción requerida` (solo las que apliquen). Una línea clara por entrada.
6. **Verifica.** El número de entradas coincide con commits relevantes, sin duplicados y con fecha/versión correctas. Lista commits ambiguos.

## Resultado esperado
- Borrador Markdown con el rango usado, secciones por tipo y referencias de commit.
- Lista de commits ambiguos/excluidos (merges, vacíos) con motivo.

## Verificación
- Cada entrada apunta a un commit real del rango.
- Nada inventado; lo incierto se marca "por confirmar".
- Ningún commit/tag/push realizado.
