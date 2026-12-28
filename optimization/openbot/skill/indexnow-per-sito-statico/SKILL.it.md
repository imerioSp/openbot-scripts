---
name: IndexNow per sito statico
description: Attiva IndexNow su un sito statico con file chiave pubblico, script che invia solo le URL nuove o cambiate e step CI dopo il deploy. Usa quando devi notificare Bing o altri motori a ogni pubblicazione.
example-prompt: Attiva IndexNow sul sito statico e verifica che la chiave sia servita e che l'invio funzioni.
---

# IndexNow per sito statico

Esito: il sito serve `https://<host>/<chiave>.txt` e a ogni deploy notifica al motore solo le URL nuove o cambiate; una seconda run senza modifiche non invia nulla.

## 1. Individua la radice statica e il deploy

- Trova la directory che finisce davvero nel deploy (es. `public/` di Astro/Vite, `dist/` di build) e il workflow che pubblica.
- La chiave va nella radice servita: un file in `src/` non viene pubblicato.
- Regola: non notificare URL di preview o noindex, perché consumano quota senza poter essere indicizzate.

## 2. Genera la chiave e il file

- 32-128 caratteri esadecimali: `openssl rand -hex 32`.
- Crea `<radice-statica>/<chiave>.txt` contenente solo la chiave.
- Regola: la chiave è pubblica per definizione; non trattarla come un segreto e non inventare token o credenziali.

## 3. Scrivi lo script di invio

Crea `scripts/indexnow.mjs` che:

1. legge le URL dalla sitemap del build (o dalla lista delle pagine pubblicate);
2. carica lo stato salvato (`.indexnow-state.json`, mappa URL -> hash o timestamp);
3. confronta e tiene solo le URL nuove o con contenuto cambiato;
4. se la lista è vuota esce senza chiamare l'API;
5. altrimenti fa POST a `https://api.indexnow.org/indexnow` con header `Content-Type: application/json; charset=utf-8` e body `{ host, key, keyLocation, urlList }`;
6. salva lo stato aggiornato solo dopo una risposta 200/202.

- `host` è il dominio senza schema e senza path; `keyLocation` è l'URL assoluto HTTPS del file chiave; `urlList` contiene URL assoluti.
- Regola: non inviare ogni volta tutte le URL, altrimenti il confronto è inutile e il motore riceve solo rumore.
- Regola: non salvare lo stato se l'API fallisce, altrimenti le URL perse non verranno più inviate.

## 4. Aggiungi lo step in CI dopo il deploy

- Nel job di produzione, dopo il deploy: ripristina lo stato da cache con `key: indexnow-state-${{ github.run_id }}` e `restore-keys: indexnow-state-`, esegui lo script, poi salva la cache con lo stesso key.
- Regola: un key univoco per run più un prefisso in `restore-keys` serve perché una cache già esistente non è sovrascrivibile.
- Regola: lo step gira solo in produzione, mai sulle preview.

## 5. Verifica

- `curl -s https://<host>/<chiave>.txt` restituisce la chiave e la risposta è 200.
- Esegui lo script: l'API risponde 200/202.
- Esegui di nuovo senza modifiche: non deve partire nessuna richiesta.
- Regola: 200/202 conferma l'invio, non l'indicizzazione; il motore può comunque decidere di non indicizzare.
