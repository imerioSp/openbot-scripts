---
name: Preparación de metadatos KDP
description: "Prepara los metadatos KDP de un libro low-content: descripción en HTML con solo las etiquetas permitidas, exactamente 3 categorías del selector KDP, adult only y edad mínima para cada versión, con verificación final obligatoria contra la guía de publicación KDP. Úsala cuando debas completar o actualizar la ficha de metadatos de un libro destinado a Amazon KDP."
---

# Skill: Preparación de metadatos KDP

# Preparación de metadatos KDP

## Procedimiento

1. Reúne desde el brief: título, subtítulo, nicho, idioma, marketplace, trim size, número de páginas, versiones previstas (impreso y Kindle) y público. No inventes datos faltantes: pídelos.

2. Verifica que las tablas `kdp_*` necesarias (`kdp_metadata`, `kdp_pipeline_log`) existan; si falta una, señálala y detente en vez de crear estructuras alternativas.

3. Prepara los campos: título, subtítulo, descripción, 7 palabras clave, 3 categorías, precio, royalty estimada.

4. Escribe la descripción en HTML usando solo las etiquetas permitidas por KDP: `p`, `ul`, `li`, `b`, `i`. Comprueba que cada etiqueta abierta esté cerrada, porque el campo Description acepta HTML pero las etiquetas no permitidas o desequilibradas se rechazan o se muestran como texto. Añade a cada versión una línea de cierre en HTML con formato, dimensiones y páginas (ej. `Softcover, 6 x 9 in, 102 pagine.` / `Kindle eBook, 102 pagine.`).

5. Elige exactamente 3 categorías entre las realmente presentes en el selector KDP, verificándolas en el selector del marketplace de referencia; KDP permite un máximo de 3 y rutas inexistentes no se aceptan. Si una categoría esperada no aparece, toma la más cercana disponible y anota la sustitución en el reporte.

6. Para cada versión (impreso y Kindle) indica siempre y de forma explícita `Adult only: Sí/No` y `Edad mínima de lectura: N+`; es un campo obligatorio de la ficha y se rellena por separado para ambas versiones.

7. Respeta las reglas KDP sobre los textos: nada de «free», «best», nombres de marcas o autores ajenos, todo en mayúsculas, promesas médicas o legales, datos personales. Sustituye por una formulación neutra y descriptiva.

8. Establece 7 palabras clave útiles y distintas, sin repetir el título ni usar marcas; usa variantes de búsqueda reales del nicho.

9. Calcula la royalty con la fórmula KDP del marketplace elegido (para el impreso: precio menos coste de impresión, para el ebook: tasa del 70% o 35% según la franja de precio) y reporta tanto el precio como la royalty estimada.

10. Guarda los metadatos como borrador en `kdp_metadata`, actualiza el archivo de trabajo `metadati-kdp.md` y el log de la pipeline. No publiques ni cargues nada en KDP: espera la aprobación humana.

11. Cuando las palabras clave o las categorías lo requieran, haz que SEO Growth valide la elección antes de cerrar el borrador.

12. Verificación final obligatoria (gate antes de la entrega): no declares los metadatos completos hasta que hayas comparado cada campo con la guía de publicación KDP y sus directrices vinculadas. Abre la guía «Empieza a publicar con KDP» (https://kdp.amazon.com/it_IT/help/topic/GHKDSCW2KQ3K4UU4) y sus páginas vinculadas aquí enumeradas, luego rellena el checklist del punto «Cómo comprobar». Si un campo o una elección no está cubierto o no es verificable (ej. categoría ausente en el selector, dato faltante), decláralo en el reporte con el impacto, en vez de inventar un valor.

## Fuentes KDP a usar en el gate final

Página madre: guía «Empieza a publicar con KDP» (GHKDSCW2KQ3K4UU4). Cubre tipos de contenido permitidos, contenidos ya publicados en otros sitios y requisitos/directrices de publicación. Páginas vinculadas a comprobar para los metadatos:

- Directrices para los contenidos (G200672390): contenidos no permitidos, palabras y afirmaciones prohibidas.
- Directrices sobre metadatos de los libros (G201097560): reglas sobre título, subtítulo, autor, descripción y palabras clave (nada de promesas, marcas, repeticiones, texto engañoso).
- Descripción del libro (G201189630) y su formateo (GC4VASCGNQP6LQ7L): contenido y HTML permitido en el campo Description.
- Mejorar la visibilidad con las palabras clave (G201298500): uso correcto de las 7 palabras clave.
- Destinatarios principales y edad de lectura (G201506310): adult only y edad mínima de lectura.
- Categorías KDP (G200652170): límite de 3 categorías desde el selector.
- Idiomas soportados de los libros (G200673300) e Idioma y dirección de lectura de la página (GQSHRFWZ5CEY7XAC): idioma del libro y metadatos de idioma.
- Precios y royalty (G202181110); eBook Royalties (G200644210) y Royalty para libros impresos (G201834330): precio y royalty estimada.
- Formatos soportados para los eBook (G200634390): formato de archivo de la versión Kindle.
- Accesibilidad para los eBook (GBPE3QVZ2J3HLQ4B) y Directrices para los contenidos A+ (G4WB7VPPEAREHAAD) solo si el libro prevé imágenes, audiolibro o Contenido A+.

Nota: las rutas exactas de las categorías y los límites (ej. longitud de los campos) pueden cambiar con el tiempo; verifícalos en el selector y en las páginas de ayuda al momento de la entrega y anota la fecha de los controles.

## Cómo quiere el resultado

- Descripción lista para pegar en el campo Description, en HTML con solo las etiquetas permitidas y equilibradas.
- Exactamente 3 categorías por versión, elegidas desde el selector KDP.
- Para cada versión: adult only y edad mínima de lectura siempre presentes.
- Prueba de la verificación final: una línea por cada fuente KDP comprobada, con resultado (respetado / corregido / no verificable).
- Reporte breve con resultado, archivos actualizados, eventuales sustituciones de categorías y bloqueos.

## Cómo comprobar

1. Verifica el equilibrio de las etiquetas con un parser HTML o un conteo de aperturas/cierres; no confíes en el aspecto visual.
2. Greppa la descripción por etiquetas fuera de lista (`<div`, `<a`, `<br`, `<h`, `<table`, `<span`) y elimínalas.
3. Comprueba que cada versión tenga 3 categorías, adult only y edad mínima.
4. Busca en el texto las palabras prohibidas (`free`, `best`, `gratis`, todo en mayúsculas) y corrige.
5. Gate final guiado por la guía KDP, campo por campo:
   - Título y subtítulo: coherentes con el contenido, sin claims ni palabras prohibidas, sin repeticiones superfluas (directrices de metadatos).
   - Descripción: HTML permitido, sin afirmaciones engañosas ni promesas, adecuada a la edad declarada.
   - 7 palabras clave: distintas, sin marcas, sin repetir el título, sin términos genéricos vacíos.
   - 3 categorías: presentes en el selector del marketplace y adecuadas al público declarado.
   - Adult only y edad mínima: presentes y coherentes con el contenido para ambas versiones.
   - Idioma: correcto y coherente entre el libro y los metadatos.
   - Precio y royalty: coherentes con las reglas del marketplace elegido.
   - Tipo de contenido: permitido por KDP (nada de revistas, periódicos, calendarios o encuadernación espiral).
6. Anota en el reporte cada punto no verificable y por qué, indicando qué se necesita para verificarlo.
7. Confirma que el borrador esté guardado en `kdp_metadata` y en el archivo de trabajo, sin ninguna publicación.