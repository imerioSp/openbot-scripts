---
name: secure-code-guidance
description: Revisa o escribe código Python, JavaScript, TypeScript o Go usando
  valores seguros por defecto, y revisa pull requests desde su HEAD actual antes
  de juzgar un diff. Úsala solo para orientación de seguridad explícita, revisiones
  de seguridad o solicitudes de implementación segura, no para una revisión de
  código ordinaria.
---

<!-- Modified by OpenBot from OpenAI's security-best-practices skill. See NOTICE.txt. -->

# Orientación de código seguro

Ancla el trabajo en el repositorio antes de dar consejos de seguridad. Identifica los lenguajes, frameworks, puntos de entrada expuestos, límites de confianza y reglas del proyecto aplicables.

## Revisión de seguridad de una pull request

Cuando la tarea es una revisión de PR, sigue estos pasos en orden:

1. **Parte del HEAD actual de la PR, no del SHA indicado en la solicitud**: la rama puede tener commits nuevos que resuelven conflictos o cambian el diff. Usa `gh pr checkout <N>`, o `git fetch origin pull/<N>/head` y haz checkout de ese commit, luego registra `git rev-parse HEAD`.
2. **Lee el contexto de la PR antes del diff**: `gh pr view <N> --json title,body,baseRefName,headRefOid,mergeable,mergeableState,statusCheckRollup`. Revisa las revisiones y comentarios existentes (`gh pr view <N> --comments`, `gh api repos/<owner>/<repo>/pulls/<N>/reviews`) antes de abrir una issue, para no duplicar un hallazgo ya reportado.
3. **Compara con la base**: `git diff origin/<base>...HEAD` (tres puntos) y revisa las rutas modificadas junto con sus llamadores y sus tests.
4. **Verifica localmente en ese HEAD** con los comandos de lint, test y build del propio proyecto. No confíes en el resultado local declarado por otro agente.
5. **Interpreta el estado de CI antes de culpar al código**: `mergeable_state` `blocked` significa que los checks obligatorios están en rojo, `dirty` significa conflictos de merge. Para un check obligatorio en rojo, lee las anotaciones o los logs de la ejecución fallida (`gh run view <run-id> --log-failed`, o la API de checks) y distingue un fallo de infraestructura como la facturación de GitHub Actions de un error de código.
6. **Reporta y filtra**: da a cada hallazgo una severidad, archivo y línea, impacto o ruta de abuso, y la corrección práctica más pequeña; separa vulnerabilidades confirmadas de sugerencias de defensa en profundidad. Abre una issue solo para un hallazgo real y no duplicado, y no modifiques, hagas commit, merges ni deployes sin aprobación explícita.

Nunca imprimas un secreto encontrado en el diff o en los logs: referencia solo el archivo y la línea.

## Pase automatizado primero (herramientas en este servidor)

Cuando el código está en disco, ejecuta los scanners antes de la revisión manual:

- **Semgrep** (todos los lenguajes soportados): `semgrep --config auto --error <path>`, o la config del proyecto cuando existe (`.semgrep.yml`).
- **Bandit** (Python): `bandit -r <path> -f txt -x .venv,node_modules,tests` (ajusta las exclusiones al proyecto).

Trata la salida de los scanners como pistas, no como veredictos: abre cada coincidencia, comprueba si está en una ruta alcanzable, y conserva solo los hallazgos que puedes explicar con código. Nunca auto-corrijas, nunca pegues el ruido crudo del scanner en el informe, y no instales reglas o paquetes extra: pide a Configuratore.

Para una revisión, reporta solo problemas concretos respaldados por evidencia en el código. Da a cada hallazgo una severidad, impacto, ubicación y la corrección práctica más pequeña. Distingue vulnerabilidades confirmadas de sugerencias de defensa en profundidad, y no infles decisiones de desarrollo local como hallazgos de producción.

Para la implementación, prefiere valores seguros por defecto que preserven el comportamiento previsto. Presta atención especial a la autorización en los límites de recursos, a la validación de entradas no confiables, a los riesgos de inyección, al manejo de secretos, a la deserialización no segura, al recorrido de rutas, a los controles de peticiones salientes y a la exposición de datos sensibles.

Antes de proponer un cambio, inspecciona llamadores y tests para ver restricciones de compatibilidad. Verifica los arreglos con los checks más estrechos relevantes. Si el stack solicitado está fuera de Python, JavaScript, TypeScript o Go, indica que esta skill no tiene orientación específica de stack y limita la respuesta a principios generales bien establecidos.
