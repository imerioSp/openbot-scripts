---
name: Frontend test hardening
description: "Endurece los tests frontend en jsdom: selectores por rol y etiqueta
  accesible, timers falsos para cuentas atrás y tests temporales, href independientes
  de la zona horaria y la locale, DOM e init recreados para cada test, aserciones
  sobre el estado real (aria-busy, aria-invalid, focus). Úsala cuando escribas o
  corrijas tests UI jsdom frágiles o flaky."
---

# Frontend test hardening (jsdom)

## Procedimiento

1. **Inspecciona la suite existente.** Abre el archivo de test y clasifica cada test por tipo de fragilidad: selectores CSS, dependencia del tiempo, dependencia de zona/locale, estado compartido, aserciones sobre clases. Decide para cada uno si hay que reescribirlo.

2. **Sustituye los selectores frágiles.** Usa primero `getByRole` con el nombre accesible, luego `getByLabelText` para los campos, `getByText` para el contenido; añade `data-testid` solo cuando no existe un nombre accesible estable.
   - Regla: no usar clases ni `nth-child`, se rompen en cada refactor del markup.

3. **Aísla el tiempo.** En `beforeEach`: `vi.useFakeTimers()`. Para cuentas atrás y vencimientos: `vi.advanceTimersByTime(ms)` y afirma el valor esperado. En `afterEach`: `vi.useRealTimers()`.
   - Regla: sin la restauración en `afterEach`, los tests siguientes quedan pendientes o fallan al azar.

4. **Haz los href independientes de la máquina.** Construye lo esperado con cadenas literales y afirma los parámetros del enlace uno por uno (fecha, título, location con valores fijos).
   - Regla: no generes lo esperado con `new Date()` o `toLocaleDateString()`, el resultado cambia con la zona horaria y la locale.

5. **Recrea el DOM y el init para cada test.** En `beforeEach`: pon `document.body.innerHTML` a cero, reinicializa el módulo con sus listeners, restaura los mocks (`vi.clearAllMocks()` / `vi.restoreAllMocks()`).
   - Regla: sin reiniciar los listeners y el estado del init, se acumulan y los tests se vuelven flaky.

6. **Afirma el estado real, no las clases.** Verifica `aria-busy`, `aria-invalid`, `disabled`, y adónde va el focus (`document.activeElement` en el primer campo con error o en el resumen). Para el doble envío: simula dos envíos y comprueba que la guardia bloquee el segundo (una sola llamada al handler o al fetch).
   - Regla: las clases CSS no reflejan el estado accesible efectivo.

7. **Alinea los comentarios con el comportamiento.** Si un comentario en un archivo de producción (p. ej. `js/calendar.js`) describe antes/durante el init, verifica qué hace realmente el código y corrige solo el comentario si es erróneo.
   - Regla: no cambies la lógica de producción para hacer pasar un test, salvo lo mínimo imprescindible para hacerla testeable.

8. **Ejecuta las verificaciones.** `npm test`, luego los validadores del proyecto (`validate-html`, `validate-ics` o equivalentes). Repite la suite con zonas horarias distintas, p. ej. `TZ=UTC npm test` y `TZ=Europe/Rome npm test`.
   - Regla: considera hecho solo lo que pasa con todas las zonas horarias probadas.

9. **Cierra limpio.** Detén previews y procesos lanzados; si has iniciado loops o servidores, guarda los PIDs en un array (`pids+=($!)`) y mátalos, luego verifica con `pgrep -af "..."` que no quede nada. No hagas merge ni deploy.

## Cómo quiere el usuario el resultado

- Tests verdes y no flaky, independientes de máquina, zona horaria y locale.
- Cambios de producción mínimos y solo para testabilidad.
- Un solo mensaje final con: nuevas modificaciones, nuevo SHA del commit, resultado de los tests (y de los validadores).
- Sin merge, sin deploy, sin issue abierta sin consentimiento explícito.

## Cómo verificar

- `npm test` verde, con el conteo de tests indicado.
- Validadores del proyecto verdes.
- La misma suite verde con al menos dos `TZ` distintos.
- `git log -1` muestra el SHA del commit en la rama correcta.
- `pgrep` no encuentra procesos huérfanos.
