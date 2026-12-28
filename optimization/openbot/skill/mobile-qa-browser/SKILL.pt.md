---
name: QA mobile no navegador
description: Testa uma web app no navegador em viewports móveis (iPhone 14 e Pixel 7) e em dobráveis (Android e iPhone), com matriz de resultados e evidências. Usa-o para a QA mobile em preview/staging, para controlar layout, menus, formulários, links, consola e acessibilidade básica.
---

# QA mobile no navegador

## Quando usar
- Antes de um go-live ou depois de um deploy, para verificar uma web app em mobile.
- Num giro de QA semanal em vários projetos (matriz de resultados por projeto).
- Quando é preciso saber se uma página quebra num viewport pequeno, se um menu ou um formulário funcionam em touch, e se o contraste ou os targets touch cumprem a norma.

Apenas ambientes de teste ou staging. Nunca produção. Se um test puder criar dados reais, para e assinala.

## Perfis (px CSS, presumido aproximado enquanto não verificado)
Clássicos:
- iPhone 14: 390x844, deviceScaleFactor 3
- Pixel 7: 412x915, deviceScaleFactor 2.625

Dobráveis (sempre, além dos clássicos):
- Galaxy Z Fold6 fechado 323x792; aberto 619x720
- Galaxy Z Flip6 393x960
- Pixel 10 Pro Fold aberto 692x717
- iPhone Duo fechado ~466x678; aberto ~626x890 (derivados da resolução nativa/3, não verificados)

No relatório indica sempre que dobráveis testaste e se são exatos ou aproximados. Se um perfil for desconhecido, declara-o.

## Ferramentas
- `openbot_browser.open` para abrir a página; um separador por dispositivo.
- `set_environment` com width, height e deviceScaleFactor: só muda o viewport, o esquema de cores e o reduced motion, não o user agent nem o motor.
- `snapshot` + `click`/`type`/`press`/`scroll` para as ações; `run_script` para sequências conhecidas; `evaluate` para controlos pontuais (overflow, elementos tapados ou cortados, target <44 px, erros JS). Prefere evaluate/run_script a mais snapshots: um snapshot por passo.
- `achander` (/data/.local/bin/achander) para contraste e auditoria WCAG 2.2 rápida: `achander pair "#999" "#fff"` para um contraste, `achander audit --file pagina.html` ou `--url https://...` para uma página. Complementa axe-core e Lighthouse.
- `screenshot` com `save: true` para as evidências.

## Controlos
1. Layout: overflow horizontal, elementos tapados ou cortados, texto e CTA utilizáveis.
2. Menus: abertura/fecho, âncoras, funcionamento em touch.
3. Formulários: label, campos, erros, envio sem dados reais.
4. Links: atingibilidade e destinos (nada de links mortos nem redirects inesperados).
5. Consola: erros e warning novos.
6. Acessibilidade básica: `lang`, H1, imagens com alt, contraste (`achander`), target touch >=44 px, ordem de tabulação.

## Output
Matriz: `perfil | resultado (pass/fail/a verificar) | problema | evidência`. Distingue verificado e suspeito. Guarda de imediato em `/data/OpenBot/Shared/giro-test-settimanale/<projeto>-mobile-qa.md`.

## Limites a declarar
- É Chromium: nem Safari/WebKit nem um dispositivo real. `set_environment` não muda o user agent nem o motor. Para Safari verdadeiro é preciso WebKit (ver a skill `emulazione-safari-iphone`), e mesmo aí não é o Safari iOS real.
- Touch, gestures, permissões e comportamentos iOS nativos não estão cobertos.
- Device farm paga ou emulador Android: propõe-os apenas ao utilizador, não os uses sem ok.

## Tempos e regras do giro
- Máximo 10 minutos por projeto; depois fecha os separadores e passa ao seguinte.
- Página que não responde em 30 s: fecha o separador, marca «não atingível» e segue em frente.
- Um projeto bloqueado não para o giro.
- Salta os projetos com a matriz de hoje já completa (retoma após interrupção).
- Não peças confirmações nem esperes input.
- Se um test criar dados reais: para e assinala.