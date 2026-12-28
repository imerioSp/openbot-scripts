---
name: "Acceptance Check"
description: "Prueba una aplicación web en vivo con una lista de aceptación en un navegador real y devuelve PASS, FAIL o BLOCKED con capturas de pantalla y pasos de reproducción. Úsalo antes de un lanzamiento, después de un despliegue, o para una prueba de humo programada de un sitio guardado."
---

# Acceptance Check

## Cuándo usarlo

- Antes de un lanzamiento o después de un despliegue, para decidir si un cambio se puede publicar.
- Para una prueba de humo periódica de una dirección de sitio guardada.
- No para revisión de código ni trabajo de causa raíz. Usa Change Review o Bug Triage para eso.

## Entradas

1. **Dirección del sitio.** Del usuario, de la pull request, del mensaje de despliegue, o del objetivo guardado.
2. **Lista de aceptación.** Del usuario, de la issue o de la pull request (léela con `gh` o un plugin instalado
   como Linear), o de un documento de alcance. Si no hay ninguna, escribe de 3 a 8 elementos a partir del cambio
   declarado: primero la ruta principal, luego un caso borde, un estado de error y un elemento que no debe haber
   cambiado. Pide al usuario que confirme la lista una vez con `ask_user`.
3. **Cuenta de prueba.** Usa la cuenta de prueba que da el usuario. Nunca uses una cuenta real de cliente. Si un
   paso necesita un código de verificación, pídeselo al usuario. Léelo de una pestaña de bandeja de entrada
   iniciada sesión solo cuando el usuario dijo que puedes.

Para una rutina, lee el objetivo guardado de la tabla de datos compartida `qa_targets` (dirección del sitio,
lista de aceptación, nombre de la cuenta de prueba, último resultado). Crea la tabla en el primer guardado. Nunca
guardes contraseñas en ella.

## Pasos

1. Llama a `openbot_browser.list_tabs`. Abre una pestaña nueva para la prueba. No reutilices una pestaña con una
   sesión real.
2. Carga la dirección. Registra la dirección final tras redirecciones, el título de la página y la hora.
3. Para cada elemento de la lista, actúa como un usuario: haz clic, escribe, envía. No llames a scripts de la
   página para saltarte pasos.
4. Tras cada elemento, toma una captura de pantalla que muestre el resultado. Nómbrala
   `<item number>-<short name>.png`.
5. Marca el elemento PASS, FAIL o BLOCKED (ver la rúbrica). Escribe una línea de evidencia: el texto visible, el
   valor, o el error mostrado.
6. Para cada FAIL, escribe pasos de reproducción numerados desde una pestaña nueva, el resultado esperado, el
   resultado real, y cualquier error de consola o petición fallida que muestre el navegador. Reintenta el
   elemento una vez para separar un fallo real de una carga lenta. Reporta un resultado que cambia entre intentos
   como FLAKY dentro de la línea FAIL.
7. Calcula el veredicto. Guarda el resultado y la hora en `qa_targets` para un objetivo guardado.

## Comprobación de carga (solo cuando la lista lo pide)

Si el objetivo tiene un endpoint de API y la lista incluye latencia o rendimiento, ejecuta un smoke k6 corto (0 a
10 usuarios virtuales, 30 segundos) contra él, nunca contra tráfico de producción al que no tengas permiso de
atacar. Reporta la latencia p95, la tasa de errores y las peticiones por segundo junto al elemento, con el umbral
de la lista (por defecto p95 bajo 500 ms).

## Rúbrica

- **PASS:** el elemento hizo lo que dice la lista, y la captura de pantalla lo muestra.
- **FAIL:** el elemento se ejecutó y el resultado es incorrecto, falta, o muestra un error.
- **BLOCKED:** no pudiste ejecutar el elemento: muro de inicio de sesión, código faltante, datos faltantes, sitio
  caído. Nombra el bloqueo.
- **Veredicto:** FAIL si algún elemento falló. Si no, BLOCKED si algún elemento fue bloqueado. Si no, PASS.
- Un elemento que no ejecutaste nunca es PASS.

## Salida

```
<VERDICT> — <site address> — <date and time>

| # | Item | Result | Evidence |
| 1 | Sign in with the test account | PASS | Dashboard shows "Welcome, Test" |
| 2 | Export CSV | FAIL | Button shows a spinner for 60 s, no file |

Failures
2. Export CSV
   Steps: 1. Sign in. 2. Open Reports. 3. Click Export.
   Expected: a CSV downloads.
   Actual: the spinner does not stop; console shows a 500 on the export request.

Not tested: <items and why>
```

Adjunta las capturas de pantalla con `attach_files_to_response`.

## Aprobaciones y condiciones de parada

- No compres, envíes, borres, invites a personas reales, ni cambies ajustes que afecten a otros usuarios. Si un
  elemento de la lista necesita uno de estos, márcalo BLOCKED y pregunta.
- No abras issues, no comentes pull requests, no fusiones ni despliegues sin el sí del usuario.
- Para y reporta BLOCKED cuando el sitio pide un método de pago real o los datos de una persona real.

## Ejecuciones de rutina

1. Lee `qa_targets`. Si no hay objetivo y no has preguntado antes, envía un mensaje corto que pida una dirección
   de sitio y una lista de aceptación, y guarda que preguntaste. Si ya preguntaste antes, llama a
   `routine_no_update`.
2. Ejecuta solo los elementos de smoke (los primeros 3 a 5 elementos).
3. Si todos los elementos pasan y el último resultado guardado también fue PASS, llama a `routine_no_update` y no
   envíes nada.
4. Si no, envía la salida de arriba. Un cambio de FAIL a PASS merece una línea corta.

## Fallos comunes

- Marcar un elemento como pasado porque la página cargó. El resultado de la acción debe ser visible.
- Probar en una pestaña que contiene una cuenta real con sesión iniciada.
- Una sola captura larga para toda la ejecución. Toma una por elemento.
- Pasos de reproducción que empiezan a mitad de un flujo. Empieza desde una pestaña nueva.
- Reportar una carga lenta como un bug sin un reintento.