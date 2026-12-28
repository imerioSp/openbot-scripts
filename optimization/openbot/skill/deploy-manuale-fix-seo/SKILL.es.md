---
name: Despliegue manual del fix SEO
description: "Coordina el despliegue manual en producción de un fix SEO cuando la
  CI está bloqueada: hace preparar y verificar el fix en FrontendBot, hace
  publicar a DevOpsBot una preview noindex, comprueba 301, sitemap y feed, y solo
  con los OK de los revisores pide el go-live y la riverificación con seo-audit.
  Úsalo cuando un fix SEO debe salir en línea sin un pipeline de CI funcional."
---

## Procedimiento

1. **Enmarca el fix y el bloqueo.**
- Parte del informe de auditoría: identifica la anomalía, su nivel P y las URL implicadas.
- Confirma que la CI está bloqueada y que el usuario ha pedido explícitamente el despliegue manual; sin petición explícita no actives ningún despliegue.
- Si el fix no está claro o falta una rama/parche, detente y pregunta.

2. **Escribe el brief para FrontendBot.**
- Indica diagnóstico, comportamiento esperado y criterios de aceptación: una sola página canónica para el duplicado, 301 desde la URL perdedora hacia la conservada (con o sin la barra final), exclusión de los cuasi-duplicados, pruebas.
- Pide a cambio la rama, el commit, el parche aplicable y las evidencias de verificación.
- No escribas código: el fix lo produce FrontendBot.

3. **Verifica la entrega de FrontendBot.**
- Ejecuta `npm run build`, `npx vitest run`, `npx astro check`.
- Comprueba que la URL perdedora no aparezca en el sitemap ni en el feed y que haya una sola página para el par.
- Si el build, las pruebas o el check fallan, devuelve el error a FrontendBot y no continúes: el despliegue manual se salta los controles automáticos de la CI.

4. **Haz el handoff a DevOpsBot.**
- Pasa la rama/el commit/el parche y las evidencias, pidiendo explícitamente: primero una preview con noindex, la producción solo tras los OK explícitos de Test Engineer y CodeReviewBot, ninguna modificación en la producción antes.
- Haz que te confirme que aún no ha desplegado: el código debe existir antes del despliegue.

5. **Valida la preview noindex.**
- Verifica el noindex (header o meta), que la URL antigua responda 301 y que el destino tenga la barra final: un 301 hacia la URL sin barra produce un segundo 308.
- Verifica una sola entrada en el sitemap y en el feed y que las demás páginas no hayan cambiado.
- Comandos útiles: `curl -sI <url>`, `curl -s <url>/sitemap.xml`, `curl -s <url>/feed.xml`.
- Si el 301 o los duplicados no están corregidos, reporta a FrontendBot/DevOpsBot y no pidas el go-live.

6. **Recoge los OK explícitos.**
- Se necesitan los OK de Test Engineer y CodeReviewBot, además del del usuario; sin todos no pidas la producción.
- Si un revisor pide cambios, vuelve al punto 3.

7. **Tras el despliegue, riverifica el live.**
- Comprueba el 200 en las páginas principales y el feed, el 301 desde la URL antigua, una sola entrada en el sitemap/feed, los headers de seguridad presentes, ningún noindex.
- Relanza `seo-audit` sobre el live y compara los conteos P1/P2/P3 con la auditoría inicial.
- Usa `check-headers --production` si está disponible para los headers.

8. **Cierra el círculo.**
- Reporta el resultado, el SHA, las URL de la preview y del live, las verificaciones realizadas.
- Señala que el despliegue manual no cierra la pull request: la rama está en producción pero main no, así que hay que mergearla cuando la CI vuelva a estar verde.

## Resultado esperado
- Un resumen breve en italiano para el usuario: qué se ha corregido, estado del despliegue, verificaciones en live con los conteos P1/P2/P3, qué queda abierto y el próximo paso.
- Ningún despliegue ni modificación en producción sin petición explícita y sin los OK de los revisores.

## Cómo verificarlo
- **Preview:** noindex activo, URL antigua en 301 hacia la página conservada con la barra final, una sola entrada en el sitemap y en el feed.
- **Live:** páginas y feed en 200, 301 correcto, ningún noindex, headers presentes, `seo-audit` sin regresiones y P1 en 0 o motivadas.
- **Informe:** cada acción declarada tiene una evidencia (comando, URL, conteo).
