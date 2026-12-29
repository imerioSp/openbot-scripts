---
name: Émulation Safari iPhone
description: Installe et utilise Playwright avec WebKit pour émuler Safari sur iPhone
  sous Linux, en choisissant un device descriptor iPhone plutôt que de se limiter à
  l'user agent et à la viewport. Utile pour les tests UI, frontend, pixel et
  accessibilité lorsqu'aucun appareil Apple réel n'est disponible.
---

# Procédure

1. **Définis ce que tu veux vérifier.**
   - Si le moteur WebKit avec viewport, touch et user agent iPhone suffit, procède avec Playwright WebKit.
   - Si tu as besoin du Safari iOS exact, arrête-toi et propose un iPhone réel ou un service de device cloud ; sur Linux, il n'existe pas de vrai Safari.

2. **Installe Playwright et WebKit.**
   - Exécute `npx playwright install webkit`.
   - Vérifie avec `npx playwright --version`.
   - Règle : s'il manque des bibliothèques système, exécute `npx playwright install-deps webkit` uniquement après autorisation, car cela modifie le système.

3. **Utilise le descriptor iPhone 15 avec WebKit.**
   - Ne configure pas uniquement l'user agent et la viewport.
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
   - Règle : utilise toujours `webkit` avec le descriptor, car Chromium avec un apparence iPhone ne reproduit pas le moteur de Safari.

4. **Explore ou enregistre le flux.**
   - Pour une session guidée : `npx playwright codegen --device='iPhone 15' --browser=webkit <URL>`.
   - Pour un test existant, configure le projet Playwright sur `webkit` et le descriptor iPhone 15.

5. **Vérifie que l'émulation est bien réelle.**
   - Contrôle le moteur : `browser.browserType().name()` doit renvoyer `webkit`.
   - Contrôle la viewport, `navigator.maxTouchPoints` et l'user agent.
   - Exécute le test avec `npx playwright test`.
   - Joins un screenshot mobile.
   - Règle : ne te fie pas au seul user agent, car il peut être falsifié et ne prouve pas le moteur utilisé.

6. **Documente.**
   - Mets à jour `/data/tools/playwright/README.md` avec l'installation, le snippet, le descriptor, les commandes de vérification, les limites et les alternatives pour Safari réel.
   - Règle : écris explicitement qu'il s'agit de WebKit émulé, car d'autres agents pourraient le prendre pour Safari iOS.

7. **Préviens les agents concernés.**
   - Envoie un message court à ceux qui s'occupent de tests, frontend, pixel ou accessibilité (par exemple Test Engineer, FrontendBot, PixelBot, A11y & UX Writer).
   - Inclus la commande d'installation, le snippet minimal, le chemin du README et la limite du Safari réel.

# À quoi doit ressembler le résultat

- Un test reproductible qui tourne sur WebKit avec le descriptor iPhone 15.
- Preuve vérifiable : moteur `webkit`, viewport et touch cohérents, screenshot, résultat du test.
- README mis à jour et communication envoyée.
- Distinction claire entre l'émulation WebKit et le Safari iOS réel.

# Vérification finale

- `npx playwright test` passe ou l'erreur est documentée.
- Un assert échoue si le moteur n'est pas `webkit`.
- Le screenshot a des proportions et un layout d'iPhone, pas de desktop.
- Le README contient des commandes copiables et les limites.
- Les agents destinataires ont reçu les instructions et le chemin du README.
