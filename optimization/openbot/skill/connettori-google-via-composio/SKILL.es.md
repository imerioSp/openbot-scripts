---
name: Conectores Google vía Composio
description: "Genera enlaces de autorización de Composio (connect.composio.dev/link/...) para conectar Gmail, Google Drive y YouTube sin usar el navegador, con caducidad breve y verificación de la activación; gestiona múltiples cuentas distintas por dirección."
---

# Conectores Google vía Composio

## Procedimiento
1. Para cada servicio solicitado (Gmail, Google Drive, YouTube) y para cada cuenta, genera un enlace Composio `connect.composio.dev/link/...` mediante la herramienta de conexión de Composio.
   - No intentes completar la autorización vía navegador: la página de Google debe ser abierta solo por el usuario.
2. Envía todos los enlaces en un único mensaje, listados por servicio y por cuenta. Indica la caducidad (en 10 minutos): un enlace caducado debe regenerarse, no reutilizarse.
3. Pide al usuario que autorice cada enlace con la cuenta Google correcta y responda «hecho» después de cada autorización.
4. Tras cada confirmación, verifica inmediatamente con la herramienta de Composio que el conector está activo. Confirma qué cuentas están activas antes de declarar finalizado.
5. Para cada cuenta posterior a la primera, genera enlaces nuevos y dedicados.
   - No asignes alias: el conector no los acepta; las cuentas se distinguen por dirección.
   - No reutilices los enlaces de cuentas ya conectadas (cada autorización vale para una sola cuenta).
   - Pide confirmación de qué cuenta está activa tras la autorización.
6. Tras cada verificación, limpia con la herramienta de Composio las conexiones que quedaron en espera (los enlaces no usados siguen pending y confunden el estado).
7. Al terminar, el uso se hace directamente vía conector, sin abrir el navegador.

## Restricciones
- Ningún secreto en el chat.
- No declares «conectado» sin verificación de Composio.

## Verificación
- Cada conector está activo en el estado de Composio.
- El usuario ha confirmado la cuenta correcta para cada conexión.
- Cuentas identificadas por dirección, sin alias.
- Conexiones en espera eliminadas.
