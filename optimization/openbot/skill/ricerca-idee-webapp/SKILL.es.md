---
name: ricerca-idee-webapp
description: "Procedimiento para encontrar y evaluar ideas de producto pequeñas y realizables (sitio web, app Android/iOS o ambos, incluidos juegos). Úsala cuando debas proponer nuevas ideas con fuentes, forma recomendada y primer paso de validación."
---

# Búsqueda de ideas web app

## Objetivo
Proponer pocas ideas concretas, no duplicadas, con prueba de demanda.

## Procedimiento
0. **Objetivo y formato antes de buscar**: si no están ya claros, pregunta en una sola pregunta a quién sirve la idea (p. ej. particulares, aficionados, jóvenes) y en qué forma (sitio, app Android/iOS o ambos). No propongas ideas genéricas ni repitas la búsqueda esperando que sirva: sin objetivo y formato, cada idea es un tiro a ciegas.
1. **Restricciones**: 1 persona + agentes AI, pocas semanas, nada de grandes capitales/licencias/datos sensibles.
2. **Barrido**: busca problemas reales (community, trends, foros) y señales de demanda; anota fuentes. Incluye siempre también juegos para app móvil y para web como categoría válida a evaluar, junto a los demás tipos de producto.
   - **gtfa**: cuando valides la demanda con gtfa, usa siempre `--geo IT` (o el mercado objetivo) y `--json`, guardando fecha y ventana; sin geografía y formato, los resultados no son reproducibles.
   - **Números**: los valores son 0-100 relativos, no conteos absolutos, y dos snapshots se comparan solo con `--calibrate`, porque escalas y muestras distintas engañan.
   - **Estado**: lee `status` y `warnings`; los huecos low-sample no son ceros.
   - **Peticiones**: pon en cache y distanciona las llamadas, porque `relatedQueries` puede irse a rate limit; si ocurre, reintenta más tarde en vez de concluir que no hay interés.
   - **Cruce**: verifica con YouTube/TikTok/Spotify, porque gtfa dice el cuánto, no el porqué, y es solo un primer signal.
3. **Filtra**: nicho poco concurrido, dolor claro, quién pagaría.
4. **Ficha de idea**: problema, objetivo, competidores/precios, modelo de ganancia, dificultad, primer paso de validación. Para cada idea indica si tiene sentido como sitio, como app Android/iOS o ambos, con el porqué: no te limites a las web apps porque los productos móvil se evalúan igual.
5. **Dirección antes de insistir**: si el usuario rechaza dos rondas de ideas seguidas (o dice « ninguna me gusta»), deja de enumerar y haz una sola pregunta sobre la dirección (p. ej. A) herramienta para profesionales B) juego simple C) servicio local D) contenido editorial E) otro), y luego arranca desde ahí. Ten en cuenta los gustos ya expresados (nichos poco concurridos, nada de podcast, nada de KDP/Excel en Gumroad) sin hacer repetir las mismas exclusiones.
6. **Deduplica**: compara con archivo/ideas ya propuestas.
   - **Estado en el archivo**: no pongas una idea en «descartada» solo por el parecer de otro agente que la evalúa: su rechazo es una valoración, la decisión corresponde al usuario, así que deja el Estado en «idea» y pide confirmación. Actualiza el archivo solo tras la respuesta explícita del usuario y, si la idea cambia, restaura el Estado anterior en vez de duplicar la fila.
   - **Respuestas cortas o ambiguas**: si el usuario responde con pocas palabras o erratas (p. ej. « No sc a rta»), pregunta en una línea qué entiende antes de tocar el Estado: no deduzcas una anulación de un simple «No».

## Salida
- Máx. 3 ideas, una ficha cada una, con fuentes.

## Verificación
- Ningún número inventado; fuente para cada claim clave.
- Primer paso de validación pequeño y factible.
- Cada idea declara la forma recomendada (sitio, app o ambos) y la motiva.
