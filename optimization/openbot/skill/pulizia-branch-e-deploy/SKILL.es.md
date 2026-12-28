---
name: Limpieza de branches y despliegues
description: "Ejecuta la limpieza periódica de las branches de Git y de los
  despliegues de Vercel con más de 7 días: elimina solo los seguras, lista los
  que hay que decidir y reporta los eliminados y los saltados con el motivo.
  Úsala para las limpiezas semanales aprobadas o cuando haga falta liberar
  branches y preview obsoletos."
---

# Limpieza de branches de Git y despliegues de Vercel

## Procedimiento

1. **Inventario de GitHub.** Lista los repos del usuario: excluye forks, archivados y sin push reciente. Usa el servidor MCP de GitHub; si falta un tool, usa el conector de GitHub de Composio ya autorizado.
   - No esquives un tool faltante con la shell: las eliminaciones deben pasar por un conector autorizado y trazado.

2. **Datos por repo.** Para cada branch no-default anota: fecha del último commit, si está protegida, estado de la PR vinculada (abierta/cerrada/fusionada) y si el tip de la branch coincide con la head de la PR.
   - Si la API no devuelve la fecha, marca la branch como «sin fecha»: no adivines y no la elimines.

3. **Decisión.** Elimina una branch solo si se cumple todo: último commit >7 días, no protegida, no default, PR fusionada cuyo tip coincide con la head.
   - Nunca elimines default, protegidas o con PR abierta.
   - PR fusionada pero con commits extra después del merge (tip ≠ head): no elimines, señala.
   - Branches viejas sin fusionar: lístalas únicamente.

4. **Eliminación.** Ejecuta los delete con el tool disponible. Si el servidor MCP de GitHub no tiene el delete, usa el conector de GitHub de Composio. Si ninguno de los dos tiene el delete, detente y reporta qué tool hace falta.
   - No uses el shell para suplir, porque bypassa los permisos y la trazabilidad de las acciones.

5. **Verificación de branches.** Recuenta las branches por repo antes y después; confirma el número eliminado, los errores y que las default y protegidas sigan existiendo.

6. **Vercel.** Lista los despliegues por proyecto. Nunca toques: despliegues de producción, despliegues vinculados a dominios personalizados, los 5 despliegues más recientes por proyecto. Elimina solo previews con más de 7 días.
   - Si el conector de Vercel no está conectado o falta el tool de delete, reporta y salta: no lo esquives.
   - Los despliegues viejos de producción se quedan, aunque sean muy viejos.

7. **Reporte.** Lista los eliminados por repo, los saltados con motivo (sin fusionar, PR abierta, tip ≠ head, sin fecha, protegidas) y los despliegues tocados. Cierra con `✅ **Trabajo completado**` o `⏳ **Trabajo en curso**` con el motivo.

## Formato del resultado

- Reporte breve en español, lista con viñetas: primero los eliminados, luego los saltados con motivo.
- No pidas confirmación por lo que la routine ya ha aprobado; pide solo para los casos ambiguos.
- No listes branches o despliegues intactos salvo como «saltados con motivo».

## Controles finales

- Recuento de branches antes/después coherente con el número declarado.
- Branches default y protegidas aún presentes.
- Ningún despliegue de producción o con dominio personalizado eliminado.
- Última línea exactamente `✅ **Trabajo completado**` o `⏳ **Trabajo en curso**` con el motivo.