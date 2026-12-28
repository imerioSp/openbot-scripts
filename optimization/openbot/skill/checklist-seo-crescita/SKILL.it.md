---
name: checklist-seo-crescita
description: Checklist SEO tecnico e piano di crescita organica per web app,
  inclusa la ricerca keyword con gtfa e l'audit con lo strumento condiviso
  seo-audit. Usala quando devi definire o verificare indicizzazione, keyword,
  contenuti e misurazione SEO.
---

# Checklist SEO e crescita organica

## Obiettivo
Indicare le azioni SEO prioritarie che portano traffico qualificato, senza promettere ranking.

## Procedura
1. **Tecnico/indicizzazione**: controlla robots.txt, sitemap.xml, canonical, meta title/description, heading, URL pulite, Open Graph, dati strutturati, status code, noindex dove serve.
   - Per gli audit SEO usa prima lo strumento condiviso `/data/OpenBot/Shared/seo-audit/tools/seo-audit.mjs` (Node 18+, zero dipendenze): `node seo-audit.mjs --url https://sito --max 80 --md report.md --json report.json`.
   - In CI aggiungi `--fail-on P1|P2` per far fallire il job sui problemi che contano; usa `--insecure` solo su staging self-signed perché disattiva la verifica TLS.
   - Interpreta il report per severità: P1 blocca crawl/indicizzazione, P2 pagina mal rappresentata, P3 igiene; i punteggi SEO e GEO sono separati e le Core Web Vitals sono escluse perché arrivano dai dati CrUX.
   - Non modificare lo script in Shared: le migliorie si propongono all'utente, perché è uno strumento condiviso e stabile.
2. **Keyword e intent**: mappa keyword long-tail per intento (informativo/transazionale), una pagina = un intento principale. Per la ricerca keyword usa `gtfa` con `--geo IT` (o mercato target) e `--json`, salvando data e finestra: `compare` per scegliere tra varianti long-tail di scala simile, `snapshot` per scoprire query correlate e rising; incrocia poi i risultati con la SERP via Tavily.
   - Tratta i numeri come indici relativi 0-100, non come volumi di traffico.
   - Controlla `status` e `warnings`: i buchi low-sample non sono zeri.
   - Non confrontare snapshot diversi senza `--calibrate`.
3. **Contenuto**: titolo utile, risposta chiara in alto, struttura scansionabile, link interni.
4. **Performance/mobile**: CWV e usabilità mobile (impatto SEO), integrate con i dati CrUX perché lo strumento di audit non le misura.
5. **Misura**: Search Console/analytics, query/pagine da monitorare, cadenza.
6. **Giro su più progetti**: quando il lavoro copre più progetti, lavorane uno alla volta e salva subito la review in `/data/OpenBot/Shared/giro-test-settimanale/<progetto>-seo-review.md` prima di passare al successivo: i turni lunghi si interrompono e senza un salvataggio parziale si perde tutto il lavoro. Se il turno rischia di interrompersi, aggiorna il file parziale e riporta lo stato raggiunto per ripartire da lì.

## Output
- Lista priorità: `azione | impatto | sforzo | evidenza/file`.
- Piano editoriale minimo (max 5 contenuti) con keyword target e intento.
- Se hai fatto un audit, riporta il percorso di `report.md`/`report.json`, i P1/P2 con la regola citata e un riassunto delle correzioni.
- Traccia i problemi emersi: prima di aprire un'issue controlla se esiste già; se il limite di issue gratuite di Linear è raggiunto, dillo e traccia su Jira (progetto MYP) o Notion.

## Verifica
- Nessuna promessa di posizionamento; azioni verificabili.
- Keyword con intento esplicito e, se usi `gtfa`, indici relativi anziché volumi.
- Audit ricontrollato dopo le correzioni, con `--fail-on P1|P2` se è in CI.
- In un giro su più progetti, ogni progetto ha la sua review salvata e i problemi sono tracciati una sola volta, nel tracker disponibile.
