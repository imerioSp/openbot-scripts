---
name: check-performance-affidabilita
description: "Checklist zur Prüfung von Performance und Zuverlässigkeit einer Web-App (Core Web Vitals, Ressourcen-Budget, Grenzfälle). Nutze sie, wenn du Anforderungen an Geschwindigkeit und Robustheit bewerten oder festlegen musst."
---

# Check Performance und Zuverlässigkeit

## Ziel
Ein klares Urteil geben: was ok ist, was nicht, was zu messen ist, mit Schwellenwerten.

## Verfahren
1. **Performance-Budget**: JS/CSS insgesamt, Bilder/Fonts, Requests; Ziel Core Web Vitals (LCP, INP, CLS) auf Mobile.
2. **Laden**: render-blocking, code-split, lazy load, Cache/statische Assets.
3. **Runtime**: Arbeit auf dem main thread, schwere Berechnungen, offensichtliche memory leaks.
4. **Zuverlässigkeit**: Grenzfälle (offline, timeout, API-Fehler, leere/ungültige Inputs, nicht unterstützter Browser), Retry/Idempotenz wo nötig, schrittweiser Degradation.
5. **Messung**: wie prüfen und Schwelle pass/fail. Zuerst die MCP-Konnektoren, wenn zugewiesen (lighthouse für Audit und Score, chrome-devtools für Trace, Netzwerk und Konsole, k6 für Last); sonst die CLI:
   - Lighthouse: `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/chromium-1255/chrome-linux64/chrome lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,best-practices --form-factor=mobile --output=json --output-path=/tmp/opencode/lighthouse.json`.
   - k6 für eine leichte Last: Skript mit Rampe 0→10 Nutzer in 30 s und expliziten Schwellen (z. B. `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`); melde p95, error rate und Requests/s.
   Wiederhole die Messung vor und nach einer Änderung mit demselben Profil. Wenn ein Tool nicht startet, sag es: keine erfundenen Zahlen.

## Output
Tabelle: `area | controllo | stato (ok/ko/da misurare) | evidenza | fix`.

## Verifikation
- Jedes "ok/ko" hat eine Evidenz oder einen Befehl/Messung.
- Die Schwellen sind numerisch und realistisch.