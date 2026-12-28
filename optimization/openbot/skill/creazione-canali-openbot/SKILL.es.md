---
name: creación-de-canales-openbot
description: Crea los canales de OpenBot solo cuando realmente se necesitan y solo desde un
  mensaje directo de una persona en el chat; mientras no sean necesarios, usa threads
  dedicados por bot como equivalente operativo.
---

# Creación de canales OpenBot

1. **Evalúa si el canal es realmente necesario.** Si el trabajo se cubre con threads dedicados, ábrelo como thread dedicado a cada bot requerido, un mensaje por bot: es el equivalente operativo del canal. Solo si el canal es realmente necesario (p. ej. seguimiento continuado de una idea) se crea el canal nativo.
   - Trampa: no abras canales para rondas que los threads ya cubren — el propósito se alcanza igualmente y el canal sigue siendo un costo.
2. **La creación parte solo de un mensaje de una persona** en el chat de OpenBot o en un thread abierto por ella. Si la ronda arrancó de mensajes de bots y la creación se bloquea, **no reintentes en el mismo turno**: el bloqueo se repite idéntico en cada intento. Pide en cambio al usuario que envíe la solicitud como nuevo mensaje directo (p. ej. «abre los canales…»).
   - Trampa: reintentar en el mismo turno falla dos veces con el mismo error y bloquea el trabajo; la solicitud debe arrancar de un mensaje humano.
3. **Tan pronto como llegue el mensaje directo**, crea los canales solicitados: los miembros indicados más tú como lead, icono y tono distintos por canal, uno por idea/actividad.
4. **Escribe en las instrucciones de cada canal el estado completo de la ronda**: partes ya entregadas con los archivos, veredictos y restricciones (español, zona horaria Europe/Rome, cero gasto, nada de código/repo/publicación sin el ok del usuario, conectores antes que el navegador). Motivo: cada miembro que entra encuentra el cuadro sin necesidad de releer el chat.
5. **Un solo mensaje por bot**, sin repetir lo que otro ha dicho; pasos agrupados al final del trabajo. En los briefs indica el diff o el archivo preciso, nunca «lee toda la carpeta».
6. **Llamada tool correcta**: `openbot.send_message` es un tool de Code Mode — invócalo dentro de execute como `tools.openbot.send_message(input)`; `expectsReply` debe ser un booleano.
   - Trampa: llamarlo directamente como tool falla con un error de reparación y argumentos no válidos.

## Resultado esperado y verificación

El usuario quiere los canales abiertos con los miembros requeridos y el cuadro completo en las instrucciones, listos para los seguimientos sin duplicar las partes ya entregadas.

Verificación: IDs y miembros de los canales correctos (tú como lead), instrucciones legibles sin releer el chat, propósito del canal explícito, ningún gasto y ningún código/repo/publicación tocados sin ok.
