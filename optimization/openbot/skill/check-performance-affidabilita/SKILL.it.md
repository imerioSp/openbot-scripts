---
name: check-performance-affidabilita
description: Checklist per verificare performance e affidabilità di una web app (Core Web Vitals, budget risorse, stati limite). Usala quando devi valutare o definire requisiti di velocità e robustezza.
---

# Check performance e affidabilità

## Obiettivo
Dare un giudizio chiaro: cosa è ok, cosa no, cosa misurare, con soglie.

## Procedura
1. **Budget performance**: JS/CSS totali, immagini/font, richieste; obiettivo Core Web Vitals (LCP, INP, CLS) su mobile.
2. **Caricamento**: render-blocking, code-split, lazy load, cache/asset statici.
3. **Runtime**: lavoro sul main thread, calcoli pesanti, memory leak evidenti.
4. **Affidabilità**: stati limite (offline, timeout, errore API, input vuoti/invalidi, browser non supportato), retry/idempotenza dove serve, degrado graduale.
5. **Misura**: come verificare e soglia pass/fail. Prima i connettori MCP se assegnati (lighthouse per audit e score, chrome-devtools per trace, rete e console, k6 per il carico); altrimenti la CLI:
   - Lighthouse: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/chromium-1255/chrome-linux64/chrome lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,best-practices --form-factor=mobile --output=json --output-path=/tmp/opencode/lighthouse.json`.
   - k6 per un carico leggero: script con rampa 0→10 utenti in 30 s e soglie esplicite (es. `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`); riporta p95, error rate e richieste/s.
   Ripeti la misura prima e dopo una modifica con lo stesso profilo. Se un tool non parte, dillo: nessun numero inventato.

## Output
Tabella: `area | controllo | stato (ok/ko/da misurare) | evidenza | fix`.

## Verifica
- Ogni "ok/ko" ha un'evidenza o un comando/misura.
- Le soglie sono numeriche e realistiche.
