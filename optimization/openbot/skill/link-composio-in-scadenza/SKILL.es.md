---
name: Link Composio en caducidad
description: "Gestiona los links de conexión Composio caducados o perdidos: reutiliza la conexión existente, si hace falta genera una nueva y la verifica. Úsala cuando un link connect.composio.dev ya no funciona o una cuenta no aparece conectada."
---

# Link Composio en caducidad

## Resultado

La cuenta está conectada y verificada, o sabes exactamente qué falta. Los links son de un solo uso y caducan en pocos minutos: no los conserves ni los reenvíes iguales.

## Procedimiento

1. Antes de generar nada, comprueba si la conexión ya existe: `COMPOSIO_SEARCH_TOOLS` sobre la acción a realizar y verificación de la cuenta activa.
2. Si la conexión está, úsala. Un link caducado no significa que la cuenta esté desconectada.
3. Si falta de verdad, llama a `COMPOSIO_MANAGE_CONNECTIONS` para el toolkit correcto y obtén un link nuevo.
4. Entrega un solo link a la vez, diciendo para qué cuenta sirve y que caduca en pocos minutos.
5. Cuando el usuario dice «hecho», verifica que la conexión conste activa con una llamada mínima real.
6. Si el link caduca de nuevo, genera otro sin repetir la misma acción fallida.
7. Con varias cuentas del mismo servicio, distingue por dirección y conecta solo la que la tarea nombra.

## Restricciones

- No pidas ni reportes claves o contraseñas en el chat.
- No uses Composio para GitHub cuando existe el servidor MCP GitHub, salvo la excepción de PR Approver.
- No declares conectada una cuenta sin una llamada de verificación correcta.

## Verificación

Una llamada real a la herramienta con esa cuenta responde sin error de autenticación.