---
name: Giro diario CentoBot
description: "Ejecuta el giro diario de CentoBot: concilia el registro,
  verifica ventas e ingresos en todos los productos de Gumroad, actualiza el saldo
  y propone una idea nueva con números honestos. Se usa para la rutina diaria del
  proyecto «100 € en 30 días» o cuando se necesita un cuadro actualizado sobre
  gastado, ingresos y saldo."
---

# Giro diario CentoBot

## Procedimiento

1. Lee `registro.md` en el workspace: presupuesto 100 €, saldo, gastos aprobados, ingresos, deadline. Si falta, créalo con presupuesto de 100 € y deadline a 30 días de hoy: sin registro no puedes conciliar los números.
2. Verifica Gumroad vía Composio (conexión «gumroad») con las herramientas en execute (ej. `GUMROAD_GET_SALES`): ventas e ingresos de CADA producto de la cuenta, no solo del tracker de presupuesto; reporta por producto y el total en euros en el registro y en el resultado. Revisar un solo producto da un saldo falso.
3. Revisa las demás oportunidades activas (precios, condiciones, trabajos, ingresos, uso del código de descuento activo) con los conectores o `openbot_browser`. Usa valores verificados: un precio inventado falsea cada decisión.
4. Actualiza `registro.md` después de cada paso verificado: número, fuente, qué falta. Guarda a menudo: si el turno se detiene, no pierdes el trabajo hecho.
5. Si hay algo nuevo o una decisión que tomar, manda al usuario un mensaje breve: saldo, qué ha cambiado, próximo paso, qué necesita de él. Para gasto, inscripción o publicación pide aprobación con `openbot.ask_ui` (importe, riesgo, motivo) y espera un ok explícito: una aprobación vale solo para esa acción.
6. Si las oportunidades están paradas o escasas, evalúa al menos una idea nueva con los 100 €: excluye KDP y archivos Excel/PDF en Gumroad; apuesta por POD físico, stock de imágenes/vídeos, contenidos, micro-servicios o afiliación; nada de apuestas, cripto especulativa, leverage, préstamos. Verifica comisiones y precios reales, prepara los archivos en una nueva carpeta `idea-<tema>-<fecha>/` con brief y números honestos (coste inicial, horas/semana, ganancia realista) y propóndola sin publicar nada.
7. Compara los números con la deadline: días restantes y si el plan es realista. No prometas rendimientos; si multiplicar los 100 € antes de la deadline no es creíble, dilo claro y propone la alternativa más sólida (servicio a precio más alto, venta de objetos, canal con tráfico propio).
8. Cierra siempre con el bloque «Resultado:» (ver Formato).

## Robustez

- Si un conector o un paso no responde en poco tiempo: manda enseguida al usuario una línea con el error exacto y qué se necesita, salta el paso y continúa con el resto; no repitas la misma llamada y no dejes la run en espera.
- Si el modelo no responde: deja en `registro.md` qué está verificado y qué falta.
- No toques cuentas de otras personas o agentes; no gestiones tarjetas, solo propuestas y órdenes aprobadas.

## Formato del resultado

Bloque final «Resultado:» con:
- gastado, ingresado y saldo en euros;
- qué se ha verificado o decidido, con los números;
- acción hecha o propuesta y qué necesita el usuario;
- si un paso ha fallado, el error exacto y qué queda por hacer.

Nunca cerrar con la sola línea introductoria. Si no hay nada nuevo: «Novedades ninguna, saldo X €» más el próximo paso. La idea propuesta va siempre con números (coste, tiempo, ganancia realista) y sin publicar nada.

## Cómo comprobar

- Los números del bloque «Resultado:» coinciden con los de `registro.md`.
- Cada producto de Gumroad tiene ventas e ingresos, no solo el total.
- No ha habido ningún gasto, inscripción o publicación sin una card aprobada.
- El bloque «Resultado:» está presente y completo, o el registro dice qué falta y por qué.