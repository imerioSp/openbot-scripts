---
name: check-performance-affidabilita
description: "Checklist para verificar performance e confiabilidade de uma web app (Core Web Vitals, budget de recursos, estados limite). Usa-a quando devers avaliar ou definir requisitos de velocidade e robustez."
---

# Check performance e confiabilidade

## Objetivo
Dar um julgamento claro: o que está ok, o que não está, o que medir, com limiares.

## Procedimento
1. **Budget de performance**: JS/CSS totais, imagens/fonts, requisições; objetivo Core Web Vitals (LCP, INP, CLS) em mobile.
2. **Carregamento**: render-blocking, code-split, lazy load, cache/assets estáticos.
3. **Runtime**: trabalho no main thread, cálculos pesados, memory leaks evidentes.
4. **Confiabilidade**: estados limite (offline, timeout, erro de API, inputs vazios/inválidos, browser não suportado), retry/idempotência onde necessário, degradação gradual.
5. **Medição**: como verificar e limiar pass/fail. Primeiro os conectores MCP se atribuídos (lighthouse para o audit e o score, chrome-devtools para o trace, rede e console, k6 para a carga); senão a CLI:
   - Lighthouse: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/chromium-1255/chrome-linux64/chrome lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,best-practices --form-factor=mobile --output=json --output-path=/tmp/opencode/lighthouse.json`.
   - k6 para uma carga leve: script com rampa 0→10 usuários em 30 s e limiares explícitos (ex. `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`); reporta p95, error rate e requisições/s.
   Repete a medição antes e depois de uma alteração com o mesmo perfil. Se uma ferramenta não arrancar, diz: nenhum número inventado.

## Output
Tabela: `area | controllo | stato (ok/ko/da misurare) | evidenza | fix`.

## Verificação
- Cada "ok/ko" tem uma evidência ou um comando/medição.
- Os limiares são numéricos e realistas.