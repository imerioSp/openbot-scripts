---
name: GitHub PR merge fallback
description: "Ejecuta la merge de una pull request cuando la integración GitHub devuelve 403, usando las API REST con token obtenido de la Vault. Úsala cuando el merge automático falla por permisos de la integración en una PR con CI verde."
---

# GitHub PR merge fallback

## Cuándo usarla
- Merge automático fallido con `403 Resource not accessible by integration` en una PR con CI verde.
- No usarla para forzar una PR no mergeable o con CI rojo.

## Procedimiento
1. **Verifica el CI** (GitHub Actions/Vercel u otros checks). Continúa solo si todos los checks requeridos están verdes y la PR es mergeable.
   - CI rojo/en curso o conflictos: detente y señálalo (el merge vía API no evita los controles).
2. **Prueba el merge normal** vía integración GitHub.
   - `403 Resource not accessible by integration` → pasa al fallback.
   - `405` no mergeable → revisa conflictos/estado de los checks, no reintentes al azar.
3. **Token desde la Vault** (secret manager), nunca desde el chat. Asígnalo a una variable de entorno (`$TOKEN`) y no lo imprimas nunca (ni en output, ni en log, ni en el mensaje final).
4. **Merge vía REST** (método `merge` por defecto; usa `squash` o `rebase` solo si la repo o el usuario lo pide):
   ```bash
   curl -s -X PUT "https://api.github.com/repos/{owner}/{repo}/pulls/{n}/merge" \
     -H "Authorization: token $TOKEN" \
     -H "Accept: application/vnd.github+json" \
     -d '{"merge_method":"merge"}'
   ```
   - Si un tool MCP no está en el catálogo, cárgalo primero con `tool_search` y usa el nombre cualificado exacto.
5. **Confirmación**: lee la respuesta JSON (`merged: true` y `sha`). Si `merged: false`, lee el mensaje y corrige la causa antes de reintentar (una vez).
6. **Trazabilidad**: pasa la issue/task vinculada a Done; crea una issue residual si hace falta.
7. **Reporte**: un solo mensaje al usuario (italiano) con la PR mergeada, SHA, CI verde, lo que queda.

## Verificación
- `merged: true` y SHA presente en la respuesta API.
- PR cerrada y mergeada en GitHub.
- CI verde en la rama de destino tras el merge.
- Issue vinculada a Done.
- Ningún secret en chat/log.