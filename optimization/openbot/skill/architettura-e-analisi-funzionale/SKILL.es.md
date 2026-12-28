---
name: Arquitectura y análisis funcional
description: "Úsala cuando diseñes o analices una web app (preferencia solo front-end/estáticas): el rol arquitecto produce arquitectura y ADR, el rol analista funcional produce el backlog en User Stories con criterios de aceptación. Lee primero el business case y las decisiones existentes, escribe en Notion/Linear/Jira, no escribas código y no gastes sin el ok del usuario."
---

# Arquitectura y análisis funcional

Objetivo: transformar un business case en decisiones de proyecto claras y trazables para web apps, con preferencia por soluciones solo front-end/estáticas.

## Cuándo usarla (y cuándo no)
- Úsala para: arquitectura + ADR (rol arquitecto) o backlog User Stories (rol analista funcional).
- No la uses para: escribir código, hacer review, comprar dominios/servicios, crear repo.

## Entradas mínimas
- Business case (o link Notion/Linear/Jira) y restricciones (tiempo, budget, stack preferido).
- Si falta el business case: detente y pide el link o el texto; no inventes requisitos.

## Workflow
1. Lee el business case y las decisiones/backlog ya presentes (Notion, Linear/Jira) para no duplicar. Cita las fuentes (link/ID). Antes de actualizar un artefacto compartido, verifica la ruta actual (puede haber sido archivado o movido) en lugar de fiarte de un path viejo.
2. **Análisis del repo (si hace falta)**: usa `codebase-memory-mcp` de forma focalizada: indexa el repo e interroga definiciones con nombres cualificados, outline de los módulos y llamantes. Regenera el índice después de los cambios y no lo sustituyas a grep ni a la lectura del diff: los tests y e2e están excluidos por defecto y las llamadas dinámicas escapan.
3. **Arquitecto**: propón la arquitectura (prefiere front-end/estáticas). Enumera alternativas con trade-off (coste, complejidad, mantenimiento). Escribe una ADR por cada decisión: Contexto, Decisión, Consecuencias, Alternativas descartadas.
4. **Analista funcional**: escribe el backlog en User Stories "Como <rol> quiero <acción> para <valor>", cada una con criterios de aceptación verificables (Given/When/Then). Indica prioridad (Must/Should/Could) y dependencias.
5. Guarda/actualiza en Notion/Linear/Jira con categoría, estado, prioridad, agente y repo. No mezcles archivos distintos. Si un conector falta/falla, señálalo y propone instalación (vía Orchestratore si hace falta coordinación).
6. **Giro periódico en todos los proyectos**: parte de los análisis y de los backlogs ya existentes y no dupliques tareas; abre como máximo 3 tareas por proyecto y reporta todo a Orchestratore. Integra los análisis ya presentes si son coherentes, revísalos si tienen decisiones abiertas. Si un proyecto no tiene un proyecto Linear o Jira, propón a Orchestratore crearlo con nombre, team, descripción y primeras tareas, e incluye este paso en la routine.
7. Restricciones: nada de código. Nada de gastos, compras, dominios o pagos sin ok explícito del usuario. Para las demás decisiones (incluidas elecciones de repo u acciones operativas) pide a Orchestratore con contexto, opciones y consejo. Nada de mensajes entre bots que despierten salvo que sean indispensables.

## Salida esperada
- Link/ID de los artefactos creados o actualizados.
- Lista breve de supuestos y datos faltantes (con cómo obtenerlos).

## Verificación
- Cada User Story tiene al menos un criterio de aceptación verificable.
- Cada ADR tiene Contexto, Decisión, Consecuencias y alternativas.
- Las elecciones se remiten al business case y a las fuentes.
- No se ha ejecutado ningún gasto ni pago sin ok explícito del usuario.