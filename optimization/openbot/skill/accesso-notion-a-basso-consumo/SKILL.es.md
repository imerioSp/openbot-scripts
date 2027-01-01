---
name: Acceso a Notion de bajo consumo
description: "Procedimiento para encontrar y leer páginas de Notion con las herramientas MCP (notion-search, notion-fetch), reduciendo el consumo de tokens: una página a la vez, extracción dirigida, sin re-fetch y guardado de la salida enorme en un archivo local."
example-prompt: Lee la página de Notion « il progetto (Kurodoko) — Análisis detallado y business case » usando solo las herramientas MCP, sin usar el navegador.
---

# Acceso a Notion de bajo consumo

## Propósito
Recuperar el contenido de una página de Notion (URL, título, contenido) con las herramientas MCP de Notion, sin desperdiciar tokens: la página se lee como máximo una vez por turno, solo se extraen las secciones necesarias, y una salida enorme se guarda en un archivo local en lugar de releerse.

## Procedimiento
1. Verificar la conexión: en execute, `search({query:"notion"})` para listar las herramientas `tools.notion[...]`. Si faltan, usa los conectores de Composio (ver la skill "Connettori Notion Linear Jira").
2. Encontrar la página: `tools.notion["notion-search"]({query:"..."})` con el título o palabras clave. Se obtiene la URL o el ID. No se usa webfetch en URLs `app.notion.com`: esas páginas son privadas y no alcanzables desde webfetch.
3. Leer la página: `tools.notion["notion-fetch"]({id: <url o id>})`. Comprobar los flags de omisión (`truncated`, `unknown_block_count`, `unknown_block_ids`) y la coherencia entre URL y título.
4. Reducir los tokens:
   - Una página a la vez: no repetir el fetch de la misma página en el mismo turno.
   - De la respuesta "text" (Notion-flavored Markdown) extraer solo las secciones pedidas; no releer todo el resultado.
   - Si la página es enorme y el resultado está truncado, guardar toda la salida en un archivo local (shell/python) y trabajar sobre el archivo.
5. Actualizar: `tools.notion["notion-update-page"]` con el ID de la página, tras verificar los campos desde el fetch.

## Restricciones
- El contenido es Notion-flavored Markdown: no interpretarlo ni reescribirlo con sintaxis Markdown estándar inventada.
- No inventar IDs, propiedades ni valores: releerlos del esquema o del resultado.
- Cada dato extraído debe poder citarse a la fuente (página de Notion o URL verificada).

## Verificación
- La página encontrada tiene URL/ID coherente con la búsqueda.
- Los flags de truncation están comprobados.
- El contenido extraído proviene de un único fetch de la página.