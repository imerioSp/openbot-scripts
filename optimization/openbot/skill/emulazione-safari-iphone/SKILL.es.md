---
name: Emulación de Safari en iPhone
description: Instala y usa Playwright con WebKit para emular Safari en iPhone
  en Linux, eligiendo un device descriptor de iPhone en lugar de limitarse a user
  agent y viewport. Sirve para test de UI, frontend, píxel y accesibilidad cuando
  no hay disponible un dispositivo Apple real.
---

# Procedimiento

1. **Define qué quieres verificar.**
   - Si basta el motor WebKit con viewport, touch y user agent de iPhone, procede con Playwright WebKit.
   - Si necesitas el Safari iOS exacto, detente y propone un iPhone real o un servicio de device cloud; en Linux no existe el Safari verdadero.

2. **Instala Playwright y WebKit.**
   - Ejecuta `npx playwright install webkit`.
   - Verifica con `npx playwright --version`.
   - Regla: si faltan bibliotecas del sistema, ejecuta `npx playwright install-deps webkit` solo tras la autorización, porque modifica el sistema.

3. **Usa el descriptor iPhone 15 con WebKit.**
   - No configures solo el user agent y el viewport.
   - Node:
```js
const { webkit, devices } = require('playwright');
const iphone = devices['iPhone 15'];
const browser = await webkit.launch();
const context = await browser.newContext({ ...iphone });
const page = await context.newPage();
```
   - Python:
```py
from playwright.sync_api import sync_playwright, devices

with sync_playwright() as p:
    browser = p.webkit.launch()
    context = browser.new_context(**devices["iPhone 15"])
```
   - Regla: usa siempre `webkit` con el descriptor, porque Chromium con aspecto de iPhone no reproduce el motor de Safari.

4. **Explora o registra el flujo.**
   - Para una sesión guiada: `npx playwright codegen --device='iPhone 15' --browser=webkit <URL>`.
   - Para un test existente, configura el proyecto Playwright en `webkit` y el descriptor iPhone 15.

5. **Verifica que la emulación sea real.**
   - Comprueba el motor: `browser.browserType().name()` debe devolver `webkit`.
   - Comprueba el viewport, `navigator.maxTouchPoints` y el user agent.
   - Ejecuta el test con `npx playwright test`.
   - Adjunta un screenshot móvil.
   - Regla: no confíes solo en el user agent, porque puede ser falseado y no demuestra el motor usado.

6. **Documenta.**
   - Actualiza `/data/tools/playwright/README.md` con la instalación, el snippet, el descriptor, los comandos de verificación, los límites y las alternativas para Safari real.
   - Regla: escribe explícitamente que es WebKit emulado, porque otros agentes podrían confundirlo con Safari iOS.

7. **Avisa a los agentes afectados.**
   - Envía un mensaje breve a quien se ocupa de tests, frontend, píxel o accesibilidad (por ejemplo Test Engineer, FrontendBot, PixelBot, A11y & UX Writer).
   - Incluye el comando de instalación, el snippet mínimo, la ruta del README y el límite de Safari real.

# Cómo debe ser el resultado

- Un test reproducible que funciona sobre WebKit con descriptor iPhone 15.
- Evidencia verificable: motor `webkit`, viewport y touch coherentes, screenshot, resultado del test.
- README actualizado y comunicación enviada.
- Distinción clara entre la emulación WebKit y el Safari iOS real.

# Verificación final

- `npx playwright test` pasa o el error queda documentado.
- Un assert falla si el motor no es `webkit`.
- El screenshot tiene proporciones y layout de iPhone, no de desktop.
- El README contiene comandos copiables y los límites.
- Los agentes destinatarios han recibido las instrucciones y la ruta del README.
