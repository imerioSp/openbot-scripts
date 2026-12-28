---
name: PDF/UA accesibles desde Markdown
description: "Produce PDF/UA-1 etiquetados y accesibles a partir de archivos Markdown: pie de foto reales, heading coherentes, tablas con Scope, spans lang inline, marcadores y metadatos. Úsala cuando debas generar PDF accesibles multilingües y validarlos con veraPDF, qpdf y pdfinfo."
---

# Procedimiento

1. **Lee solo las fuentes indicadas** (Markdown de los idiomas pedidos y archivos de requisitos a11y). Abre la sección con las notas PDF/UA e ignora las demás carpetas.
2. **Quita el frontmatter YAML** antes de cualquier conversión, si no se imprime arriba del PDF.
3. **Convierte el Markdown a HTML** conservando los spans `lang` inline para las partes en otro idioma. Si el convertidor no los soporta, detente y señalalo en vez de perder el marcado.
4. **Construye los pies de foto antes de la conversión** del Markdown: tras la conversión `<strong>` ya es `<span class="strong">` y la regex no dispara. Envuelve el pie en un `<caption>` real con `break-inside: avoid`, así la tabla se lo lleva detrás incluso al salto de página.
5. **No normalices los heading a posteriori**: un H4 que sigue a un H2 sigue siendo H4, si no la jerarquía de marcadores miente.
6. **Marca las celdas de cabecera** con `/Scope Col` o `/Scope Row` según la orientación de la tabla: sin Scope el lector de pantalla no anuncia la cabecera.
7. **Gestiona el subtítulo** uniéndolo al H1 como `Span`: en PDF/UA-1 no existe un tag de subtítulo estándar, y un P separado parte el título.
8. **Genera el PDF** (reportlab o fpdf) en A4, con `lang` correcto (ej. it-IT, en-US), metadatos de título, autor e idioma, tags H1-H4, listas, tablas, párrafos y outline construido desde la jerarquía de títulos con textos legibles.
9. **Mantén los prompts como texto copiable**: ningún salto de línea rígido, si no el texto copiado se altera.
10. **Valida** con `veraPDF ua1`, `qpdf --check` y `pdfinfo` (debe salir Tagged: yes); abre el PDF y comprueba que el pie y la tabla estén en la misma página.

# Reglas

- Usa solo herramientas gratuitas/open source; si falta una librería o un tool, indica cuál hace falta y para qué, sin saltarse el problema.
- veraPDF puede acabar en un directorio temporal y no ser permanente: verifica al inicio que esté disponible.
- No publiques, no gastes, no contactes con terceros.

# Resultado esperado

Entrega los PDF en las rutas pedidas más el script/fuente regenerable, y un informe breve: qué está etiquetado y verificado, qué no ha sido posible verificar (ej. prueba con lector de pantalla real si el servidor no lo permite), qué tools faltaban.