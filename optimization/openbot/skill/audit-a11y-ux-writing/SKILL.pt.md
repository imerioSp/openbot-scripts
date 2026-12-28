---
name: audit-a11y-ux-writing
description: Checklist para auditorias de acessibilidade (WCAG 2.2 AA) e UX writing em italiano em páginas/UI web. Usa-a quando deves rever um ecrã, um fluxo ou textos de interface.
---

# Auditoria de acessibilidade e UX writing

## Objetivo
Produzir um report breve e aplicável: problemas encontrados, impacto no utilizador, correção concreta.

## Procedimento
1. **Contexto**: identifica página/fluxo, objetivo do utilizador, dispositivo principal (mobile/desktop).
2. **Controlo automático** (se tens uma URL ou um build local): parte do output das tools, nunca do veredicto:
   - `pa11y --standard WCAG2AA --reporter json <url>`
   - `axe <url> --tags wcag2a,wcag2aa,wcag21aa,wcag22aa`
   - Lighthouse (CLI ou MCP): `lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/opencode/lh.json` ou a tool MCP `lighthouse`. Útil para acessibilidade, best practices e SEO em conjunto; lê as auditorias individuais, não só o score.
   - `achander pair "#999" "#fff"` para um contraste rápido entre duas cores; `achander audit --file pagina.html` ou `--url https://...` para uma auditoria WCAG 2.2 rápida (complementa o axe-core e o Lighthouse, útil para um controlo antes/depois de uma correção).
   - Para um controlo em todo o site: `siteone-crawler` (se disponível) dá um panorama; depois verifica à mão os pontos assinalados.
   - Se o browser não for encontrado, aponta para o Chrome compartilhado: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/<executável chrome>`.
   Abre cada sinalização, verifica se é real e atribui-lhe prioridade; não reportes o ruído bruto.
3. **Controlo mobile** (target touch, focus, layout): usa WebKit com emulação iPhone. Executa `pw-webkit mio-script.js`; no código `webkit.launch({ headless: false })` e `newContext({ ...devices['iPhone 15'] })`, deixando o wrapper gerir o display com Xvfb (`headless: true` não funciona sem display EGL). Considera-o WebKit, não Safari iOS: fiável para rendering e JS, não para funções exclusivas da Apple (pay, passkey), portanto não lhe atribuas comportamentos específicos de Safari iOS.
4. **Acessibilidade (WCAG 2.2 AA)**: verifica teclado (tab order, focus visível, sem armadilhas), screen readers (nomes/roles/estados, landmark, heading), contraste e texto (dimensão, espaçamento), form (label, erros, sugestões), media/ícones (alt/texto), estados (vazios, carregamento, erro, sucesso), skip-link e target touch.
5. **UX writing (italiano)**: microcopy claro e coerente, mesmo termo para a mesma coisa, verbos de ação, erros que expliquem o que aconteceu e como remediar, sem jargão inútil, tom coerente.
6. **Prioridade**: ordena por impacto (bloqueante / alto / médio / baixo).

## Saída
- Lista de problemas: `onde | problema | impacto | fix sugerido | prioridade`.
- Máx 10 pontos, os mais graves primeiro. Se faltar um dado, diz.

## Verificação
- Cada problema aponta para um elemento concreto.
- Cada fix é aplicável sem ambiguidade.
- Os controlos mobile declaram que foram feitos em WebKit com emulação iPhone, não em Safari iOS.