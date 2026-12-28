---
name: E2E Playwright con PostgreSQL
description: Esegue end-to-end Playwright su un'app che richiede PostgreSQL e
  una sessione admin, usando il cluster condiviso pgtest e un database dedicato
  con soli dati finti. Da usare quando gli E2E falliscono o non partono per
  mancanza di database o login admin, o quando si verifica una PR che tocca
  flussi autenticati.
---

# Procedura

## 1. Prepara l'ambiente
- Controlla i comandi del progetto (package.json, Makefile, CI) e usa quelli previsti per unit, lint, typecheck e build.
- Leggi `/data/tools/pgtest/README.md` prima di toccare il cluster.
- Usa una preview locale (`astro preview`, `next dev/start` su build locale, `vercel preview`) oppure un deployment Vercel di tipo preview.
- Regola: non aprire mai domini di produzione; se manca una preview, segnalalo e salta il test browser.

## 2. Avvia il cluster condiviso
- `pgtest status`.
- Se è spento: `pgtest start`.
- Annota lo stato iniziale: serve per la pulizia finale.
- Connessione: `postgresql://postgres:<password>@127.0.0.1:5433/<db>`.
- Regola: non riusare il database di altri agenti, perché i test si contaminano tra loro; crea un database dedicato.

## 3. Crea il database dedicato
- `createdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- Popola con seed o fixture solo di dati finti.
- Regola: niente dati di produzione, personali o credenziali reali, perché il database è condiviso e temporaneo.

## 4. Configura la sessione admin
- Genera un hash bcrypt per la password admin di test e inseriscilo nel seed o nel database.
- Verifica la connessione dell'app al database prima di indagare sul login.
- Regola: se il login admin fallisce, controlla prima database corretto e hash bcrypt valido, perché la sessione non manca quando questi sono giusti; non aggirare l'autenticazione dell'app.

## 5. Avvia l'app in locale
- Punta l'app al database dedicato tramite variabile d'ambiente (es. `DATABASE_URL`).
- Attendi che la porta o l'healthcheck risponda prima di lanciare Playwright.
- Regola: non cambiare la logica di produzione, salvo il minimo per rendere il codice testabile.

## 6. Esegui gli E2E
- Smoke: `npx playwright test <spec-smoke> --project=chromium`.
- Spec mirato: `npx playwright test <spec> --project=chromium`.
- Per escludere flaky: `npx playwright test <spec> --repeat-each=3`.
- Salva i log in una cartella temporanea (`--reporter=list` o output su file).
- Per i flussi 401 verifica: dialogo di re-login, bozza e selezione conservate, re-login reale.
- Regola: usa Chromium come in CI, perché altri motori possono non essere installati nel job.
- Per test iPhone con WebKit usa il wrapper che imposta Xvfb e lascia `headless: false`, perché senza display il browser non parte.

## 7. Pulizia
- Ferma l'app.
- `dropdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- `pgtest stop` solo se il cluster era spento prima del run; altrimenti lascialo acceso.
- Regola: non fermare un cluster già attivo, perché interrompi il lavoro di altri agenti.

# Risultato
- Report per ticket o progetto: PASS/FAIL, comando eseguito, numero di test, evidenza essenziale e log.
- Se un test è rosso, riporta il comando fallito e l'output essenziale, senza passare oltre in silenzio.
- Non fare merge, deploy, PR o issue senza ok esplicito.
- Se non c'è nulla da segnalare, usa `routine_no_update`.

# Verifica
- Lo spec mirato passa 3 volte su 3 senza flaky.
- Il database dedicato è eliminato e il cluster è nello stato iniziale.
- Il report cita i link a log o PR e il conteggio dei test verdi.
