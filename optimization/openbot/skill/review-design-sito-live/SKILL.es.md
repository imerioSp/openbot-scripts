---
name: review-design-sito-live
description: "Revisión periódica de diseño y UX visual de un sitio live, con deduplicación en Linear e issues detalladas (dónde, criterio, evidencia, impacto, fix, verificación). Úsala para las revisiones recurrentes de il progetto o de otro sitio cuando la petición es «review design» sin cambios ni deploy."
example-prompt: "Revisión periódica de diseño de il progetto: busca en Linear si el problema ya existe, si no abre una issue detallada."
---

# Revisión de diseño de un sitio live

Objetivo: encontrar problemas reales de diseño/UX visual en un sitio publicado y trazlos sin duplicados, sin tocar el sitio.

## Restricciones
- Solo lectura en el sitio: ninguna modificación, ningún deploy, ningún gasto, ninguna recolección de datos.
- No abras issues duplicadas: busca siempre primero en Linear.
- No cierres issues existentes; no asignes estados ni asignatarios salvo petición.
- Si hace falta una decisión del propietario (el usuario), escríbela y para.

## Pasos
1. Abre el sitio live y revisa las páginas principales: home, hub/listas, calendario, ficha de detalle, form y páginas de servicio (señales, avisos). Si es útil, abre también la preview (p. ej. `*.pages.dev`) para saber si el problema es solo del live.
2. Para cada página mira, en orden:
   - fechas y horarios: formato coherente, no ambiguo, pasado no pasado como «próximo»;
   - jerarquía y acciones: CTA claro, ningún botón activo junto a un dato «no disponible»;
   - estados: vacío, error, deshabilitado, focus, hover, dark mode;
   - jerarquía visual y colores: contraste, tipos que usan colores semánticos equivocados;
   - enlaces y breadcrumb: destino coherente con la etiqueta.
3. Distingue un problema de diseño de un problema de datos/deploy: si el sitio muestra datos viejos, verifica si depende de la publicación y remite a la issue existente en vez de abrir una nueva de diseño.
4. Busca en Linear (proyecto del sitio, p. ej. il progetto) palabras clave del problema, también con sinónimos; comprueba títulos y descripciones de las issues abiertas y recientemente cerradas.
5. Para cada problema nuevo abre una issue con: dónde (página y punto), criterio, evidencia (texto/medida observada), impacto, fix sugerido (tokens, valores, layout, estados), verificación (cómo comprobarlo a la vista). Un problema por issue.
6. Cierra con un resumen breve: issues abiertas con título y un número, otras observaciones ya conocidas, lo que no has podido verificar y por qué.

## Verificación
- Cada issue nueva tiene evidencia concreta y no repite una existente.
- El sitio no ha sido modificado.
- El resumen enumera también lo que no se ha verificado (p. ej. render a 390/1280 px o dark mode si faltan herramientas de captura).
