---
name: riepilogo-consumi-token
description: Prepara el resumen diario de los consumos de tokens y de los costes estimados por bot y por modelo, con comparación al día anterior, y lo publica en el chat y en Telegram. Úsalo cuando se pida el resumen de consumos del día (00:00-24:00 Europe/Rome).
---

# Resumen de consumos de tokens

## Procedimiento
1. **Pide los datos a OptimizerBot con un solo mensaje.** Pide los consumos del día 00:00-24:00 Europe/Rome usando el tool de envío de mensajes con `expectsReply: true`, y pregunta de un tirón : tokens por bot y por modelo, costes estimados del día, totales de ayer para la comparación. Un solo mensaje, porque cada cadena entre bots consume tokens y hace el resumen menos legible.
2. **Espera la respuesta.** No envíes recordatorios ni mensajes de confirmación o agradecimiento : los datos vuelven como respuesta del bot.
3. **Decide si hay datos.** Si la respuesta está vacía o no contiene consumos, publica en el chat una sola línea que lo dice y para aquí, sin enviar nada en Telegram.
4. **Publica el resumen en el chat, en italiano.** Incluye : tokens por bot y por modelo, total de tokens (input/output), coste estimado en USD y EUR, comparación con el día anterior (variación porcentual). Pon los bots en tabla y los totales en filas destacadas.
5. **Explicita los costes.** Indica qué bots/modelos son de pago y con qué coste ; precisa que los modelos gratuitos valen $0, si no el total parece no cuadrar.
6. **Envía el mismo texto en Telegram.** Usa el tool Composio `TELEGRAM_SEND_MESSAGE` (no el navegador) con el chat_id guardado en memoria con etiqueta dedicada al destinatario. Si esa memoria no existe, salta el paso sin error y deja solo el mensaje en el chat.
7. **Señala las anomalías.** Si una rutina programada no arrancó a la hora prevista, dilo en el resumen y sugiere comprobar que OpenBot siga en ejecución en la franja nocturna o mover la hora.

## Cómo debe aparecer el resultado
- Título con la fecha del resumen.
- Tabla `Bot | Modello | Token` ordenada por tokens decrecientes.
- Fila de total con tokens, coste USD y EUR.
- Fila de comparación con el día anterior : tokens y variación porcentual.
- Nota breve sobre dónde están los costes y sobre posibles anomalías.

## Verificación
- La suma de los tokens por bot coincide con el total declarado.
- El coste en EUR usa el cambio del día y se mantiene coherente con el de USD.
- La variación porcentual corresponde a los totales de hoy y de ayer.
- Si Telegram no se ha enviado (memoria ausente o error), decláralo explícitamente en el chat.
