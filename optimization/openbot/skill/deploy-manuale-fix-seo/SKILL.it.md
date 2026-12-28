---
name: Deploy manuale fix SEO
description: "Coordina il deploy manuale in produzione di un fix SEO quando la
  CI è bloccata: fa preparare e verificare il fix a FrontendBot, fa pubblicare a
  DevOpsBot una preview noindex, controlla 301, sitemap e feed, e solo con gli
  OK dei revisori richiede il go-live e la riverifica con seo-audit. Usala
  quando un fix SEO deve andare online senza pipeline CI funzionante."
---

## Procedura

1. **Inquadra fix e blocco.**
- Parti dal report di audit: identifica l'anomalia, il suo livello P e le URL coinvolte.
- Conferma che la CI è bloccata e che l'utente ha chiesto esplicitamente il deploy manuale; senza richiesta esplicita non attivare nessun deploy.
- Se il fix non è chiaro o manca un branch/patch, fermati e chiedi.

2. **Scrivi il brief per FrontendBot.**
- Indica diagnosi, comportamento atteso e criteri di accettazione: una sola pagina canonica per il duplicato, 301 dall'URL perdente a quello tenuto (sia con sia senza slash finale), esclusione dei near-duplicati, test.
- Chiedi in risposta branch, commit, patch applicabile ed evidenze di verifica.
- Non scrivere codice: il fix lo produce FrontendBot.

3. **Verifica la consegna di FrontendBot.**
- Esegui `npm run build`, `npx vitest run`, `npx astro check`.
- Controlla che l'URL perdente non compaia in sitemap e feed e che ci sia una sola pagina per la coppia.
- Se build, test o check falliscono, rimanda l'errore a FrontendBot e non proseguire: il deploy manuale salta i controlli automatici della CI.

4. **Fai l'handoff a DevOpsBot.**
- Passa branch/commit/patch e le evidenze, chiedendo esplicitamente: prima preview con noindex, produzione solo dopo OK espliciti di Test Engineer e CodeReviewBot, nessuna modifica alla produzione prima.
- Fatti confermare che non ha ancora deployato: il codice deve esistere prima del deploy.

5. **Valida la preview noindex.**
- Verifica il noindex (header o meta), che il vecchio URL risponda 301 e che il target abbia lo slash finale: un 301 verso l'URL senza slash produce un secondo 308.
- Verifica una sola voce in sitemap e feed e che le altre pagine non siano cambiate.
- Comandi utili: `curl -sI <url>`, `curl -s <url>/sitemap.xml`, `curl -s <url>/feed.xml`.
- Se il 301 o i duplicati non sono corretti, riporta a FrontendBot/DevOpsBot e non chiedere il go-live.

6. **Raccogli gli OK espliciti.**
- Servono gli OK di Test Engineer e CodeReviewBot, oltre a quello dell'utente; senza tutti non chiedere la produzione.
- Se un revisore chiede modifiche, torna al punto 3.

7. **Dopo il deploy, riverifica il live.**
- Controlla 200 su pagine principali e feed, 301 dal vecchio URL, una sola voce in sitemap/feed, header di sicurezza presenti, nessun noindex.
- Rilancia `seo-audit` sul live e confronta i conteggi P1/P2/P3 con l'audit iniziale.
- Usa `check-headers --production` se disponibile per gli header.

8. **Chiudi il cerchio.**
- Riporta esito, SHA, URL di preview e live, verifiche eseguite.
- Segnala che il deploy manuale non chiude la pull request: il branch è in produzione ma main no, quindi va mergiata quando la CI torna verde.

## Risultato atteso
- Un riepilogo breve in italiano per l'utente: cosa è stato corretto, stato del deploy, verifiche live con conteggi P1/P2/P3, cosa resta aperto e prossimo passo.
- Nessun deploy o modifica in produzione senza richiesta esplicita e senza gli OK dei revisori.

## Come verificarlo
- **Preview:** noindex attivo, vecchio URL 301 verso la pagina tenuta con slash finale, una sola voce in sitemap e feed.
- **Live:** pagine e feed 200, 301 corretto, nessun noindex, header presenti, `seo-audit` senza regressioni e P1 a 0 o motivati.
- **Report:** ogni azione dichiarata ha un'evidenza (comando, URL, conteggio).
