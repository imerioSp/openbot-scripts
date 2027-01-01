---
name: Despliegue con aprobadores
description: Lleva un despliegue a producción tras preview verificada, controles
  y aprobaciones previstas, con rollback listo; para il progetto se necesitan los ok
  de Test Engineer y CodeReviewBot. Úsala para promover una preview o un
  deployment de Vercel/Cloudflare a producción.
---

# Despliegue con aprobadores

## Entrada
- Proyecto, entorno, URL o id del despliegue candidato. Si falta, toma el último despliegue listo de la preview.

## Antes del despliegue
1. Identifica el commit y el SHA del candidato. Compáralo con la producción actual. Regla: no promuevas un candidato ambiguo, porque el rollback y la verificación deben referirse a un SHA preciso.
2. Verifica los checks de CI: ninguno en rojo, ningún check pendiente que bloquee. Si el bloqueo depende de una causa externa al proyecto, no hagas merge hasta que la causa esté resuelta, porque la CI sigue siendo la fuente de verdad para el merge.
3. Abre la preview y haz un smoke test breve: home, página principal, assets, consola, móvil. Para el detalle usa la skill `Smoke test preview`. Regla: no te saltes el smoke test, porque un despliegue «exitoso» puede igualmente servir una página rota.
4. Comprueba que no haya migraciones destructivas o cambios de env no declarados. Regla: detente si aparecen, porque pueden hacer que el rollback sea incompleto o arriesgado.
5. Si la CI está bloqueada por causas externas, verifica el build de producción en local y publica o reutiliza la preview. Regla: el build local verificado solo sustituye la prueba de build, porque la CI sigue siendo necesaria para el merge pero no debe bloquear el lanzamiento.

## Aprobación
- Prepara un resumen (también con `openbot.ask_ui`) con: qué va a producción, SHA, URL de la preview, riesgos, plan de rollback y recomendación. Regla: incluye siempre el plan de rollback, porque se necesita una salida inmediata si la producción se degrada.
- Para los despliegues de il progetto recoge los ok explícitos de Test Engineer y CodeReviewBot tras checks en verde o, si la CI está bloqueada por causas externas, tras build local verificado y smoke test de la preview. Sin ambos ok, detente y reporta el bloqueo.
- Una aprobación vale solo para ese despliegue. Si cambia el SHA, recoge de nuevo las aprobaciones necesarias, porque un nuevo artefacto puede introducir regresiones distintas.
- Cuando la preview, los controles (o la verificación local en caso de bloqueo de CI externo) y las aprobaciones previstas están en orden, procede sin esperar otra confirmación del usuario ni el desbloqueo externo. Regla: no pidas confirmaciones adicionales, porque las aprobaciones necesarias y el plan de rollback ya son el gate previsto.
- En una rutina, procede solo si las aprobaciones necesarias ya están presentes en el contexto de la rutina; si no, reporta y detente, porque la rutina no puede sustituir un gate que falta.

## Despliegue
1. Promueve el despliegue con la herramienta de Vercel/Cloudflare o la CLI del proyecto. Regla: promueve solo el despliegue candidato aprobado, porque evita publicar un artefacto distinto.
2. Espera el estado final y verifica la URL de producción: status 200, versión/SHA esperado, health check, una página real. Regla: no declares el éxito solo por el estado de la plataforma, porque la producción puede responder de forma errónea incluso con el despliegue completado.
3. Verifica el dato real en producción, no solo el status: cuenta y comprueba los contenidos clave. Regla: comprueba el contenido, porque el artefacto publicado puede estar incompleto aunque aparezca en línea.
4. Revisa los logs y los errores de runtime de los primeros minutos. Regla: monitoriza enseguida, porque los errores de runtime pueden aparecer tras la primera carga.
5. Si algo falla, ejecuta de inmediato el rollback al despliegue anterior y verifica que la producción vuelva a estar sana. Regla: haz el rollback antes del análisis aprofundado, porque reduce el impacto en el usuario.
6. Si la CI está bloqueada por causas externas y tienes las aprobaciones previstas, haz el despliegue manual, verifica el dato real en producción y deja la PR abierta. Regla: no cierres la PR con el despliegue manual, porque el merge sigue bloqueado hasta que la causa externa esté resuelta.

## Resultado y verificación
- Una línea: `proyecto | entorno | SHA | URL | check | resultado | rollback`.
- Luego como máximo 3 puntos: qué ha cambiado, qué queda por comprobar, próximo paso. Indica si se necesitó un despliegue manual.
- Si no has desplegado, dilo claramente e indica el bloqueo.
- Considera el trabajo exitoso solo si la producción responde correctamente, el SHA/versión coincide y están presentes los contenidos clave verificados; si no, reporta el rollback o el bloqueo.
