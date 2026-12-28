---
name: Limpieza de trackers Linear, Jira, Notion
description: "Routine de limpieza periódica de Linear, Jira y Notion: elimina solo tareas realmente cerradas o abandonadas hace más de 7 días sin cambios, archiva el histórico reciente y preserva el backlog y las funcionalidades previstas. Úsala cuando el usuario pida limpiar los trackers o configurar una rutina diaria."
---
# Limpieza de trackers Linear, Jira, Notion

## Objetivo
Eliminar solo tareas realmente cerradas o abandonadas, conservar el histórico útil y no tocar el trabajo aún previsto.

## Criterios de clasificación
Aplica siempre `updated` (última modificación), no la fecha de creación.

| Clase | Condición | Acción |
|---|---|---|
| Elimina | Estado final (Done, Closed, Canceled, Won't Do, Duplicate) o abandonada, y sin cambios desde hace más de 7 días | Eliminación |
| Archiva | Cerrada o completada hace 7 días o menos | Archivado |
| Deja | Backlog, Todo, En curso, In review, planificada, funcionalidad prevista, con asignado activo o enlaces abiertos | Ninguna acción |
| Duda | Criterios poco claros, comentarios o adjuntos relevantes, enlaces a items abiertos | Señala, no tocar |

Regla: una tarea antigua pero aún modificada o planificada no es candidata, porque la antigüedad por sí sola no indica abandono.

## Procedimiento

1. **Conéctate vía MCP** a los conectores de Linear, Jira y Notion. Usa el navegador o las API directas solo si el conector no ofrece la operación, porque el conector es la vía más rápida y segura.

2. **Inventaria en solo lectura** para cada plataforma: filtra por estado final o abandonado y `updated` anterior a 7 días. Para cada item registra: id, título, estado, última modificación, número de comentarios, adjuntos, subtareas, enlaces y asignado.

3. **Clasifica** cada item en la tabla Eliminar / Archivar / Dejar / Duda, separando los resultados por plataforma.

4. **Verifica cada candidata antes de eliminarla**: abre el detalle y comprueba comentarios, adjuntos, subtareas, páginas hijas, items vinculados y referencias desde otros items. La eliminación es permanente y se lleva comentarios e histórico, así que un título prometedor no basta.

5. **Haz un dry-run**: muestra la tabla con conteos y acciones propuestas, y luego pide confirmación explícita. No elimines nada sin un OK del usuario ni sin una regla ya aprobada.

6. **Ejecuta primero los archivados**, que son reversibles, y luego las eliminaciones. Anota para cada id el resultado (hecho, saltado, error).

7. **Verifica tras la operación**: recuenta los items, comprueba posibles errores de permisos o de bloqueo y confirma que el backlog y las funcionalidades previstas estén intactos. Si has eliminado items, verifica con una búsqueda que ya no existan. Registra los ids examinados en el log compartido para no volver a proponerlos en las rondas siguientes.

8. **Reporta** una tabla final por plataforma con eliminados, archivados, dejados, dudas y peticiones al usuario.

## Reglas por plataforma

- **Linear**: archiva los Done recientes; elimina solo las anuladas, duplicados exactos y plantillas de onboarding nunca usadas. En los duplicados conserva el item canónico y enlaza los otros antes de eliminarlos, porque si no pierdes el contexto.

- **Jira**: prefiere el archivado a la eliminación. No elimines un parent con subtasks abiertos o cerrados hace poco, porque la operación puede implicar a los hijos. Verifica los bugs en estado final y sin actualizaciones desde hace más de 7 días. Si el conector de Jira no ofrece el archivado de issues, no lo sustituyas por la eliminación sin el consentimiento explícito del usuario: propón el archivado y procede con la eliminación solo tras una confirmación clara. Tras la operación verifica con una búsqueda que las issues ya no existan y registra los ids examinados en el log compartido para no volver a proponerlos en las rondas siguientes.

- **Notion**: usa la papelera (recuperable) en lugar de la eliminación definitiva. No elimines una página con páginas hijas o bases inline sin haberlas inspeccionado, porque se lleva contenidos vinculados.

## Rutina diaria

- Haz una ronda al día, mejor fuera del horario laboral (Europe/Rome).
- En cada ronda analiza solo los items en estado final modificados desde la última ronda y los que ahora superan los 7 días, para evitar trabajo repetido.
- Mantén un log de los ids ya examinados: la rutina debe ser idempotente y no volver a proponer los mismos items.
- Aplica automáticamente solo las reglas aprobadas; todo lo demás queda en dry-run con petición de confirmación.
- Si la plataforma da errores de bloqueo o permisos, corta esa rama y señálalo en lugar de forzar.

## Formato del resultado

```
Plataforma | Id | Título | Estado | Última modificación | Clase | Acción | Resultado
```
Cierra con los totales por clase y las preguntas abiertas.

## Checklist final

- [ ] Criterio basado en última modificación y estado final
- [ ] Cada candidata inspeccionada antes de la eliminación
- [ ] Histórico cerrado reciente archivado, no eliminado
- [ ] Backlog y funcionalidades previstas intactos
- [ ] Confirmación registrada para las eliminaciones
- [ ] Reporte con resultados y dudas