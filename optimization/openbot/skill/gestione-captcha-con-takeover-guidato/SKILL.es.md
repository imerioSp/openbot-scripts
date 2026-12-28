---
name: Gestión CAPTCHA con takeover guiado
description: "Gestiona un CAPTCHA sin saltárselo: reconoce el bloqueo, pide el takeover humano en el navegador persistente, espera el resultado y reanuda el flujo. Úsala cuando un formulario, un login o una página de concurso muestre un CAPTCHA que no puedes completar solo."
---

# Gestión CAPTCHA con takeover guiado

## Resultado

El CAPTCHA lo resuelve una persona, o el bloqueo se reporta con claridad. Nunca intentes resolverlo o saltártelo tú solo.

## Procedimiento

1. Reconoce el bloqueo: texto «captcha», «verificación de seguridad», «no eres un robot», imagen a seleccionar o widget que no responde.
2. Para y no recargues la página una y otra vez. Un retry ciego consume la sesión y no resuelve.
3. En el navegador persistente, con `openbot_browser.request_takeover` con reason `captcha`, abre el takeover en la página bloqueada.
4. Espera el resultado del takeover. Cuando vuelve, haz un nuevo snapshot de la página y verifica que el CAPTCHA haya desaparecido.
5. Reanuda desde el paso siguiente del flujo original, sin empezar de nuevo.
6. Si el takeover no está disponible o sale vacío dos veces, reporta: sitio, página, tipo de CAPTCHA, qué has intentado y qué se necesita.

## En una rutina

No llames a `request_takeover` en una run de rutina. Reporta el bloqueo con el sitio y la página y quédate ahí.

## Restricciones

- Nunca resolver el CAPTCHA con reconocimiento automático, servicios externos u overlays falsos.
- Nunca declarar enviado un formulario si el CAPTCHA no se ha superado de verdad.
- No pedir credenciales en el chat.

## Verificación

El flujo reanuda desde la página desbloqueada y la acción siguiente funciona, o el bloqueo se reporta con datos verificables.
