---
name: Report canciones Google Trends
description: "Genera el informe diario de las 4 canciones más buscadas en Italia, Alemania, Francia, Inglaterra y República Checa: usa el fork gtfa-fork como primer signal para los números normalizados, Google Trends vía navegador como fallback, integra fuentes verificables, traducción, motivación y pistas ItPhonk/spim/Traducciones. Úsalo cuando el usuario pide el informe trend canciones."
---

## Procedimiento

Regla fija: si el usuario vuelve a pegar la procedimiento del informe, no la reescribas ni le pidas confirmaciones; ejecútala, aplica de inmediato toda regla nueva o distinta y actualiza la rutina, porque la procedimiento guardada es la fuente operativa.

### 1. Primer signal: CLI gtfa (nuestro fork)
- Usa nuestro fork `gtfa-fork` (o `node /data/OpenBot/Shared/gtfa-fork/dist/cli.js`), no `npx google-trends-for-agent`. Es el primer signal para los números normalizados.
- Usa SIEMPRE `--geo` del mercado objetivo (IT, DE, FR, GB, CZ) y `--json`; guarda la salida con fecha y ventana temporal.
- Comandos: `ask` para el momentum de un término; `compare` para 2-5 términos de escala similar; `snapshot` para curva completa y consultas correlacionadas; `now` para el trending en tiempo real. Para más términos en una petición usa `batch "término 1" "término 2" --format tsv`.
- Ejecuta una consulta por pareja país/canción con el geo correspondiente (IT, DE, FR, GB, CZ), limitándote a 5 parejas.
- Los números son 0-100 RELATIVOS, no conteos absolutos: no compares snapshots distintos sin `--calibrate`.
- Lee siempre `status` (ok/partial) y `warnings`: los huecos low-sample no son ceros.
- `relatedQueries` puede irse a rate limit: reintenta más tarde, no lo interpretes como falta de interés.
- La cache en disco está activa con caducidad por ventana: usa `--fresh` solo para datos actualizados, `--no-cache` para una prueba. No martillees Google Trends; con 429 espera y reintenta (el fork respeta Retry-After), no leas el vacío como ausencia de trend.
- Usa gtfa como primer signal, nunca como verdad absoluta: escala relativa y muestras bajas engañan.

### 1bis. Fallback: Google Trends vía navegador
- Si gtfa no está disponible o falla, prueba UNA sola vez el navegador: abre una pestaña limpia en `openbot_browser` en `https://trends.google.com/trends/explore?geo=IT&time=now%207-d`, luego geo=DE, FR, GB, CZ.
- Si la página muestra 429 o 401/reCAPTCHA en los datos de las series, no insistas ni repitas el intento; pasa al punto 3 y declara que los números de Trends no están verificados hoy.

### 2. Lectura de datos vía navegador (si Trends responde)
- Usa `evaluate()` en `openbot_browser.run_script`, no curl ni Python.
- GET `https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req=<JSON>` con `comparisonItem=[{keyword:<canción>,geo:<geo>,time:'now 7-d'}]`, `category:0`, `property:''`.
- Del widget `TIMESERIES` toma `token` y `request`.
- GET `https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req=<request con resolution:'DAY'>&token=<token>`.
- Lee `timelineData[].value[0]` como interés normalizado 0-100 y explica siempre que no es un conteo absoluto, porque es una escala relativa de popularidad.
- Límite: máximo 5 parejas país/canción, con 2 segundos de pausa entre llamadas, porque superar el límite causa el bloqueo.

### 3. Fuentes de apoyo verificables
- Busca siempre fuentes públicas actualizadas: ytop.lt, ppc.land, recotop.com, YouTube Charts y Tavily para la búsqueda web.
- Cruza siempre con YouTube/TikTok/Spotify para entender el porqué: gtfa solo da el cuánto.
- Cita link y fecha de lectura para cada dato.
- No inventes números, porcentajes ni clasificaciones.
- Si faltan los números normalizados tanto de gtfa como del navegador, escribe número de búsquedas no verificable hoy en vez de una cifra, porque una cifra sin respaldo sería inventada.

### 4. Salida en el chat, en italiano para el usuario
- Escribe una frase de síntesis.
- Tabla de 4 filas: canción | país | interés o variación % | por qué | traducción IT.
- Las filas deben venir de los 5 países pedidos (Italia, Alemania, Francia, Inglaterra, República Checa); si un país no tiene un tema verificado, exclúyelo en vez de forzar un dato, porque la tabla debe seguir siendo verificable.
- Gráfico de barras en bloque `chart` solo si los números están verificados vía gtfa o navegador; si no, omítelo, porque un gráfico con datos no verificados es engañoso.
- El gráfico de barras debe tener exactamente las mismas filas que la tabla: mismas canciones, mismos países y mismo orden; no añadas barras para datos fuera de la tabla, porque un gráfico distinto de la tabla parece un dato extra y confunde.
- Añade una fila por canal con pista concreta: ItPhonk, spim, Traducciones.
- Cierra con las fuentes, links y fecha de lectura.

### 5. Límites
- No crees música, no publiques, no escribas a otros agentes.
- No actualices la Page de trends: escribe solo aquí en el chat, porque el informe debe entregarse al usuario.

### 6. Ningún dato verificado
- Si ni gtfa ni el navegador dan números y no hay fuentes verificadas, reporta ningún dato verificado hoy y ya está, porque no existen bases para un informe.

## Verificación del resultado
- Comprueba que haya exactamente 4 filas, cada una con traducción IT y motivación respaldada por una fuente con link y fecha.
- Comprueba que la columna de interés sea un valor normalizado 0-100 verificado vía gtfa o navegador, nunca un volumen absoluto, y diga no verificable solo si ambas fuentes están sin datos.
- Comprueba que el gráfico respete los criterios del punto 4.
- Comprueba que las comparaciones usen `gtfa compare`, que se hayan leído `status` y `warnings` y que no se hayan comparado snapshots sin `--calibrate`.
- Comprueba que las pistas ItPhonk/spim/Traducciones estén presentes y que no se haya creado ni publicado música ni escrito a otros agentes.
- Ejecuta el informe cada día.
