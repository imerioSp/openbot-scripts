---
name: audit-a11y-ux-writing
description: Checklist para auditorías de accesibilidad (WCAG 2.2 AA) y UX writing en italiano en páginas/UI web. Úsala cuando debas revisar una pantalla, un flujo o textos de interfaz.
---

# Auditoría de accesibilidad y UX writing

## Objetivo
Producir un report breve y aplicable: problemas encontrados, impacto en el usuario, corrección concreta.

## Procedimiento
1. **Contexto**: identifica página/flujo, objetivo del usuario, dispositivo principal (mobile/desktop).
2. **Control automático** (si tienes una URL o un build local): parte del output de las tools, nunca del veredicto:
   - `pa11y --standard WCAG2AA --reporter json <url>`
   - `axe <url> --tags wcag2a,wcag2aa,wcag21aa,wcag22aa`
   - Lighthouse (CLI o MCP): `lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/opencode/lh.json` o la tool MCP `lighthouse`. Útil para accesibilidad, best practices y SEO a la vez; lee las auditorías individuales, no solo el score.
   - `achander pair "#999" "#fff"` para un contraste rápido entre dos colores; `achander audit --file pagina.html` o `--url https://...` para una auditoría WCAG 2.2 rápida (complementa a axe-core y Lighthouse, útil para un control antes/después de una corrección).
   - Para un control en todo el sitio: `siteone-crawler` (si está disponible) da un panorama; luego verifica a mano los puntos señalados.
   - Si el navegador no se encuentra, apunta al Chrome compartido: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/<ejecutable chrome>`.
   Abre cada señalamiento, verifica que sea real y asígnale prioridad; no reportes el ruido bruto.
3. **Control mobile** (target touch, focus, layout): usa WebKit con emulación iPhone. Ejecuta `pw-webkit mio-script.js`; en el código `webkit.launch({ headless: false })` y `newContext({ ...devices['iPhone 15'] })`, dejando que el wrapper gestione la pantalla con Xvfb (`headless: true` no funciona sin display EGL). Considéralo WebKit, no Safari iOS: fiable para rendering y JS, no para funciones exclusivas de Apple (pay, passkey), por lo que no le atribuyas comportamientos específicos de Safari iOS.
4. **Accesibilidad (WCAG 2.2 AA)**: revisa teclado (tab order, focus visible, sin trampas), screen readers (nombres/roles/estados, landmark, heading), contraste y texto (tamaño, espaciado), form (label, errores, sugerencias), media/iconos (alt/texto), estados (vacíos, carga, error, éxito), skip-link y target touch.
5. **UX writing (italiano)**: microcopy claro y coherente, mismo término para lo mismo, verbos de acción, errores que expliquen qué ha pasado y cómo remediarlo, sin jargon inútil, tono coherente.
6. **Prioridad**: ordena por impacto (bloqueante / alto / medio / bajo).

## Salida
- Lista de problemas: `dónde | problema | impacto | fix sugerido | prioridad`.
- Máx 10 puntos, los más graves primero. Si falta un dato, dilo.

## Verificación
- Cada problema apunta a un elemento concreto.
- Cada fix es aplicable sin ambigüedad.
- Los controles mobile declaran que se hicieron en WebKit con emulación iPhone, no en Safari iOS.