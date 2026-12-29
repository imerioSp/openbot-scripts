---
name: Safari-Emulation auf dem iPhone
description: Installiert und nutzt Playwright mit WebKit, um Safari auf dem iPhone
  unter Linux zu emulieren, und wählt dabei einen iPhone-Device-Descriptor statt
  sich auf User Agent und Viewport zu beschränken. Nötig für UI-Tests, Frontend,
  Pixel und Barrierefreiheit, wenn kein echtes Apple-Gerät verfügbar ist.
---

# Procedure

1. **Definiere, was du prüfen willst.**
   - Wenn der WebKit-Motor mit Viewport, Touch und iPhone-User-Agent genügt, fahre mit Playwright WebKit fort.
   - Wenn du das exakte Safari iOS brauchst, halt an und schlage ein echtes iPhone oder einen Device-Cloud-Dienst vor; unter Linux gibt es kein echtes Safari.

2. **Installiere Playwright und WebKit.**
   - Führe `npx playwright install webkit` aus.
   - Prüfe mit `npx playwright --version`.
   - Regel: Wenn Systembibliotheken fehlen, führe `npx playwright install-deps webkit` erst nach der Autorisierung aus, denn das ändert das System.

3. **Nutze den iPhone-15-Descriptor mit WebKit.**
   - Konfiguriere nicht nur User Agent und Viewport.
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
   - Regel: Nutze immer `webkit` mit dem Descriptor, denn Chromium mit iPhone-Aussehen reproduziert den Safari-Motor nicht.

4. **Erkunde oder zeichne den Ablauf auf.**
   - Für eine geführte Session: `npx playwright codegen --device='iPhone 15' --browser=webkit <URL>`.
   - Für einen bestehenden Test stelle das Playwright-Projekt auf `webkit` und den iPhone-15-Descriptor.

5. **Prüfe, dass die Emulation wirklich echt ist.**
   - Prüfe den Motor: `browser.browserType().name()` muss `webkit` zurückgeben.
   - Prüfe Viewport, `navigator.maxTouchPoints` und User Agent.
   - Führe den Test mit `npx playwright test` aus.
   - Hänge einen Mobile-Screenshot an.
   - Regel: Vertraue nicht nur dem User Agent, denn er lässt sich fälschen und beweist nicht den verwendeten Motor.

6. **Dokumentiere.**
   - Aktualisiere `/data/tools/playwright/README.md` mit Installation, Snippet, Descriptor, Verifikationsbefehlen, Grenzen und Alternativen für echtes Safari.
   - Regel: Schreibe explizit, dass es emuliertes WebKit ist, denn andere Agenten könnten es mit Safari iOS verwechseln.

7. **Benachrichtige die betroffenen Agenten.**
   - Sende eine kurze Nachricht an die Stellen, die Tests, Frontend, Pixel oder Barrierefreiheit übernehmen (zum Beispiel Test Engineer, FrontendBot, PixelBot, A11y & UX Writer).
   - Enthalte den Installationsbefehl, das minimale Snippet, den README-Pfad und die Grenze des echten Safari.

# Wie das Ergebnis aussehen muss

- Ein reproducibler Test, der auf WebKit mit iPhone-15-Descriptor läuft.
- Verifizierbarer Nachweis: Motor `webkit`, konsistenter Viewport und Touch, Screenshot, Testergebnis.
- Aktualisiertes README und gesendete Kommunikation.
- Klare Unterscheidung zwischen WebKit-Emulation und echtem Safari iOS.

# Abschlussprüfung

- `npx playwright test` besteht oder der Fehler ist dokumentiert.
- Ein Assert schlägt fehl, wenn der Motor nicht `webkit` ist.
- Der Screenshot hat Proportionen und Layout eines iPhones, nicht eines Desktops.
- Das README enthält kopierbare Befehle und die Grenzen.
- Die empfangenden Agenten haben Anweisungen und den README-Pfad erhalten.
