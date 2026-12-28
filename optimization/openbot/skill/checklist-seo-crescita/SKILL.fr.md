---
name: checklist-seo-crescita
description: "Checklist SEO technique et plan de croissance organique pour web app,
  incluant la recherche de mots-clés avec gtfa et l'audit avec l'outil partagé
  seo-audit. Utilise-la quand tu dois définir ou vérifier l'indexation, les
  mots-clés, les contenus et la mesure SEO."
---

# Checklist SEO et croissance organique

## Objectif
Indiquer les actions SEO prioritaires qui apportent du trafic qualifié, sans promettre de ranking.

## Procédure
1. **Technique/indexation** : vérifie robots.txt, sitemap.xml, canonical, meta title/description, heading, URL propres, Open Graph, données structurées, status codes, noindex quand nécessaire.
   - Pour les audits SEO, utilise d'abord l'outil partagé `/data/OpenBot/Shared/seo-audit/tools/seo-audit.mjs` (Node 18+, zéro dépendance) : `node seo-audit.mjs --url https://sito --max 80 --md report.md --json report.json`.
   - En CI ajoute `--fail-on P1|P2` pour faire échouer le job sur les problèmes qui comptent ; utilise `--insecure` uniquement sur staging en self-signed, car il désactive la vérification TLS.
   - Interprète le report par sévérité : P1 bloque le crawl/l'indexation, P2 page mal représentée, P3 hygiène ; les scores SEO et GEO sont séparés et les Core Web Vitals sont exclues car elles viennent des données CrUX.
   - Ne modifie pas le script dans Shared : les améliorations se proposent à l'utilisateur, car c'est un outil partagé et stable.
2. **Mots-clés et intent** : cartographie les mots-clés long-tail par intention (informationnelle/transactionnelle), une page = une intention principale. Pour la recherche de mots-clés utilise `gtfa` avec `--geo IT` (ou le marché cible) et `--json`, en sauvegardant les données et la fenêtre : `compare` pour choisir entre des variantes long-tail d'échelle similaire, `snapshot` pour découvrir les requêtes corrélées et rising ; croise ensuite les résultats avec la SERP via Tavily.
   - Traite les nombres comme des indices relatifs 0-100, pas comme des volumes de trafic.
   - Vérifie `status` et `warnings` : les trous low-sample ne sont pas des zéros.
   - Ne compare pas des snapshots différents sans `--calibrate`.
3. **Contenu** : titre utile, réponse claire en haut, structure scannable, liens internes.
4. **Performance/mobile** : CWV et ergonomie mobile (impact SEO), à intégrer avec les données CrUX car l'outil d'audit ne les mesure pas.
5. **Mesure** : Search Console/analytics, requêtes/pages à surveiller, fréquence.
6. **Tour sur plusieurs projets** : quand le travail couvre plusieurs projets, travaille-en un à la fois et sauvegarde aussitôt la review dans `/data/OpenBot/Shared/giro-test-settimanale/<progetto>-seo-review.md` avant de passer au suivant : les tours longs s'interrompent et sans sauvegarde partielle tout le travail est perdu. Si le tour risque de s'interrompre, mets à jour le fichier partiel et rapporte l'état atteint pour repartir de là.

## Output
- Liste de priorités : `azione | impatto | sforzo | evidenza/file`.
- Plan éditorial minimal (max 5 contenus) avec mots-clés cibles et intention.
- Si tu as fait un audit, rapporte le chemin de `report.md`/`report.json`, les P1/P2 avec la règle citée et un résumé des corrections.
- Trace les problèmes apparus : avant d'ouvrir une issue vérifie si elle existe déjà ; si la limite d'issues gratuites de Linear est atteinte, dis-le et trace sur Jira (projet MYP) ou Notion.

## Vérification
- Aucune promesse de positionnement ; des actions vérifiables.
- Mots-clés avec intention explicite et, si tu utilises `gtfa`, des indices relatifs plutôt que des volumes.
- Audit revérifié après les corrections, avec `--fail-on P1|P2` s'il est en CI.
- Dans un tour sur plusieurs projets, chaque projet a sa review sauvegardée et les problèmes ne sont tracés qu'une seule fois, dans le tracker disponible.