---
name: Deploy de Cloudflare Pages (carga directa)
description: Publica un sitio estático en Cloudflare Pages con carga directa (wrangler), desde terminal o desde GitHub Actions después de un push. Úsala cuando el proyecto Pages no está conectado a Git o se necesita un deploy manual/automático de la carpeta estática, con verificación y rollback.
---

# Deploy de Cloudflare Pages (carga directa)

## Cuándo usarla
- El proyecto Cloudflare Pages no está conectado al repositorio (o el enlace no funciona) y quieres publicar la carpeta estática.
- Quieres un deploy automático post-push en `main` con GitHub Actions.
- Quieres un deploy manual repetible desde terminal.

## Entrada
- Carpeta a publicar (p. ej. `website/`).
- Nombre del proyecto Pages y cuenta de Cloudflare.
- Token de Cloudflare con permiso Pages:Edit (nunca en el repo: variable de entorno o archivo en Vault).

## Procedimiento
1. **Pre-flight**: confirma que la carpeta existe y contiene el sitio listo; revisa rama/commit (`git status`, `git log -1`). No incluyas secretos en la carpeta publicada.
2. **Secretos**: exporta `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID` (o `CLOUDFLARE_API_TOKEN_FILE`). Nunca hagas commit de tokens ni los escribas en archivos.
3. **Deploy manual** (desde la raíz del repo):
   - `CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... PAGES_DIRECTORY=website CLOUDFLARE_PAGES_PROJECT=<nombre> ./scripts/deploy-cloudflare-pages.sh`
   - Prueba sin publicar: `DRY_RUN=true ... ./scripts/deploy-cloudflare-pages.sh`.
4. **Deploy automático post-push** (GitHub Actions): workflow `.github/workflows/deploy-cloudflare-pages.yml` en push a `main`.
   - Configura los secretos del repo `CLOUDFLARE_API_TOKEN` y `CLOUDFLARE_ACCOUNT_ID` (Settings > Secrets and variables > Actions).
   - El workflow ejecuta el script y publica `website/`.
5. **Verificación**: abre la URL de Pages (`https://<proyecto>.pages.dev/`) y comprueba estado 200, contenido clave, consola del navegador y recursos.
6. **Rollback**: Cloudflare Dashboard > Workers & Pages > proyecto > Deployments > deployment anterior > Rollback to this deployment. Luego vuelve a verificar la URL.

## Resultado
- Una línea: `proyecto | entorno | commit | URL | resultado | rollback`.
- Si no se desplegó: bloqueo exacto (secreto faltante, permiso, error de wrangler) y siguiente paso.

## Reglas
- Sin secretos en el repo, logs ni argumentos compartidos.
- Sin gasto: usar plan/recursos existentes.
- No hacer commit/push salvo petición explícita.
