---
name: Conectores Notion, Linear y Jira
description: "Usar los conectores de Composio para leer y escribir en Notion, Linear y Jira cuando los conectores MCP directos no están expuestos o dan error, evitando bloquearse y respetando los formatos exigidos por Linear."
---

# Conectores Notion, Linear, Jira

## Procedimiento
1. Verifica los conectores MCP directos (Notion, Linear, Jira). Si no están expuestos o devuelven error, pasa a los conectores de Composio para leer y escribir (no te bloquees).
2. Antes de crear páginas de Notion o issues de Linear, comprueba los nombres exactos de los campos requeridos por el schema del tool. No uses `title` para `notion_create_pages` (campo desconocido).
3. Linear: usa solo etiquetas ya existentes. Recupera primero las etiquetas disponibles del equipo y reutilízalas; `addLabels` falla si una no existe.
4. Linear: pasa `teamId` como UUID (un identificador corto/nombre no se acepta).
5. Linear: para los colores usa solo valores hexadecimales.
6. Si un tool MCP no está disponible en la sesión, guarda los deliverables en `Shared` como borrador listo e importa/publica vía Composio, sin esperar.
7. Cuando notifies a otros bots: un solo mensaje por bot, regla de Composio, `priority false`, ninguna solicitud de respuesta.

## Gestión de errores
- Error de validación (`unknown field`, `teamId must be a UUID`, `color must be a hexadecimal color`, etiqueta no encontrada): corrige el campo y reintenta una vez; si persiste, reporta el error exacto y el payload usado.
- Nunca inventes IDs/slugs/temas: vuélvelos a leer del schema o del resultado anterior.

## Verificación
- Ningún error de validación en los campos anteriores.
- Páginas/issues creadas o actualizadas y enlace o ID anotado en el deliverable.
- Un solo mensaje enviado por bot (si es necesario).
