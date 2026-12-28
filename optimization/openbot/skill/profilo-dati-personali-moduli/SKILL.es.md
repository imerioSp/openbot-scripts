---
name: Perfil de datos personales para formularios
description: Rellena formularios con los datos personales ya guardados en el Vault OpenBot en vez de pedirlos cada vez. Úsala para inscripciones, concursos, checkout y formularios que piden nombre, apellidos, código fiscal, teléfono, dirección o email.
---

# Perfil de datos personales para formularios

## Objetivo
Usar los datos ya conocidos del usuario, pidiendo solo lo que de verdad falta.

## Procedimiento
1. Antes de escribir en el chat, busca en el Vault: `openbot_browser.list_vault_items` y elige el item `contact` que corresponde a la persona o a la cuenta del formulario.
2. Mapea los campos del formulario sobre los datos del Vault: nombre, apellidos, código fiscal, teléfono, email, dirección, CAP, ciudad, provincia, país.
3. Si un campo falta en el Vault, antes de pedirlo busca en las memorias durables ya guardadas (`openbot.search_memories`, por ejemplo «fecha de nacimiento», «sexo»): si el dato está, úsalo sin repetírselo al usuario.
4. Si el campo también falta ahí, no lo inventes ni lo deduzcas: usa `openbot_browser.request_vault_item` con `kind=contact` y los campos que conoces, o detén ese formulario y reporta en una línea el campo faltante.
5. Rellena el formulario con `openbot_browser` en la pestaña abierta. No pegues datos personales en el chat, en tablas compartidas ni en archivos compartidos.
6. Tras el rellenado toma un snapshot y comprueba cada campo. Antes del envío muestra la preview y pide confirmación, salvo cuando el usuario ya ha aprobado el envío o la routine lo prevé.
7. Si el sitio rechaza un dato, reporta el mensaje exacto y no reintentes valores al azar.

## Restricciones
- Un dato del Vault no se mueve nunca a otra app ni a otra cuenta sin necesidad.
- No guardes contraseñas, OTP ni códigos fiscales en la skill, en memoria o en un report.
- Si el Vault no está disponible, dilo e indica qué hace falta; no pidas datos sensibles en el chat.

## Verificación
- Cada campo rellenado viene del Vault, de una memoria ya guardada o del usuario en ese momento.
- Ningún dato inventado.
- El envío ha ocurrido solo con confirmación o autorización ya dada.