---
name: Diagnóstico del bloqueo de la base de datos de OpenCode
description: Diagnostica un turno de OpenCode fallido con error de guardado o de
  bloqueo en la base SQLite local, distinguiendo la concurrencia en escritura de
  un error de modelo. Úsala cuando varios agentes en paralelo producen turnos
  perdidos, bloqueos o cierres anómalos.
---

# Diagnóstico del bloqueo de la base de datos de OpenCode

## Procedimiento

1. **Reconoce el síntoma**: turno no guardado en el almacenamiento de OpenCode o mensaje de base de datos bloqueada. Regla: trátalo como concurrencia SQLite, no como error de modelo, porque el turno se ejecutó y solo la escritura falló; no lo reintentes con otro modelo.
2. **Identifica la base**: `/data/.local/share/opencode/opencode.db`. Regla: no toques `/data/.config/OpenBot/openbot.db`, que contiene los consumos de los agentes y debe abrirse solo en solo lectura (`mode=ro`).
3. **Inspecciona los logs y el tamaño**: comprueba el tamaño del archivo (`ls -lh`, `du -h`), busca las ocurrencias de bloqueo en el log de OpenCode y cuéntalas por franja horaria. Regla: correlaciona los picos con rutinas o loops en ejecución, porque el bloqueo dura más con turnos largos y paralelos.
4. **No lances `opencode stats`** sobre esta base: es lento y mantiene el servidor ocupado.
5. **Mapea la concurrencia**: agentes activos, rutinas en paralelo, servidores MCP cargados por agente. Regla: cada MCP añade filas escritas en el `kv` en cada turno.
6. **Reduce las escrituras paralelas** en orden de impacto:
   - mueve las rutinas pesadas a threads (`runIn: "thread"`) para que cada run arranque desde un contexto corto;
   - pon en pausa o elimina los loops que fallan continuamente, sobre todo los que requieren una acción humana;
   - corta los MCP no usados por agente, dejando solo los que usa el trabajo;
   - baja el número de agentes ejecutados en paralelo.
7. **Para una base detenida o demasiado grande**: detén el servidor OpenCode, ejecuta `VACUUM` (y una posible limpieza de la caché de esquemas MCP), luego reinicia. Regla: hazlo con el servidor detenido, si no el bloqueo empeora; comprueba también el espacio libre en disco.
8. **Evalúa los fixes estructurales**: retry con backoff exponencial en los timeouts de bloqueo, sharding por sesión o por árbol de sesiones, actualización de OpenCode. Regla: la versión instalada puede no reintentar los bloqueos, así que verifica la versión y considera la actualización.
9. **Si lo bloqueado es el turno de otro agente**: no repitas la misma petición; lee los pasos y las evidencias ya producidas, completa el resto y pide solo la parte que falta.
10. **Verifica tras los cambios**: vuelve a revisar el log para nuevas ocurrencias de bloqueo, compara los turnos fallidos y mide los tokens por llamada de los agentes pesados.

## Formato del resultado

- Mensaje breve en italiano (máximo diez líneas): causa (bloqueo SQLite), qué se ha aplicado ya, qué queda por hacer.
- Tabla para los agentes anómalos: agente | tokens por llamada | causa | acción.
- Distingue siempre el error de modelo del error de almacenamiento y no atribuyas los bloqueos a los prompts.
- Para gastos, envíos, accesos o acciones irreversibles, prepara la propuesta y pide confirmación.

## Verificación

- Ninguna nueva ocurrencia de bloqueo en el log tras los cambios.
- Menos turnos fallidos y menos tokens por llamada en los agentes pesados.
- `opencode.db` estable en tamaño y `openbot.db` intacto, nunca modificado.
