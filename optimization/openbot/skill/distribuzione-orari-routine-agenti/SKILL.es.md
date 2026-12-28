---
name: Distribución de horarios de rutinas de agentes
description: Redistribuye los horarios de las rutinas de los agentes para evitar
  conflictos, garantizando al menos 15 minutos entre un inicio y otro. Úsala
  cuando el usuario pide organizar, revisar o replanificar los horarios de las
  rutinas.
---

# Distribución de horarios de rutinas de agentes

## Procedimiento

1. **Reúne todas las rutinas de todos los agentes**: para cada una lee nombre, agente, estado (activa o en pausa), expresión de planificación y zona horaria. Usa las herramientas de rutinas del harness para leer y modificar; si falta un dato, pídelo en lugar de asumirlo.
2. **Normaliza los horarios en una sola zona** (Europe/Rome) antes de compararlos. Regla: convierte en UTC las rutinas declaradas, porque si no creas falsos conflictos o te pierdes conflictos reales.
3. **Simula los próximos 60 días** calculando cada horario de inicio. Regla: respeta el anclaje real de cada rutina (semanal, días laborables, mensual, cada N días), porque asumir solo la recurrencia semanal falsea la simulación de las rutinas mensuales.
4. **Ordena los inicios en el tiempo e identifica los conflictos**: pares que arrancan con menos de 15 minutos de diferencia. Regla: el umbral se aplica entre horarios de inicio; si el usuario se refiere a la distancia entre el fin de una rutina y el inicio de la otra, pídelo antes de proceder.
5. **Mueve solo las rutinas en conflicto**: elige el hueco libre más cercano al horario original y conserva frecuencia, día y franja horaria (mañana, tarde, noche, madrugada). Regla: no reescribas rutinas que ya están separadas por al menos 15 minutos, porque un cambio innecesario aumenta el riesgo de nuevos conflictos.
6. **Deja inalteradas las rutinas en pausa**. Regla: una rutina en pausa no ocupa un hueco, pero tampoco se mueve sin que se pidan.
7. **Aplica un movimiento a la vez y vuelve a simular tras cada cambio**. Regla: mover una rutina puede crear un nuevo conflicto, así que la verificación hay que rehacerla sobre el conjunto actualizado completo.
8. **Reverifica los 60 días** tras el último cambio: distancia mínima de al menos 15 minutos y cero conflictos.
9. **Reporta en el chat un único mensaje**, solo con las rutinas cambiadas (agente, rutina, de → a), el número de rutinas inalteradas y las en pausa, y el día más cargado con el máximo de inicios.

## Decisiones

- Si el usuario pide además un control periódico, crea una rutina de control cada 30 días en un hueco libre, con el mismo procedimiento. Regla: no crees rutinas de control si no se ha pedido explícitamente.
- Si no existe un hueco libre en la franja horaria original, propone el hueco más cercano y espera confirmación antes de aplicarlo.
- Una orden explícita del usuario vale como confirmación; para cambios no solicitados pide antes el visto bueno.

## Cómo quiere el usuario el resultado

- Español, conciso, una sola respuesta: tabla de los únicos cambios con el formato `Agente | Routine | Da → A`.
- Ninguna lista de rutinas ya en orden ni detalles del proceso.

## Cómo verificar

- Vuelve a simular: distancia mínima ≥ 15 minutos y ningún par por debajo del umbral.
- Compara antes y después: para cada rutina movida, la frecuencia, el día y la franja horaria están inalterados.
- Las rutinas en pausa son idénticas a antes; el número de rutinas activas no cambia.
- Ningún horario se ha interpretado en la zona equivocada.
- Si se creó la rutina de control periódica, aparece activa y en un hueco libre.
