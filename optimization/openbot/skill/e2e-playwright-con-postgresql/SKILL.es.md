---
name: E2E Playwright con PostgreSQL
description: Ejecuta end-to-end con Playwright en una app que requiere
  PostgreSQL y una sesión admin, usando el clúster compartido pgtest y una base
  de datos dedicada con solo datos ficticios. Úsalo cuando los E2E fallan o no
  arrancan por falta de base de datos o de login admin, o cuando se verifica una
  PR que toca flujos autenticados.
---

# Procedimiento

## 1. Prepara el entorno
- Revisa los comandos del proyecto (package.json, Makefile, CI) y usa los previstos para unit, lint, typecheck y build.
- Lee `/data/tools/pgtest/README.md` antes de tocar el clúster.
- Usa una preview local (`astro preview`, `next dev/start` sobre build local, `vercel preview`) o un despliegue de Vercel de tipo preview.
- Regla: nunca abras dominios de producción; si falta una preview, señálalo y salta el test de navegador.

## 2. Arranca el clúster compartido
- `pgtest status`.
- Si está apagado: `pgtest start`.
- Anota el estado inicial: sirve para la limpieza final.
- Conexión: `postgresql://postgres:<password>@127.0.0.1:5433/<db>`.
- Regla: no reutilices la base de datos de otros agentes, porque los tests se contaminan entre sí; crea una base de datos dedicada.

## 3. Crea la base de datos dedicada
- `createdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- Póblala con seed o fixtures solo con datos ficticios.
- Regla: nada de datos de producción, personales ni credenciales reales, porque la base es compartida y temporal.

## 4. Configura la sesión admin
- Genera un hash bcrypt para la contraseña admin de prueba e insértalo en el seed o en la base.
- Verifica la conexión de la app a la base antes de indagar en el login.
- Regla: si el login admin falla, comprueba primero la base correcta y el hash bcrypt válido, porque la sesión no es el problema cuando esos son correctos; no esquives la autenticación de la app.

## 5. Arranca la app en local
- Apunta la app a la base dedicada mediante una variable de entorno (p. ej. `DATABASE_URL`).
- Espera a que el puerto o el healthcheck respondan antes de lanzar Playwright.
- Regla: no cambies la lógica de producción, salvo lo mínimo para que el código sea testeable.

## 6. Ejecuta los E2E
- Smoke: `npx playwright test <spec-smoke> --project=chromium`.
- Spec específico: `npx playwright test <spec> --project=chromium`.
- Para excluir flaky: `npx playwright test <spec> --repeat-each=3`.
- Guarda los logs en una carpeta temporal (`--reporter=list` o salida a archivo).
- Para los flujos 401 verifica: diálogo de re-login, borrador y selección conservados, re-login real.
- Regla: usa Chromium como en CI, porque otros motores pueden no estar instalados en el job.
- Para tests de iPhone con WebKit usa el wrapper que configura Xvfb y deja `headless: false`, porque sin display el navegador no arranca.

## 7. Limpieza
- Detén la app.
- `dropdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- `pgtest stop` solo si el clúster estaba apagado antes del run; si no, déjalo encendido.
- Regla: no detengas un clúster ya activo, porque interrompes el trabajo de otros agentes.

# Resultado
- Informe por ticket o proyecto: PASS/FAIL, comando ejecutado, número de tests, evidencia esencial y logs.
- Si un test sale en rojo, reporta el comando fallido y la salida esencial, sin pasar de largo en silencio.
- No hagas merge, deploy, PR ni issue sin un ok explícito.
- Si no hay nada que señalar, usa `routine_no_update`.

# Verificación
- El spec específico pasa 3 veces de 3 sin flaky.
- La base de datos dedicada se elimina y el clúster queda en su estado inicial.
- El informe cita los enlaces a los logs o a la PR y el recuento de tests en verde.
