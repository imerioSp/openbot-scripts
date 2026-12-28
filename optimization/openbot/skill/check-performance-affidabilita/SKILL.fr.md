---
name: check-performance-affidabilita
description: "Checklist pour vérifier les performances et la fiabilité d'une web app (Core Web Vitals, budget ressources, états limites). Utilise-la quand tu dois évaluer ou définir des exigences de vitesse et de robustesse."
---

# Check performance et fiabilité

## Objectif
Donner un verdict clair : ce qui est ok, ce qui ne l'est pas, ce qu'il faut mesurer, avec des seuils.

## Procédure
1. **Budget performance** : JS/CSS totaux, images/polices, requêtes ; objectif Core Web Vitals (LCP, INP, CLS) sur mobile.
2. **Chargement** : render-blocking, code-split, lazy load, cache/assets statiques.
3. **Runtime** : travail sur le main thread, calculs lourds, memory leak évidents.
4. **Fiabilité** : états limites (offline, timeout, erreur API, input vides/invalides, navigateur non supporté), retry/idempotence quand nécessaire, dégradation progressive.
5. **Mesure** : comment vérifier et seuil pass/fail. D'abord les connecteurs MCP s'ils sont attribués (lighthouse pour l'audit et le score, chrome-devtools pour les traces, réseau et console, k6 pour la charge) ; sinon la CLI :
   - Lighthouse : `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/chromium-1255/chrome-linux64/chrome lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,best-practices --form-factor=mobile --output=json --output-path=/tmp/opencode/lighthouse.json`.
   - k6 pour une charge légère : script avec rampe 0→10 utilisateurs en 30 s et seuils explicites (ex. `http_req_duration: ['p(95)<500']`, `http_req_failed: ['rate<0.01']`) ; rapporte p95, error rate et requêtes/s.
   Répète la mesure avant et après une modification avec le même profil. Si un outil ne démarre pas, dis-le : aucun chiffre inventé.

## Output
Tableau : `area | controllo | stato (ok/ko/da misurare) | evidenza | fix`.

## Vérification
- Chaque "ok/ko" a une preuve ou une commande/mesure.
- Les seuils sont numériques et réalistes.