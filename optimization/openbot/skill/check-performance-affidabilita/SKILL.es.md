---
name: check-performance-affidabilita
description: "Checklist para verificar performance y fiabilidad de una web app (Core Web Vitals, presupuesto de recursos, estados límite). Úsala cuando debas evaluar o definir requisitos de velocidad y robustez."
---

# Check performance y fiabilidad

## Objetivo
Dar un juicio claro: qué está ok, qué no, qué medir, con umbrales.

## Procedimiento
1. **Presupuesto de performance**: JS/CSS totales, imágenes/fuentes, peticiones; objetivo Core Web Vitals (LCP, INP, CLS) en mobile.
2. **Carga**: render-blocking, code-split, lazy load, cache/assets estáticos.
3. **Runtime**: trabajo en el main thread, cálculos pesados, memory leak evidentes.
4. **Fiabilidad**: estados límite (offline, timeout, error de API, inputs vacíos/inválidos, navegador no soportado), retry/idempotencia donde haga falta, degradación gradual.
5. **Medición**: cómo verificar y umbral pass/fail. Primero los conectores MCP si están asignados (lighthouse para el audit y el score, chrome-devtools para el trace, red y consola, k6 para la carga); si no, la CLI:
   - Lighthouse: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/chromium-1255/chrome-linux64/chrome lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,best-practices --form-factor=mobile --output=json --output-path=/tmp/opencode/lighthouse.json`.
   - k6 para una carga ligera: script con rampa 0→10 usuarios en 30 s y umbrales explícitos (ej. `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`); reporta p95, error rate y peticiones/s.
   Repite la medición antes y después de un cambio con el mismo perfil. Si una herramienta no arranca, dilo: ningún número inventado.

## Output
Tabla: `area | controllo | stato (ok/ko/da misurare) | evidenza | fix`.

## Verificación
- Cada "ok/ko" tiene una evidencia o un comando/medición.
- Los umbrales son numéricos y realistas.