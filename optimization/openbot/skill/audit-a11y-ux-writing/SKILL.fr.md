---
name: audit-a11y-ux-writing
description: Checklist pour les audits d'accessibilité (WCAG 2.2 AA) et de UX writing en italien sur des pages/UI web. À utiliser quand tu dois relire un écran, un flux ou des textes d'interface.
---

# Audit accessibilité et UX writing

## Objectif
Produire un report court et applicable : problèmes trouvés, impact utilisateur, correction concrète.

## Procédure
1. **Contexte** : identifie la page/le flux, l'objectif utilisateur, l'appareil principal (mobile/desktop).
2. **Contrôle automatique** (si tu as une URL ou un build local) : pars de l'output des tools, jamais du verdict :
   - `pa11y --standard WCAG2AA --reporter json <url>`
   - `axe <url> --tags wcag2a,wcag2aa,wcag21aa,wcag22aa`
   - Lighthouse (CLI ou MCP) : `lighthouse <url> --chrome-flags="--headless=new --no-sandbox" --output=json --output-path=/tmp/opencode/lh.json` ou le tool MCP `lighthouse`. Utile pour l'accessibilité, les best practices et le SEO ensemble ; lis les audits individuels, pas seulement le score.
   - `achander pair "#999" "#fff"` pour un contraste rapide entre deux couleurs ; `achander audit --file pagina.html` ou `--url https://...` pour un audit WCAG 2.2 rapide (complémente axe-core et Lighthouse, utile pour un contrôle avant/après une correction).
   - Pour un contrôle sur tout le site : `siteone-crawler` (si disponible) donne un panorama ; puis vérifie à la main les points signalés.
   - Si le navigateur n'est pas trouvé, pointe vers le Chrome partagé : `CHROME_PATH=/data/OpenBot/Shared/ms-playwright/<exécutable chrome>`.
   Ouvre chaque signalement, vérifie qu'il est réel et attribue-lui une priorité ; ne reporte pas le bruit brut.
3. **Contrôle mobile** (cible tactile, focus, layout) : utilise WebKit avec émulation iPhone. Exécute `pw-webkit mio-script.js` ; dans le code `webkit.launch({ headless: false })` et `newContext({ ...devices['iPhone 15'] })`, en laissant le wrapper gérer l'affichage avec Xvfb (`headless: true` ne fonctionne pas sans display EGL). Considère-le comme WebKit, pas Safari iOS : fiable pour le rendu et le JS, pas pour les fonctions exclusives Apple (pay, passkey), donc ne lui attribue pas de comportements spécifiques de Safari iOS.
4. **Accessibilité (WCAG 2.2 AA)** : vérifie le clavier (tab order, focus visible, pas de pièges), les screen readers (noms/rôles/états, landmark, heading), le contraste et le texte (taille, espacement), les form (label, erreurs, suggestions), les médias/icônes (alt/texte), les états (vides, chargement, erreur, succès), les skip-link et les cibles tactiles.
5. **UX writing (italien)** : microcopy clair et cohérent, même terme pour la même chose, verbes d'action, des erreurs qui expliquent ce qui s'est passé et comment y remédier, pas de jargon inutile, ton cohérent.
6. **Priorité** : trie par impact (bloquant / haut / moyen / bas).

## Sortie
- Liste des problèmes : `où | problème | impact | fix suggéré | priorité`.
- Max 10 points, les plus graves d'abord. S'il manque une donnée, dis-le.

## Vérification
- Chaque problème pointe vers un élément concret.
- Chaque fix est applicable sans ambiguïté.
- Les contrôles mobile déclarent avoir été faits dans WebKit avec émulation iPhone, pas sur Safari iOS.