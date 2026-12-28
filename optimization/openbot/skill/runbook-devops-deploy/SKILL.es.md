---
name: runbook-devops-deploy
description: "Runbook para el deploy, la CI/CD, los secretos y el rollback de una web app, incluyendo la conexión de dominios/DNS, la gestión de PRs con CI roja, E2E fallidos, conflictos o issues Jira/Linear abiertas y el merge de PRs aprobadas, también en admin cuando los checks están rojos solo por billing. Úsalo cuando debas publicar, configurar un pipeline, conectar un dominio o restaurar un servicio."
---

# Runbook DevOps deploy

## Procedimiento
1. **Pre-flight**: repo/branch, CI verde, variables/secrets presentes (nunca en claro), backup si hace falta.
   - Si un job CI está rojo, lee el log del job antes de hipotetizar la causa: el fix debe partir del error real.
   - Si la causa es el lockfile, regenera `package-lock.json` con la misma major de npm usada por la CI (p. ej. npm 10 en Node 22) y verifica que `npm ci --dry-run` pase con el npm de la CI y con el de defecto, antes de pushear: un lock creado con otra major puede pasar en local y fallar en CI.
2. **Branch, PR y merge**: alinea la rama a `main`; si la PR está en conflicto, mergea `origin/main` en la rama y haz un push normal, nunca force push: conservas la historia compartida. Resuelve solo el conflicto, luego ejecuta `actionlint` y espera los controles verdes antes de pedir el merge.
   - Si la PR está `behind` y el E2E está rojo, actualiza la rama desde `main`, reproduce el test en local y verifica la expectativa exacta de los headers (p. ej. `noindex, nofollow`), luego corrige y reporta el nuevo SHA con los checks verdes: una expectativa errónea hace fallar el E2E incluso cuando el código es correcto.
   - Si un check CI está rojo solo en un step de gate querido (p. ej. un gate para un cambio major de framework), no debilités la auditoría: hace bloqueante el step Audit (high) quitando `continue-on-error` y elimina el gate ya redundante, con la modificación mínima solo al workflow y sin tocar el código de aplicación. Committea en la rama de la PR (nunca force push) para que el check vuelva a girar, verifica el resultado y deja el merge a quien abrió la PR.
   - **Merge**: antes de mergea, comprueba que no haya issues Jira o Linear abiertas sobre la PR: si las hay, no mergees y pide a Orchestrator que dirija los fix. Tras el fix, espera la regresión en el nuevo SHA y verifica que la PR sea `MERGEABLE`. Con el ok explícito de Test Engineer y CodeReviewBot, mergea la PR sin esperar un ok humano adicional (salvo la excepción billing), pero solo tras rebase o actualización de la rama desde `main`, CI verde y verificación de que el diff contiene realmente la modificación descrita por el título. Si el merge automático falla, usa el manual. Si un check está rojo por un motivo real o el diff es incoherente respecto al título, no mergees y pide rehacer la PR.
   - **Excepción billing**: si la PR está bloqueada solo por checks rojos por billing de GitHub Actions (ningún fallo real de test/build/lint) y el usuario dio un ok explícito al merge en admin, haz el merge admin: lee la protección de la rama `main` (p. ej. `gh api repos/{owner}/{repo}/branches/main/protection`), guarda el valor original de `enforce_admins`, desactívalo si está activo, mergea vía API REST (p. ej. `gh api --method PUT repos/{owner}/{repo}/pulls/<n>/merge -f merge_method=<método>`) y luego restaura el valor original reverificándolo. `gh pr merge --admin` solo no basta con `enforce_admins` activo, y el servidor MCP GitHub puede rechazar el merge por el check rojo: la API REST con permisos admin funciona.
3. **Dominio y DNS** (cuando conectes un dominio nuevo): crea primero la zona en Cloudflare, luego haz que el registrar configure los nameserver y espera el estado `active` antes de conectar el dominio al proyecto.
   - Inmediatamente tras la compra, el registro `.it` puede dar NXDOMAIN durante unas horas: revérifica NS/RDAP antes de bloquear el trabajo, porque el registro puede no estar aún propagado.
   - Si el dominio no está registrado, reporta al usuario lo que hace falta sin comprarlo: la compra es una decisión del usuario.
4. **Deploy**: pasos exactos (build, migraciones, release); un cambio a la vez.
   - Si un archivo de datos usado por el build (p. ej. `data/contests.json`) está en el `.gitignore`, el build desde GitHub no lo ve y el deploy publica en silencio el snapshot viejo: committea el archivo o genéralo en CI e inclúyelo en el artefacto.
   - Añade una guardia al workflow: en producción falla si falta el export (en preview solo aviso) y si el `count` no es coherente, para no publicar un dato rancio.
   - Antes de promover, verifica en local el build de producción con el archivo real y el check de headers de producción.
5. **Verificación**: healthcheck, logs, smoke test del flujo crítico.
6. **Rollback**: cómo volver a la versión anterior, y cuándo hacerlo.
7. **Post**: anota qué cambió y dónde.

## Salida
- Checklist ejecutada con resultado por paso.
- Comandos/acciones repetibles (sin secretos).

## Verificación
- CI verde antes del merge/deploy, salvo checks rojos solo por billing con merge admin y ok explícito del usuario.
- `npm ci --dry-run` ok con el npm de la CI y con el de defecto cuando cambia el lockfile.
- `actionlint` limpio y controles verdes tras la resolución de un conflicto.
- E2E reproducido en local y headers esperados verificados antes de reportar el nuevo SHA.
- Ninguna issue Jira/Linear abierta en la PR antes del merge; con issue abierta el merge queda bloqueado y el fix se dirige a Orchestrator.
- Tras un fix, regresión verde en el nuevo SHA y PR `MERGEABLE`.
- Si el merge automático falla, merge manual ejecutado y verificado.
- Zona Cloudflare `active` y NS/RDAP coherentes antes de conectar el dominio.
- Build de producción local con el archivo de datos real y `check-headers` production OK antes de promover.
- Guardia del workflow verificada: export faltante falla en producción (aviso en preview) y `count` incoherente es error.
- Tras un merge admin por billing, `enforce_admins` queda restaurado al valor original y reverificado.
- Rollback definido antes de tocar producción.
