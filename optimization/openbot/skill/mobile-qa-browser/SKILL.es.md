---
name: QA mobile navegador
description: Prueba una web app en navegador en viewports móviles (iPhone 14 y Pixel 7) y en plegables (Android e iPhone), con matriz de resultados y evidencias. Úsalo para la QA mobile en preview/staging, para controlar layout, menús, formularios, enlaces, consola y accesibilidad básica.
---

# QA mobile navegador

## Cuándo usarlo
- Antes de un go-live o después de un despliegue, para verificar una web app en móvil.
- En una ronda de QA semanal en varios proyectos (matriz de resultados por proyecto).
- Cuando hace falta saber si una página se rompe en un viewport pequeño, si un menú o un formulario funcionan en táctil, y si el contraste o los targets táctiles cumplen la norma.

Solo entornos de test o staging. Nunca producción. Si un test puede crear datos reales, detente y señalalo.

## Perfiles (px CSS, supuesto aproximado si no está verificado)
Clásicos:
- iPhone 14: 390x844, deviceScaleFactor 3
- Pixel 7: 412x915, deviceScaleFactor 2.625

Plegables (siempre, además de los clásicos):
- Galaxy Z Fold6 cerrado 323x792; abierto 619x720
- Galaxy Z Flip6 393x960
- Pixel 10 Pro Fold abierto 692x717
- iPhone Duo cerrado ~466x678; abierto ~626x890 (derivados de la resolución nativa/3, no verificados)

En el report indica siempre qué plegables has probado y si son exactos o aproximados. Si un perfil es desconocido, decláralo.

## Herramientas
- `openbot_browser.open` para abrir la página; una pestaña por dispositivo.
- `set_environment` con width, height y deviceScaleFactor: solo cambia el viewport, el esquema de colores y el reduced motion, no el user agent ni el motor.
- `snapshot` + `click`/`type`/`press`/`scroll` para las acciones; `run_script` para secuencias conocidas; `evaluate` para controles puntuales (overflow, elementos tapados o truncados, target <44 px, errores JS). Prefiere evaluate/run_script a más snapshot: un snapshot por paso.
- `achander` (/data/.local/bin/achander) para contraste y auditoría WCAG 2.2 rápida: `achander pair "#999" "#fff"` para un contraste, `achander audit --file pagina.html` o `--url https://...` para una página. Complementa axe-core y Lighthouse.
- `screenshot` con `save: true` para las evidencias.

## Controles
1. Layout: overflow horizontal, elementos tapados o truncados, texto y CTA utilizables.
2. Menús: apertura/cierre, anclas, funcionamiento en táctil.
3. Formularios: label, campos, errores, envío sin datos reales.
4. Enlaces: alcanzabilidad y destinos (nada de enlaces muertos ni redirecciones inesperadas).
5. Consola: errores y warning nuevos.
6. Accesibilidad básica: `lang`, H1, imágenes con alt, contraste (`achander`), target táctil >=44 px, orden de tabulación.

## Output
Matriz: `perfil | resultado (pass/fail/por verificar) | problema | evidencia`. Distingue verificado y sospechoso. Guarda de inmediato en `/data/OpenBot/Shared/giro-test-settimanale/<proyecto>-mobile-qa.md`.

## Límites que hay que declarar
- Es Chromium: ni Safari/WebKit ni un dispositivo real. `set_environment` no cambia el user agent ni el motor. Para Safari verdadero hace falta WebKit (ver la skill `emulazione-safari-iphone`), y aun así no es el Safari iOS real.
- No se cubren táctil, gestures, permisos ni comportamientos iOS nativos.
- Device farm de pago o emulador Android: propónlos solo al usuario, no los uses sin ok.

## Tiempos y reglas de la ronda
- Máximo 10 minutos por proyecto; luego cierra las pestañas y pasa al siguiente.
- Página que no responde en 30 s: cierra la pestaña, marca «no alcanzable» y sigue.
- Un proyecto bloqueado no detiene la ronda.
- Salta los proyectos cuya matriz de hoy ya esté completa (retoma tras interrupción).
- No pidas confirmaciones ni esperes input.
- Si un test crea datos reales: detente y señalalo.