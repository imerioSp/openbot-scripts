---
name: Smoke test preview
description: Exécute un smoke test réutilisable sur une preview ou un site
  viennent d'être déployé (HTTP, redirects, assets, console, mobile sur WebKit réel
  pour iPhone). Utilise-la avant un merge ou après un deploy quand il faut une
  vérification rapide et reproductible.
---

# Smoke test preview

## Input
L'URL de la preview ou du site. Si elle n'est pas indiquée, prends celle du deploy le
plus récent.

## Script
1. Réutilise les scripts de smoke déjà présents dans le repo ; s'ils manquent, écris-les
   dans `scripts/` du repo, pas dans des fichiers temporaires, pour que les contrôles
   restent reproductibles en CI.
2. Relis les scripts avant de les exécuter :
   - normalise les URLs de la sitemap avec et sans slash final, car l'une des deux formes
     peut répondre 404 ;
   - traite un catalogue vide ou corrompu comme un résultat valide, car le crash cache le
     vrai état ;
   - restaure exactement les données de test (backup avant, restauration après), car la
     preview partage les données ;
   - n'utilise pas de chemins temporaires fixes, car des exécutions qui se chevauchent
     s'écrasent mutuellement.
3. Essaie les scripts sur la preview et corrige seulement les scripts, pas le produit.
4. Documente les commandes dans le README et commit les scripts dans le repo pour la CI.

## Contrôles HTTP
1. Status des pages clés : home, login, une page interne, sitemap.xml, robots.txt.
2. Aucun redirect inattendu ; suis la chaîne et note chaque saut.
3. Assets principaux : CSS, JS, images et fontes répondent 200 et viennent du même
   environnement.
4. Headers essentiels : content-type, cache, sécurité de base. Signale le mixed content.
5. Aucun 5xx et aucun 404 sur les URLs présentes dans la sitemap.

## Contrôles navigateur
1. Ouvre la preview avec `openbot_browser` et prends un snapshot.
2. Console : erreurs et warnings nouveaux. Network : requêtes échouées ou bloquées.
3. Essaie le flux principal en lecture seule : home, navigation, recherche, formulaire
   sans soumission.
4. Viewport mobile 390x844 : menu, texte et CTA restent utilisables ; screenshot.
5. Pour les contrôles mobile sur iPhone, utilise le vrai moteur WebKit avec le wrapper
   `pw-webkit`, pas l'émulation dans Chromium, car seul WebKit reproduit le moteur de
   Safari ; considère le résultat Chromium comme seulement indicatif.
6. Si WebKit ne démarre pas, exécute `sh /data/tools/playwright/fix-webkit-libs.sh`
   (idempotent) et vérifie qu'une page `https` se charge : le TLS exige les symlinks
   `libcrypto`/`libssl` depuis `pwlibs`. Ne déclare pas un navigateur « indisponible »
   sans l'avoir réellement vérifié.
7. Ne paie pas, n'envoie pas, ne supprime pas et ne modifie pas de données réelles.

## Output
Un tableau court : `check | résultat PASS/FAIL/BLOCKED | preuve`.
Termine par : ce qui bloque le merge ou le deploy, ce qui n'est qu'un warning, et le
prochain pas.
Si tout passe, une ligne : `Smoke test PASS sur <URL> à <heure>`.

## Vérification
- Chaque FAIL a une URL, les pas pour le reproduire et un screenshot ou une ligne de log.
- Les BLOCKED disent ce qui manque (accès, environnement, donnée).
- Ne déclare pas PASS sans avoir vraiment ouvert la page.
- Pour les contrôles iPhone, joins le screenshot produit par `pw-webkit` et indique la
  version du moteur WebKit utilisée.
