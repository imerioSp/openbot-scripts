---
name: notion-reordinamento
description: "Workflow para reordenar y organizar páginas y bases de datos en Notion: inventario, diagnósticos, backup antes del reorden, creación de hub y subpáginas, renombrado con update_properties, actualización de índices. Úsalo cuando el usuario quiere limpiar/reordenar un workspace Notion o cuando emerge un desperdicio de estructura (páginas duplicadas, demasiado largas, huérfanas)."
---

# Reorden de Notion

## Objetivo
Hacer legible un workspace Notion sin perder ni duplicar contenido, quedando dentro de la lista de permisos concedidos por el usuario. El reorden siempre debe ser reversible o de todos modos protegible con un backup.

## Workflow

1. **Inventario**
   - Busca páginas y bases: `notion-search` con queries genéricas (`progetto`, `app`, `bot`, `analisi`, etc.).
   - Haz fetch de cada página una sola vez y guarda título, secciones y longitud (contar palabras).
   - No abras la misma página más de una vez.
   - Clasifica: base, páginas top-level, subpáginas.

2. **Diagnóstico**
   - Duplicados o contenido superponible (ej. página principal con análisis superado + histórico separado).
   - Grupos similares para agrupar bajo un hub.
   - Páginas demasiado largas: umbral ~8-10 secciones o ~1500 palabras.
   - Páginas huérfanas sin enlaces.

3. **Backup antes del reorden**
   - Antes de cada «spoke» (troceado o reorganización), crea una subpágina `Backup pre-riordino` con el contenido original completo.
   - Copia el contenido limpio: el `text` del fetch incluye un wrapper `<page ...>...</page>`; quita el wrapper, `<properties>`, `<iconMetadata>`, `<ancestor-path>` antes de guardar.

4. **Crear hub y subpáginas**
   - Hub: secciones fijas Objetivo, Estado, Decisiones, Índice, Enlaces.
   - Índice: enlaces a las subpáginas (mentions nativas de Notion, no markdown crudo).
   - Subpáginas: contenido de las secciones correspondientes + sección «Documentos vinculados» que apunta al hub.
   - No borres nada: la página original queda como «original» o como backup.

5. **Renombrar**
   - Usa `notion-update-page` con `command: "update_properties"` y `properties: { title: "Nuovo titolo" }`.
   - No uses `replace_content` con `allow_deleting_content: true` (borra contenido).
   - El renombrado es reversible (se vuelve a poner el título viejo).

6. **Actualizar índices**
   - Las mentions nativas de Notion resuelven automáticamente el título actualizado: verifica antes de hacer update_content.
   - Si el texto visible del enlace es viejo, usa `update_content` con `old_str`/`new_str` mínimos que matcheen una sola vez.
   - Nunca `replace_content` sin confirmación.

## Restricciones comunes
- Nunca borrar, unir o archivar sin ok explícito del usuario.
- No tocar bases sin necesidad y sin ok.
- Ningún gasto, ningún envío, ninguna modificación en Linear/GitHub sin permiso.
- Si una operación requiere `allow_deleting_content: true`, saltala y señalala en el report.
- Límite: no pasar del perímetro del usuario.

## Verificación
- Vuelve a hacer fetch de las páginas modificadas y confirma título, contenido y enlaces.
- Compara backup y contenido antes/después.
- Reporta: páginas creadas/modificadas (título + URL), saltadas con motivo, puntos que requieren ok.