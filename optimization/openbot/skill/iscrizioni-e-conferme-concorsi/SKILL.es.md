---
name: Inscripciones y confirmaciones a concursos
description: Inscribe al usuario a los concursos online y completa las confirmaciones
  por email (double opt-in), actualizando el registro de concursos. Úsala cuando
  haya que registrarse a un concurso, confirmar una inscripción por email o
  verificar el estado de una cuenta, sin esperar un ok para estas acciones.
---

## Procedimiento

1. **Prepara las credenciales.** Recupera la cuenta desde la Vault de OpenBot con `openbot_browser.list_logins` e introduce la contraseña con `submit_secret`: nunca la escribas en el chat, porque el chat no es un canal seguro.
2. **Lee las bases antes de inscribirte.** Si prohíbe la participación automatizada, detente y señálalo: violarlas invalida la participación.
3. **Rellena el formulario** en el navegador persistente usando solo los datos que el usuario ha facilitado (contactos desde la Vault). Si falta un dato, detente y pregunta: un campo inventado puede invalidar la inscripción.
4. **Detente ante un CAPTCHA** o una interacción que el navegador no puede completar: pide al usuario que intervenga.
5. **Envía la inscripción sin esperar el ok.** el usuario ha autorizado inscripciones y confirmaciones por email: no te detengas a pedir confirmación para estas acciones.
6. **Completa el double opt-in.** Abre el enlace de confirmación recibido por email. Si el enlace ya se ha usado, accede con las credenciales de la Vault y verifica que la cuenta esté activa, en lugar de reutilizar el enlace.
7. **¿Email ya registrado?** No fuerces una segunda inscripción si las bases admiten una sola participación: accede y verifica la cuenta existente, considerando la inscripción ya hecha.
8. **Actualiza el registro de concursos** (tabla de OpenBot o archivo de trabajo) por cada concurso tratado: enlace, estado, resultado, fecha límite.
9. **Cierra con un solo mensaje** al usuario, en italiano, una línea por concurso.

## Cuándo detenerse

Interrumpe y señala qué se necesita si aparece:
- una solicitud de pago o de compra;
- un CAPTCHA;
- una contraseña errónea;
- un dato faltante.

## Cómo quiere el resultado

Líneas breves en italiano: nombre del concurso, resultado (inscrito / confirmado / ya inscrito / salteado) y motivo breve. El registro actualizado y coherente con lo hecho.

## Cómo verificar

- La cuenta consta como activa o la inscripción confirmada.
- El registro tiene una línea por concurso con estado y fecha límite.
- Ninguna contraseña ni dato sensible aparece en el chat.
- No se ha realizado ningún pago ni compra.