---
name: Giocate diarias concursos
description: Realiza las jugadas diarias gratuitas en los concursos con el navegador persistente OpenBot, sin compras, gestiona los CAPTCHA con el navegador takeover y las confirmaciones por email, y reporta los resultados en el chat. Úsala cuando haya calendarios o sorteos que jugar cada día.
---

## Procedimiento

1. Abre `openbot_browser` en la sesión persistente y recupera las credenciales con `list_logins`; inicia sesión con `submit_secret`. Nunca escribas contraseñas, OTP ni datos sensibles en el chat.
2. Lee el reglamento del concurso, si está disponible, para conocer el límite de jugadas y los requisitos de participación.
3. Abre cada sitio de la lista diaria y verifica si hay una jugada disponible: para los calendarios abre el día corriente y lanza el juego; para los sorteos comprueba que el botón de juego esté activo.
4. Haz una sola jugada por sitio. Si el botón está desactivado o el límite ya está alcanzado, marca `già giocato` y no fuerces en ningún modo.
5. Omite los concursos que exigen follow, like, comentario, DM o Story en Instagram o Facebook.
6. No pagues, no compres, no actives nuevas newsletters ni modifiques los consentimientos de marketing.
7. Si aparece un CAPTCHA, párate en ese sitio y pide al usuario resolverlo con el navegador takeover en la pestaña indicada (tab_id o título): no intentes saltarlo, porque la sesión sigue en el navegador y el usuario ve la misma página. En cuanto termine, toma un snapshot fresco de esa pestaña, reanuda desde el mismo punto sin recompilar desde cero, verifica el resultado y registralo.
8. Tras el envío, si se necesita una confirmación por email (double opt-in), avisa al usuario que debe clicar el enlace en su casilla de email y marca la inscripción como incompleta hasta que se confirme: sin ese clic, la inscripción sigue incompleta.
9. Si una contraseña es errónea o falta un dato, párate en ese sitio y reporta qué se necesita para continuar.
10. Rellena los formularios solo con los datos facilitados por el usuario (contactos del Vault OpenBot). No inventes ni deduzcas datos faltantes.
11. Antes del envío comprueba el screenshot/snapshot del formulario rellenado. Si la jugada está autorizada por la routine o por el usuario, procede sin pedir otra confirmación; párate solo por pago, compra, CAPTCHA, confirmación email, contraseña o dato faltante que solo el usuario tiene. Nunca pagues ni compres.
12. Envía los screenshots de los formularios rellenados y de los resultados directamente en el chat cuando sirvan para aclarar el resultado o un bloqueo.
13. Actualiza el registro de concursos (tabla OpenBot o archivo en la carpeta de trabajo) si existe, con enlace, estado, resultado y vencimiento.
14. Cierra con un solo mensaje en italiano: una línea por concurso con `vinto` / `non vinto` / `già giocato` / `saltato` / `in attesa di conferma email` / `bloccato` y el motivo breve. Si no hay nada que jugar, no escribas nada.

## Resultado esperado

- Un solo mensaje final en italiano, sintético, con una línea por concurso y el resultado.
- Screenshots de los resultados adjuntos en el chat cuando sean útiles.
- Ningún pago ni compra.
- Registro de concursos actualizado, si existe.
- Ningún dato sensible, contraseña o clave en el chat.
- Los CAPTCHA resueltos con el navegador takeover y las confirmaciones email rastreados hasta el cierre.

## Verificación

- Comprueba que cada concurso tenga una línea con resultado y motivo.
- Compara los resultados reportados con los screenshots y con el registro.
- Si un sitio está bloqueado, la línea debe indicar qué se necesita para desbloquearlo.
- Tras un CAPTCHA resuelto, comprueba haber tomado un snapshot fresco y haber registrado el resultado.
- Por cada double opt-in, comprueba que la inscripción esté marcada como incompleta hasta que el usuario confirme el clic en el email.
