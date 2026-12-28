---
name: cv-editing-in-canva
description: "Modifica un CV existente en Canva: lee el diseño, corrige texto y layout vía
  conector, alinea los bloques y lo mantiene en una sola página. Úsalo cuando el CV vive en
  Canva y debe mejorarse o adaptarse, sin inventar nunca hechos."
---

# Procedimiento

1. **Lee el diseño.** Obtén el ID del diseño del enlace y abre el conector de Canva en solo lectura. Extrae texto, orden de las secciones y medidas de cada elemento (left, top, width, height, font, fontSize, lineHeight, color, align).
   - Regla: trabaja primero sobre una lectura completa, porque con las columnas el texto vuelve fuera de orden y corregirías la secuencia equivocada.

2. **Analiza.** Compara estructura, roles, fechas, erratas, coherencia de los títulos e impacto de las experiencias. Marca lo que falta (cifras, idiomas, certificaciones, fechas de los puestos individuales) y pídelo con una pregunta breve.
   - Regla: nunca inventes hechos, fechas, empresas o títulos, porque el CV debe permanecer verdadero.

3. **Prepara la versión ATS separada.** Genera un archivo a una sola columna, sin foto, con secciones estándar y fechas uniformes (docx + pdf).
   - Regla: mantén siempre este archivo distinto del diseño de Canva, porque un layout de dos columnas con foto no es legible por los ATS.

4. **Aplica las correcciones al diseño vía conector.** Corrige erratas, uniforma las fechas, reduce los datos personales a lo esencial (ciudad, teléfono con prefijo), traduce los títulos de sección, arregla los nombres de los roles. Usa los IDs de los elementos leídos en el paso 1.
   - Regla: no toques elementos fuera del área de la modificación, porque cualquier desplazamiento lateral rompe la paginación existente.

5. **Alinea cada bloque nuevo a la columna.** Reutiliza el mismo cuadro de texto de la columna (mismo left y width) con `textAlign: end`, para que el borde derecho coincida con las fechas y los nombres de las empresas.
   - Regla: no dejes texto alineado a la izquierda en una columna alineada a la derecha, porque aparece desfasado aunque esté en el sitio correcto.

6. **Fija la fuente y la jerarquía.** Título en una línea separada, en mayúsculas, en negrita, más pequeño que las entradas; entradas en redonda; cuerpo no por debajo de 12–13 px; lineHeight ~1,4; color coherente (gris para el texto secundario).
   - Regla: no bajes de 9 pt para que el bloque quepa, porque el texto se vuelve ilegible: mejor reestructurar o acortar.

7. **Cambia la familia de fuente a mano.** El conector de edición no cambia la familia: abre el editor de Canva, selecciona los elementos y aplica la misma tipografía que el resto del CV.
   - Regla: no guardes todavía: pasa antes por el paso 9 de verificación.

8. **Espacia en vertical.** Coloca el bloque nuevo a 5–10 px del elemento anterior.
   - Regla: no lo dejes dentro del espaciado de una entrada sin declararlo, porque parece pertenecer a esa experiencia.

9. **Verificación sistemática en la vista previa, antes de guardar.** Renderiza la vista previa actualizada del diseño y comprueba, elemento por elemento, comparando las medidas (left, top, width, height) y no solo la apariencia visual:
   - **Superposiciones:** ningún par de cuadros se interseca, ni entre textos ni entre texto y líneas divisorias o iconos.
   - **Textos que se desbordan:** cada cuadro queda dentro de su columna y no supera el margen ni el bloque siguiente; si una línea salta de línea, recalcula la altura esperada y reubica en consecuencia.
   - **Alineación entre bloques:** los elementos de la misma columna comparten el mismo borde (derecho o izquierdo) y el espaciado vertical es coherente (5–10 px).
   - **Una sola página, jerarquía y legibilidad:** página única, título más pesado que las entradas, cuerpo legible.
   - Regla: corrige las medidas, re-renderiza y repite la comprobación hasta que la vista previa esté limpia; un desplazamiento puede crear otro, así que no te detengas en la primera pasada.
   - Regla: si el conector no ofrece la vista previa, usa la captura del editor o exporta una preview: no guardes a ciegas.

10. **Mantén una sola página.** Comprueba el número de páginas en el diseño y elimina las vacías antes del export.
    - Regla: elimina siempre las páginas vacías antes de exportar, porque el PDF saldría en varias páginas incluso sin contenido.

11. **Guarda y confirma.** Guarda el diseño solo después de la comprobación del paso 9 y verifica que Canva confirme el guardado.
    - Regla: los cambios no guardados se pierden al cerrar, así que una vista previa limpia no vale si no se ha guardado.

12. **Para la revisión gráfica, delega.** Pasa a un agente gráfico las medidas exactas de los elementos (posición, cuadro, fuente, cuerpo, color) y las vistas previas, pidiendo la causa del problema y las correcciones por prioridad.
    - Regla: pasa números medidos, no impresiones, porque una revisión sin medidas lleva a correcciones al azar.

# Resultado esperado

- CV mejorado, con los cambios explicados uno por uno y una breve lista de los puntos débiles restantes.
- Diseño de Canva actualizado y guardado, en una sola página, más el archivo ATS separado.
- Lenguaje directo y concreto: cada crítica viene con la corrección propuesta.
- No envíes el CV a terceros, no postules, no publiques nada sin un ok explícito; no prometas entrevistas.

# Verificación final

- Vista previa comprobada y limpia (sin superposiciones, sin textos desbordados, bloques alineados) antes del guardado final.
- Una sola página, ningún elemento fuera de columna o superpuesto.
- Borde derecho alineado, jerarquía visible, cuerpo legible, misma tipografía que el resto del CV.
- Ningún hecho añadido que no estuviera ya en el CV original.
