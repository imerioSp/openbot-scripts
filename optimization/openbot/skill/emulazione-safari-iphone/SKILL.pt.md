---
name: Emulação do Safari no iPhone
description: Instala e usa o Playwright com WebKit para emular o Safari no iPhone
  no Linux, escolhendo um device descriptor de iPhone em vez de se limitar ao user
  agent e ao viewport. Serve para testes de UI, frontend, pixel e acessibilidade
  quando não há um dispositivo Apple real disponível.
---

# Procedimento

1. **Defina o que quer verificar.**
   - Se basta o motor WebKit com viewport, touch e user agent de iPhone, siga com o Playwright WebKit.
   - Se precisa do Safari iOS exato, pare e proponha um iPhone real ou um serviço de device cloud; no Linux não existe o Safari verdadeiro.

2. **Instale o Playwright e o WebKit.**
   - Execute `npx playwright install webkit`.
   - Verifique com `npx playwright --version`.
   - Regra: se faltarem bibliotecas do sistema, execute `npx playwright install-deps webkit` apenas após autorização, porque altera o sistema.

3. **Use o descriptor iPhone 15 com WebKit.**
   - Não configure apenas o user agent e o viewport.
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
   - Regra: use sempre `webkit` com o descriptor, porque o Chromium com aparência de iPhone não reproduz o motor do Safari.

4. **Explore ou registre o fluxo.**
   - Para uma sessão guiada: `npx playwright codegen --device='iPhone 15' --browser=webkit <URL>`.
   - Para um teste existente, configure o projeto Playwright em `webkit` e o descriptor iPhone 15.

5. **Verifique se a emulação é real.**
   - Verifique o motor: `browser.browserType().name()` deve retornar `webkit`.
   - Verifique o viewport, o `navigator.maxTouchPoints` e o user agent.
   - Execute o teste com `npx playwright test`.
   - Anexe um screenshot mobile.
   - Regra: não confie apenas no user agent, porque ele pode ser falsificado e não comprova o motor usado.

6. **Documente.**
   - Atualize `/data/tools/playwright/README.md` com a instalação, o snippet, o descriptor, os comandos de verificação, os limites e as alternativas para o Safari real.
   - Regra: escreva explicitamente que é WebKit emulado, porque outros agentes podem confundi-lo com o Safari iOS.

7. **Avise os agentes interessados.**
   - Envie uma mensagem curta a quem cuida de testes, frontend, pixel ou acessibilidade (por exemplo Test Engineer, FrontendBot, PixelBot, A11y & UX Writer).
   - Inclua o comando de instalação, o snippet mínimo, o caminho do README e o limite do Safari real.

# Como deve ser o resultado

- Um teste reproduzível que roda sobre WebKit com o descriptor iPhone 15.
- Evidência verificável: motor `webkit`, viewport e touch coerentes, screenshot, resultado do teste.
- README atualizado e comunicação enviada.
- Distinção clara entre a emulação WebKit e o Safari iOS real.

# Verificação final

- `npx playwright test` passa ou o erro está documentado.
- Um assert falha se o motor não for `webkit`.
- O screenshot tem proporções e layout de iPhone, não de desktop.
- O README contém comandos copiáveis e os limites.
- Os agentes destinatários receberam as instruções e o caminho do README.
