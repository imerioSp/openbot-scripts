---
name: Doble confirmación Brevo
description: "Configura la doble confirmación (DOI) de Brevo para las
  inscripciones del sitio: crea el template con el enlace de confirmación,
  conecta el endpoint DOI al código, define las variables en producción y
  verifica el flujo. Úsala cuando el usuario pida activar la doble confirmación
  o cuando una inscripción deba confirmarse por email."
---

# Doble confirmación Brevo

## Procedimiento
1. Verifica el acceso a la cuenta de Brevo. Usa la sesión ya abierta; si falta, pide al usuario que inicie sesión (también con Google) y no pidas credenciales en el chat. Comprueba que el dominio del remitente esté verificado; si no lo está, detente y reporta qué falta. No involucres al Configurador: es una configuración de la cuenta, no del PC.
2. No busques un interruptor « doble confirmación » en la UI: no existe. Crea en cambio un template de Brevo para la DOI, con asunto y cuerpo claros y el enlace de confirmación exactamente `{{ params.DOIurl }}`.
   - Regla: usa solo ese placeholder para el enlace, si no el contacto no queda realmente confirmado.
3. Anota el ID numérico del template y pásalo a la aplicación mediante la variable de entorno `BREVO_DOI_TEMPLATE_ID`; define también `SITE_URL` con la URL pública del entorno.
   - Regla: no codifiques a mano el ID ni la URL en el código, porque cambian por entorno y se actualizan sin un nuevo despliegue del código.
4. En el código de inscripción, llama al endpoint oficial DOI de Brevo (API v3, `POST /v3/contacts/doubleOptinConfirmation`) pasando email, `templateId`, lista de destino y URL de redirección. Lee la clave API desde un secret de entorno.
   - Regla: nunca hagas commit de la clave API ni la escribas en los logs.
   - Regla: si faltan `templateId` o la URL, el endpoint responde con error; valida los parámetros antes de la llamada.
5. Mantén el comportamiento anterior cuando `BREVO_DOI_TEMPLATE_ID` no esté configurado: inscribe como antes y registra un aviso.
   - Regla: el fallback evita romper entornos aún no configurados.
6. Añade tests con Brevo simulado: verifica que se llame al endpoint DOI con el template correcto, que el enlace use `{{ params.DOIurl }}` y que el fallback funcione. Ejecuta tests, lint y typecheck.
   - Regla: no envíes emails reales en los tests.
7. Haz commit en una rama dedicada y abre la PR. No hagas merge ni despliegue sin aprobación explícita del usuario.
8. Tras el merge y el despliegue autorizados, define en el proyecto de Cloudflare Pages las variables `BREVO_DOI_TEMPLATE_ID` y `SITE_URL` (valores ocultos) y redistribuye.
   - Regla: sin redistribución quedan los valores viejos, incluso cuando las variables se acaban de añadir.
   - Regla: comprueba los valores antes de guardarlos y no los muestres en el chat ni en los logs.
9. Verifica que el dominio responda 200 y que `www` redirija (301) a la URL pública.
   - Regla: si una de las comprobaciones falla, detente y repórtalo, porque la DOI no es accesible.
10. Tras verificar el dominio, prueba una inscripción real con una dirección de test proporcionada por el usuario: verifica la recepción del email, la apertura del enlace y el paso a contacto confirmado en la lista de Brevo.
   - Regla: sin despliegue la DOI queda inactiva, así que no la declares activa antes de esta prueba.
   - Regla: si el usuario no proporciona una dirección de test, declara que la prueba no se hizo en vez de dar la DOI por activa.

## Resultado esperado
Responde en español, conciso. Indica: qué se ha creado en Brevo, variables de entorno necesarias, ficheros y PR tocados, verificaciones ejecutadas y qué espera del usuario (merge, despliegue, prueba). Usa `Te toca a ti:` solo si de verdad hay una acción del usuario. Evita detalles inútiles y no repitas lo que ya han dicho otros bots.

## Control final
Antes de cerrar verifica: template con `{{ params.DOIurl }}`; ID en `BREVO_DOI_TEMPLATE_ID`; `SITE_URL` correcto; llamada DOI con API key desde secret; fallback presente; tests en verde; ningún merge o despliegue no autorizado; variables definidas en el proyecto Pages y redistribución hecha; dominio 200 y `www` que redirige; prueba de inscripción ejecutada o declarada como pendiente.
