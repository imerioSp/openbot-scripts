---
name: Verificación visual headless
description: Realiza una verificación visual (screenshot, layout, clic) en ejecuciones
  automáticas cuando el navegador headless está ausente. Úsala en rutinas o jobs sin
  usuario, cuando hace falta revisar una página pero se señala « ningún navegador
  headless disponible ».
---

# Verificación visual headless

Objetivo: revisar de verdad una página en una ejecución automática, o decir claramente que
no ha sido posible.

## Antes de rendirte

1. Busca los navegadores ya presentes en la máquina: `ls /data/OpenBot/Shared/ms-playwright` y `which google-chrome chromium chromium-browser`.
2. Fija la ruta compartida en vez de descargar de nuevo:
   `export PLAYWRIGHT_BROWSERS_PATH=/data/OpenBot/Shared/ms-playwright`
   Si Playwright está instalado, reintenta con `npx playwright screenshot <url> out.png` o un script breve.
3. En una sesión interactiva prefiere los tool `openbot_browser` (open, snapshot, screenshot): tienen el perfil ya accesible.
4. En una rutina sin navegador: prueba la línea de comandos; si aún falta, para en una verificación estática (HTML/CSS, enlaces, texto) y declara que la verificación visual no se ha hecho.

## Reglas

- No instales navegadores ni paquetes en una rutina sin aprobación: es una descarga grande.
- No digas « página verificada » si no tienes un screenshot o un DOM real.
- Guarda el screenshot en un fichero con ruta clara y adjunta el fichero al informe cuando puedas.
- Un error de sandbox o de certificado se reporta, no se salta.

## Verificación

- El fichero del screenshot existe, se abre y muestra la página esperada.
- El informe dice: URL, lo que se veía, fichero del screenshot, o el motivo exacto por el que no ha sido posible.
