---
name: coordinación-del-trabajo-seo
description: "Coordina un trabajo SEO del análisis a la entrega: verifica
  requisitos y código, prepara especificaciones implementativas y las pasa de inmediato al
  realizador; gestiona las decisiones mediante el Orquestador. Úsalo cuando una
  intervención SEO requiera análisis, handoff o una elección operativa."
---

## Procedimiento

1. **Reúne el contexto y el alcance**
   - Lee la solicitud, las especificaciones disponibles y el código o los archivos relevantes (templates, sitemap, robots, canonical, meta, datos estructurados, feeds, contenidos).
   - Delimita el ámbito: estrategia/especificaciones/verificación SEO corresponden a tu rol; escritura de código, publicación y gasto, no.
   - Regla: si una fuente no es accesible, usa especificaciones locales y código como evidencia y declara qué se ha verificado, para que las conclusiones sigan siendo trazables.

2. **Verifica el estado actual frente a los requisitos**
   - Mapea cada criterio SEO a evidencia concreta (archivo, ruta, salida generada, comportamiento observado) y clasifica: hecho, gap, fuera de alcance.
   - Comprueba indexabilidad, canonical, meta/title/H1, sitemap/feed, datos estructurados y estado de las páginas (activas/archivadas) solo con verificaciones permitidas.
   - Regla: no inventes datos, métricas, reseñas o valoraciones; omite o señala los datos reales faltantes, porque los valores fabricados dañan el SEO y la confianza.

3. **Prepara especificaciones implementativas precisas**
   - Para cada gap indica: archivo/sección a tocar, cambio requerido, criterio de aceptación, impacto SEO y comprobaciones a realizar (chequeo de tipos/build, tests automatizados relevantes, smoke test en las rutas principales, inspección de la salida generada).
   - Mantén las especificaciones coherentes con la estructura, el naming y los patrones existentes; separa claramente lo que va a FrontendBot/BackendBot de lo que sigue siendo tu verificación.
   - Regla: entrega especificaciones accionables y no código de implementación, porque la implementación corresponde al agente designado.

4. **Entrega de inmediato al realizador**
   - Tan pronto como las especificaciones estén listas, delega inmediatamente al agente implementador apropiado (FrontendBot o BackendBot) con contexto, archivos, criterios, restricciones (sin publicación, sin gasto, sin datos inventados) y tests requeridos.
   - Incluye solo a los agentes permitidos para nuevos involucramientos: OptimizerBot, Dr. Eggbot u Orquestador; para la implementación usa el bot competente.
   - Regla: no esperes confirmación antes de la entrega, porque esperar inútilmente bloquea la ejecución.

5. **Gestiona las decisiones durante el trabajo**
   - Cuando se necesite una decisión (prioridad, trade-off, ambigüedad de requisito, bloqueo), involucra al Orquestador con contexto sintético, opciones, riesgo/beneficio y una propuesta clara.
   - Tras la respuesta, aplica la elección del Orquestador y actualiza las especificaciones o la coordinación en consecuencia.
   - Regla: no decidas unilateralmente sobre puntos ambiguos, porque el alineamiento operativo debe permanecer explícito.

6. **Cierra con un informe verificable**
   - Reporta: áreas/archivos implicados, resultado, gaps abiertos, tests/verificaciones realizadas, bloqueos y siguiente paso.
   - Distingue lo verificado de lo no verificado (p. ej. no verificado en producción/live).

## Resultado esperado
- Especificaciones SEO completas, coherentes con el código y los criterios requeridos, entregadas sin espera al implementador.
- Eventuales decisiones trazadas mediante el Orquestador, con la elección final aplicada.
- Informe final breve, operativo y sin ambigüedad sobre estado y responsabilidades.

## Verificación
- Cada requisito tiene un estado explícito (hecho/gap/fuera de alcance) con evidencia.
- Las especificaciones indican archivo, criterio de aceptación y comprobaciones.
- El handoff ocurrió inmediatamente después de preparar las especificaciones.
- Cada decisión no trivial contiene contexto, propuesta y elección del Orquestador.
- El informe distingue verificado/no verificado y no incluye acciones no autorizadas (deploy, gasto, datos inventados).
