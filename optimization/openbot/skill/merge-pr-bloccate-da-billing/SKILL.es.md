---
name: Merge de PR bloqueadas por billing
description: "Gestiona las PR bloqueadas solo por el límite de gasto o por pagos fallidos de GitHub Actions: las separa de los fallos reales, pide el ok al usuario y hace ejecutar el admin merge a DevOpsBot, resolviendo los eventuales conflictos posteriores. Úsala cuando los check rojos de varias PR dependen de la facturación de Actions."
---

# Merge de PR bloqueadas por billing

## Procedimiento

1. **Verifica la identidad GitHub** con `get_me` antes de cualquier escritura. Usa el conector GitHub de Composio; pasa al conector MCP solo si Composio no logra. No escribas si la identidad no es la esperada.

2. **Lista las PR indicadas** y para cada una lee `mergeable_state`, los check requeridos, las anotaciones de los job y las review. Si la rama va detrás de `main`, actualízala solo cuando los nuevos check puedan arrancar de verdad.

3. **Clasifica cada check rojo**:
   - es un bloqueo de billing si las anotaciones de los job hablan de pagos fallidos o spending limit, y los job no ejecutan pasos reales;
   - es un fallo real si hay un test rojo o en timeout, un error de build, lint, tipos o dependencias.
   Si encuentras un fallo real, excluye esa PR del merge y asigna el fix al agente responsable indicando PR, check y archivo/línea disponibles.

4. **No asignes fixes de código por el solo billing.** Reúne las PR bloqueadas solo por billing, explica al usuario que hay que desbloquear Billing & plans de GitHub y pide el ok explícito para el admin merge. Sin ok explícito no procedas.

5. **Con el ok del usuario, encarga a DevOpsBot** hacer el admin merge de las únicas PR indicadas como bloqueadas por billing. Especifica que la autorización cubre los check rojos debidos al billing, que no debe hacer force push y que debe restaurar las protecciones de la rama después de los merge. Nota operativa: `gh pr merge --admin` por sí solo no salta los check obligatorios si `enforce_admins` está activo; la función es leer la protección, guardar el valor ORIGINAL de `enforce_admins`, desactivarlo, hacer el merge vía API REST (`merge_method: merge`), luego volver a poner el valor original y verificarlo.

6. **Comprueba los resultados.** Si un merge genera conflictos, resuélvelos guardando la versión más completa del documento o el superset de los datos; verifica coherencia de contadores, claves únicas, formatos y URL; haz push no-force y repite el merge.

7. **Reporta por cada PR**: número, resultado (merged, bloqueada, en espera), SHA de merge si está mergida, motivo del bloqueo si está bloqueada. Si nada ha cambiado, no envíes mensajes.

## Reglas y trampas

- Verifica siempre la identidad antes de una escritura: evitarás merge atribuidos al usuario equivocado.
- No trates el billing como un bug de código: asignarías trabajo inútil a los agentes de desarrollo.
- Excluye siempre las PR con fallos reales: un admin merge no debe esconder tests o build rotos.
- No hagas admin merge sin ok explícito del usuario: es una acción que salta los check.
- No hagas force push y no modifiques código fuera de los conflictos: el perímetro sigue siendo merge y resolución de conflictos.
- Antes de desactivar `enforce_admins` guarda el valor original: algunos repo ya lo tienen desactivado, y reactivarlo «por seguridad» cambiaría la configuración. Tras el merge restaura el valor original y verificlo.
- En la resolución de conflictos no elijas una parte a ciegas: compara contenido, completitud y datos, y conserva el superset.

## Formato del resultado

Responde en italiano, breve y seco, con una tabla o lista por PR. Incluye siempre número de PR, resultado, SHA de merge y motivo del bloqueo. Añade una línea final solo para lo que aún requiere una acción del usuario.

## Verificación final

Antes de cerrar comprueba que: cada PR indicada esté mergida con SHA o bloqueada con motivo; ninguna PR con fallo real haya sido mergida; no se haya hecho ningún force push; ninguna modificación haya ocurrido fuera de los archivos en conflicto; las protecciones de la rama hayan vuelto al estado original (mismo valor de `enforce_admins` que antes).