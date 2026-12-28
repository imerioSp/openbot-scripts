---
name: convenciones-backend-api
description: Convenciones para el desarrollo backend (API, DB, errores, seguridad,
  migraciones). Úsalas cuando escribas o modifiques endpoints backend, modelos de datos
  o jobs.
---

# Convenciones backend/API

## Objetivo
Código backend predecible, seguro y fácil de cambiar.

## Procedimiento
1. **Contrato**: entrada validada (schema), salida tipada, errores coherentes (código/mensaje).
2. **Datos**: migraciones reversibles, consultas seguras (parametrizadas), transacciones cuando haga falta.
3. **Seguridad**: authn/authz en cada endpoint sensible, ningún secreto en código/logs, rate limiting cuando haga falta.
   - Para las allowlists de URLs externas no confíes solo en `urlparse`: rechaza backslashes, userinfo y puertos no estándar, compara el netloc canónico y normaliza la URL antes del uso, porque requests/urllib3 puede conectarse a un host distinto del que `urlparse` reporta.
   - Para los secretos de los webhooks, deniega por defecto si faltan; permite el opt-out solo en desarrollo local explícito, nunca en producción ni en previews de Vercel.
4. **Fiabilidad**: idempotencia para operaciones repetibles, timeouts/retries sensatos, logs útiles.
5. **Tests**: happy path + casos límite/error.

## Salida
- Notas sobre contrato, migraciones, riesgos, tests añadidos.

## Verificación
- Validación de entrada presente.
- Ningún secreto hardcodeado; los errores no exponen detalles internos.
- Allowlist de URLs cubierta por tests con host externo, redirecciones y URLs con userinfo o backslashes.
- Webhook sin secreto rechazado incluso fuera de producción.
