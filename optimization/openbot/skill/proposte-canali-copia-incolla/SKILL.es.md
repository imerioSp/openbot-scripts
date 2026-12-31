---
name: Propuestas de canales copia-pega
description: Presenta instrucciones o modificaciones para los canales como bloques de texto listos para copiar y pegar en chat, uno por canal, sin pasos intermedios ni solicitud de confirmación. Usa cada vez que propones títulos, instrucciones o miembros de canales al usuario.
---

## Procedimiento

1. **Prepara todas las propuestas en un único giro.** Antes de responder, completa la elaboración completa (texto, títulos, miembros): las propuestas deben ser definitivas, no borradores.
2. **Formato: un bloque de texto por canal.** Para cada canal, un bloque de código `text` encuadrado por secciones `##` con el nombre del canal (e id/short id si conocido), listo para copiar y pegar en chat. Un solo mensaje con todos los canales.
3. **Estructura interna de cada instrucción** (sustitución completa): `Propósito:`, luego secciones `Estado`/`Pipeline` (solo si necesario), `Roles` (uno por línea, «Nombre: tarea»), `Vínculos` (gastos 0€ sin ok explícito, deploy/merge solo con ok y CI verde, secretos), `Output` (deliverable, estado, próxima acción).
4. **Títulos:** si cambia el título, propónlo en el bloque o junto a la sección del canal, como texto listo, no como explicación.
5. **Ningún paso intermedio:** no preguntes «procedo?» ni presentes opciones A/B/C para el formato; entregar los bloques ya es la acción.
6. **Ninguna confirmación ni agradecimiento:** después de que el usuario pegue, aplica las modificaciones y reporta solo el resultado (qué aplicó, verificado).
7. **Evita referencias meta:** dentro de los bloques nada sobre cómo se escribieron las instrucciones o referencias a conversaciones previas; los bloques deben ser autónomos y legibles por cualquiera que los pegue en el canal.

## Fallos comunes

- Nunca agrupues más de un canal en un único bloque: si están unidos, el pegado terminará en el canal equivocado.
- Nunca marques los bloques como «propuesta» o «para confirmar»: el usuario pega directamente; un texto ambiguo crea un giro adicional.
- No publiques los bloques si falta siquiera un canal solicitado: el giro debe cubrir todas las modificaciones en una sola vez, de lo contrario se necesitan giros de completamiento.
- Si un límite de plataforma bloquea la aplicación (ej. cola o límite de mensajes), signalúlo en una línea después de los bloques, sin interrumpir la entrega.

## Resultado esperado

Un solo mensaje con: sección `##` para cada canal, un bloque `text` copiable para cada uno, todas las modificaciones (instrucciones, títulos, miembros) cubiertas. Verificación final: cada bloque es autónomo, sustitución completa, sin secretos ni datos personales, y el conteo de canales coincide con el solicitado.