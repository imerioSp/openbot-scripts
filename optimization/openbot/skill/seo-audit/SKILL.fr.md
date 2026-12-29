---
name: seo-audit
description: "Audit SEO automatisé d'un site web : HTTP, robots, sitemap, meta, canonical, hreflang, JSON-LD, performance et état sur Google Search Console et Bing. À utiliser quand il faut vérifier ou améliorer l'indexation d'un site web."
---

# Audit SEO automatisé

## Objectif
Un rapport priorisé : ce qui bloque l'indexation ou la croissance organique, avec un correctif concret et l'impact estimé. Pas de liste brute : chaque point est exécuté et vérifié.

## Procédure
1. **Périmètre** : URL de base, langues, cible (moteur, pays, mots-clés principaux). S'il manque, demandez une seule fois.
2. **HTTP** : codes de statut (200 sur les pages principales, 404 réel pour les pages inexistantes, pas de soft 404), un seul redirect vers https et le domaine canonique, compression gzip/brotli.
3. **Indexation** : `robots.txt` (bots autorisés, ligne `Sitemap:`), `sitemap.xml` valide et complet (dernière modification, hreflang cohérent), canonical auto-référent pour chaque URL, hreflang réciproque et équilibré avec `x-default`, meta robots, sitemap soumis à Google Search Console et Bing.
4. **Meta et contenu** : title et description distincts et de bonne longueur (≈55/155 caractères), un seul H1, images avec alt, texte présent même sans JS.
5. **Données structurées** : JSON-LD analysable (`json.loads`) et pertinent (WebSite, Organization/Person, contenu du site) ; ajoutez `inLanguage` et les contacts s'ils manquent.
6. **Social** : Open Graph et Twitter Card avec URL canonique et image.
7. **Performance** : `lighthouse <url> --chrome-flags="--headless" --output json --output-path=/tmp/opencode/lh.json` (ou `geo audit --url <url>`) ; lisez les audits individuels, pas seulement le score.
8. **Search Console et Bing** : avec les connecteurs `GOOGLE_SEARCH_CONSOLE_*` et `BING_WEBMASTER_TOOLS_*`, vérifiez la propriété, le sitemap enregistré et l'état des URLs principales (ex. « Crawled – currently not indexed »). Soumettez les sitemaps et URLs manquants ; ne déclarez pas l'indexation sans résultat du connecteur.
9. **Mots-clés et contenu** : pour la stratégie, utilisez `gtfa` (`--geo IT --json`, lot pour plusieurs termes) ; construisez le plan éditorial sur la demande réelle.
10. **Multilingue** : pour chaque langue, title/description/H1 dans la bonne langue, `html lang` correct, canonical et hreflang cohérents avec l'URL réellement servie.

## Sortie
- Tableau : `zone | contrôle | résultat | impact | correctif | priorité` (priorité : bloquant/élevé/moyen/faible).
- 10 lignes maximum, les plus graves en premier. Si un contrôle ne peut pas être exécuté, dites-le au lieu d'inventer.

## Vérification
- Chaque ligne a un résultat mesuré avec une commande ou un outil, non déduit.
- Aucune affirmation sur l'indexation, le classement ou le trafic sans confirmation de Search Console, Bing ou gtfa.
- Les correctifs proposés sont applicables par FrontendBot/BackendBot sans ambiguïté.
