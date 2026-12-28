---
name: Mitigar locks SQLite de OpenCode
description: Mitiga los errores «database is locked» de OpenCode limitando la concurrencia de los turnos en vez de modificar el binario. Úsala cuando el log muestra locks SQLite recurrentes con varios agentes en paralelo.
---

# Mitigar locks SQLite de OpenCode

## Procedimiento

1. **Mide antes de actuar.** Cuenta los errores `database is locked` en el log (`/data/.local/share/opencode/log/opencode.log`) y comprueba el espacio en disco con `df -h /data`: si el disco está casi lleno, libera espacio antes que cualquier otra cosa, porque un disco lleno genera locks incluso con poca concurrencia.
2. **Verifica el busy_timeout.** Busca en el runtime con `grep "OPENCODE_DB_BUSY_TIMEOUT_MS" app.asar` (o en la ruta equivalente de la instalación).
3. **No parches el binario** si el timeout es una constante compilada (100 ms): el parche se pierde en cada actualización y no es una solución duradera.
4. **Haz un backup** de la configuración antes de modificarla: copia `/data/.config/OpenBot/openbot-host-turn-limits-v1.json` en un archivo `.bak`.
5. **Limita la concurrencia** en el JSON, manteniendo `limitPolicy` en `wait` así las peticiones excedentes siguen en cola en vez de fallar:
   ```json
   {"version":1,"turnLimit":6,"agentTaskLimit":2}
   ```
   `turnLimit` recorta los picos de turnos simultáneos; `agentTaskLimit` evita que un solo agente monopolice los slots. Si el número de agentes o la carga cambian, adapta los valores manteniendo una relación de aproximadamente 3:1 entre el límite del servidor y el límite por agente.
   Valida el archivo antes de aplicarlo con `jq . <file> > /dev/null`: un JSON roto impide el arranque.
6. **Verifica que OpenBot esté activo** y haya leído la nueva configuración (procesos en ejecución, JSON válido).
7. **Vuelve a contar los errores** en el log tras la modificación y compáralos con el conteo inicial. Una ventana de observación corta no basta: comprueba de nuevo tras al menos 24 horas antes de declarar el problema resuelto.

## Reglas

- No modifiques el binario para cambiar el timeout: la modificación no sobrevive a las actualizaciones.
- No edites la configuración sin backup.
- Prefiere reducir la concurrencia antes que tocar la base de datos.
- El reinicio/actualización automática cuando OpenBot está inactivo (`scripts/watch-idle-update.sh`) es una intervención separada: verifícala solo si se pide, no la confundas con la mitigación de locks.
- Si los errores continúan tras la mitigación, vuelve a comprobar disco y número de agentes en paralelo antes de bajar más los límites.

## Resultado esperado

Un informe breve en italiano: configuración aplicada (valores de `turnLimit` y `agentTaskLimit`), conteo de errores antes y después, estado de los procesos, y el aviso de que la verificación debe repetirse en las 24 horas siguientes. Si el timeout no es modificable, dilo explícitamente en vez de intentar un parche.