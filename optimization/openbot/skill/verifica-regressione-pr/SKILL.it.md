---
name: Verifica regressione PR
description: "Verifica in locale una PR prima del merge: checkout dello SHA, installazione dipendenze, lint/test/build del progetto, controllo copertura della feature toccata e report Status/Result/Evidence. Usala quando ti chiedono di verificare una PR o una regressione su un branch."
example-prompt: Verifica la regressione della PR #123 sul nuovo SHA e dimmi se è verde.
---

# Verifica regressione PR

## Procedura

1. **Raccogli i dati della PR.** Annota repo, numero PR, branch, SHA head, file toccati e scopo. Se manca lo SHA, leggilo dalla PR (GitHub/API) e lavora su quello, non su un commit più vecchio.
2. **Prepara un checkout pulito.** Clona o aggiorna il repo in `/tmp/opencode/<repo>` (o cartella temporanea dedicata). Fai checkout del branch/SHA della PR. Non lavorare su copie sporche usate per altro.
3. **Installa e ricava i comandi.** Leggi `package.json`, `Makefile`, CI o README per i comandi reali di lint, test e build. Usa i comandi del progetto (es. `npm ci`, `npm run lint`, `npx vitest run`, `npm run build`), non comandi inventati.
4. **Controlla la copertura della feature.** Confronta i file toccati dalla PR con i test esistenti. Se la feature/fix non è coperta, aggiungi o aggiorna solo test (niente logica di produzione). Se la copertura è adeguata, esegui i test esistenti.
5. **Esegui le verifiche.** Lancia lint, test e build (e typecheck se previsto). Riporta il conteggio esatto (es. 227/227, 34 file) e l'esito di lint/build. Se un comando fallisce, riporta comando, errore essenziale e se il fallimento è del codice o dell'ambiente.
6. **Controlli specifici del fix.** Verifica esplicitamente il caso segnalato (es. doppio evento, revoca consenso, stato 401, caso limite del bug). Un verde generico non basta se il caso della PR non è stato esercitato.
7. **Pulizia e limiti.** Non fare merge, deploy, né modifiche di produzione. Puoi fare push solo di file di test nuovi o modificati, e solo dopo aver verificato che il diff contenga solo test. Se non serve push, lascia il checkout in /tmp.

## Risultato

Rispondi con:
- **Status:** verde/rosso/bloccato.
- **Result:** cosa è stato verificato (lint/test/build, copertura del caso PR).
- **Evidence:** repo/PR/SHA, comandi, conteggi, file di test toccati.

Senza log rumorosi, senza merge/deploy, senza aprire issue salvo richiesta esplicita.

## Verifica

- Lo SHA verificato coincide con l'head della PR.
- I comandi riportati sono quelli realmente eseguiti.
- Il conteggio test è esplicito e il caso del bug è coperto o motivatamente non coperto.
- Nessun file di produzione modificato/pushato.
