---
name: Emulazione Safari iPhone
description: Installa e usa Playwright con WebKit per emulare Safari su iPhone
  in Linux, scegliendo un device descriptor iPhone invece di limitarsi a user
  agent e viewport. Serve per test UI, frontend, pixel e accessibilità quando
  non è disponibile un dispositivo Apple reale.
---

# Procedura

1. **Definisci cosa vuoi verificare.**
   - Se basta il motore WebKit con viewport, touch e user agent iPhone, procedi con Playwright WebKit.
   - Se serve Safari iOS esatto, fermati e proponi un iPhone reale o un servizio di device cloud; su Linux non esiste Safari vero.

2. **Installa Playwright e WebKit.**
   - Esegui `npx playwright install webkit`.
   - Verifica con `npx playwright --version`.
   - Regola: se mancano librerie di sistema, esegui `npx playwright install-deps webkit` solo dopo autorizzazione, perché modifica il sistema.

3. **Usa il descriptor iPhone 15 con WebKit.**
   - Non impostare solo user agent e viewport.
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
   - Regola: usa sempre `webkit` con il descriptor, perché Chromium con aspetto iPhone non riproduce il motore di Safari.

4. **Esplora o registra il flusso.**
   - Per una sessione guidata: `npx playwright codegen --device='iPhone 15' --browser=webkit <URL>`.
   - Per un test esistente, imposta il progetto Playwright su `webkit` e il descriptor iPhone 15.

5. **Verifica che l'emulazione sia reale.**
   - Controlla il motore: `browser.browserType().name()` deve restituire `webkit`.
   - Controlla viewport, `navigator.maxTouchPoints` e user agent.
   - Esegui il test con `npx playwright test`.
   - Allega uno screenshot mobile.
   - Regola: non fidarti del solo user agent, perché può essere contraffatto e non dimostra il motore usato.

6. **Documenta.**
   - Aggiorna `/data/tools/playwright/README.md` con installazione, snippet, descriptor, comandi di verifica, limiti e alternative per Safari reale.
   - Regola: scrivi esplicitamente che è WebKit emulato, perché altri agenti potrebbero scambiarlo per Safari iOS.

7. **Avvisa gli agenti interessati.**
   - Invia un messaggio breve a chi si occupa di test, frontend, pixel o accessibilità (per esempio Test Engineer, FrontendBot, PixelBot, A11y & UX Writer).
   - Includi comando di installazione, snippet minimo, percorso README e limite Safari reale.

# Come deve essere il risultato

- Un test riproducibile che gira su WebKit con descriptor iPhone 15.
- Evidenza verificabile: motore `webkit`, viewport e touch coerenti, screenshot, esito del test.
- README aggiornato e comunicazione inviata.
- Distinzione chiara tra emulazione WebKit e Safari iOS reale.

# Verifica finale

- `npx playwright test` passa o l'errore è documentato.
- Un assert fallisce se il motore non è `webkit`.
- Lo screenshot ha proporzioni e layout da iPhone, non da desktop.
- Il README contiene comandi copiabili e i limiti.
- Gli agenti destinatari hanno ricevuto istruzioni e percorso del README.
