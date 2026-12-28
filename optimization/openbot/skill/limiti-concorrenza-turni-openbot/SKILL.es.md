---
name: Límites de concurrencia de turnos OpenBot
description: "Mitiga los errores «database is locked» de OpenBot reduciendo los
  turnos paralelos en openbot-host-turn-limits-v1.json, con backup y verificación.
  Úsala cuando varios agentes giran a la vez y los logs muestran locks o turnos
  perdidos : busy_timeout no se puede subir, el límite de concurrencia es la
  solución."
---

## Procedimiento

1. **Mide el síntoma.** Busca «database is locked» en los logs del host y cuenta los agentes activos en paralelo: te sirven para justificar el valor elegido y para la comparación tras la modificación.
2. **Comprueba primero el espacio en disco.** Si está casi agotado, señálalo de inmediato: agrava los locks y puede ser la causa real.
3. **No parchees el runtime para subir busy_timeout.** Es una constante fija (100 ms en el runtime OpenCode), sin variable ni ajuste, así que la modificación se pierde en cada actualización. No toques el binario.
4. **Pide el ok antes de modificar la instalación** y explica en una línea qué harás. Sin ok, detente en el diagnóstico.
5. **Lee la configuración.** Abre `openbot-host-turn-limits-v1.json` en la configuración del host de OpenBot y anota los valores actuales de los turnos paralelos (globales y por agente).
6. **Haz ya un backup:** `cp openbot-host-turn-limits-v1.json openbot-host-turn-limits-v1.json.bak`. Sirve para restaurar si el servicio no arranca más.
7. **Fija los límites:** como máximo 6 turnos en paralelo en el servidor y 2 por agente. Motivo: con muchos agentes simultáneos los picos generan cientos de locks; 6 los corta sin detener las rutinas, que como mucho esperan en cola. Si el número de agentes o la carga cambia, adapta los valores manteniendo una relación de aproximadamente 3:1 entre el límite del servidor y el límite por agente.
8. **Valida el archivo antes de aplicarlo:** `jq . openbot-host-turn-limits-v1.json > /dev/null`. Un JSON roto impide el arranque.
9. **Reinicia o recarga OpenBot** si la configuración se lee al arranque, y luego verifica que los procesos estén activos con `pgrep`/`ps`.
10. **Revisa los logs tras la modificación:** no deben aparecer nuevos errores «database is locked».
11. **Vuelve a revisar tras 24 horas.** Si los locks vuelven, propone un parche del runtime o una actualización upstream con retry sobre el lock; no subas busy_timeout a mano.
12. **Reinicio automático cuando hay inactividad (si se pide aparte):** verifica `scripts/watch-idle-update.sh`; debe esperar dos comprobaciones consecutivas con cero turnos, actualizar vía HomeCloud y apagarse tras 24 horas o si no hay nada que instalar. Es una intervención separada de los límites de concurrencia: no los confundas.

## Cómo quiere el resultado

Responde en italiano, breve. Para cada punto indica el estado (hecho o bloqueado) y qué necesita el usuario. Si has cambiado un archivo, escribe nombre, valores antes → después y dónde está el backup. Si una intervención requiere pagos o es irreversible, detente y pregunta. No pegues claves, tokens ni secretos en la respuesta.

## Verificación

- `jq . openbot-host-turn-limits-v1.json` termina sin errores.
- Los procesos de OpenBot están activos.
- Ningún nuevo «database is locked» en los logs inmediatamente tras la modificación y tras 24 horas.
- El backup está presente y es restaurable.
- Si se pidió, el watcher de inactividad está activo y confirmado en el log.