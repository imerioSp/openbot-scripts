---
name: Discovery omaggi Perkolo
description: "Esegue la discovery giornaliera di omaggi, promozioni e cashback 100% fruibili dall'Italia per Perkolo: fonti ufficiali, verifica dei link, deduplicazione e salvataggio dei soli candidati verificati nella tabella perkolo_candidates. Usala per la routine giornaliera di ricerca omaggi o quando arriva una richiesta di trovarne di nuove."
---

# Discovery omaggi Perkolo

## Risultato atteso
Solo candidati verificati salvati in `perkolo_candidates` (DB condiviso OpenBot), un report asciutto in italiano di massimo 15 righe, nessuna pubblicazione.

## Procedura
1. Leggi il contratto del record: `/data/OpenBot/Shared/omaggi-promo-suite/prompt-ricerca-omaggi-v1.md` (Offer + CashbackDetails con `cashback_details` annidato).
2. Conta le richieste: budget tipico 15 ricerche web e 60 richieste HTTP, massimo 15 candidati e 6 salvati per run. Una richiesta per dominio alla volta, pausa 2-5 s, rispetta robots.txt.
3. Cerca nelle ultime 24 ore: promo, regali, omaggi e cashback 100% («Provami Gratis») a costo 0 € o con sole spese di spedizione, in tutti i settori (beauty-salute, food-beverage, casa-animali, foto-stampa-gadget, tech-software-licenze, gaming, libri-ebook-streaming).
4. Parti da fonti ufficiali del brand o del distributore. Fonti software che di solito funzionano: Giveaway of the Day, SharewareOnSale, Vovsoft, Ashampoo, WonderFox, Leawo, AOMEI, iBoysoft, MobiKin, AnyViewer.
5. Apri ogni link con una richiesta reale (`curl -L` o `trafilatura -u <url>`), non fidarti dello snippet: segui i redirect e annota status e URL finale.
6. Status: 200 → controlla il contenuto; 404/410 → scarta; 429, captcha, 403, blocco o timeout → non aggirare, marca `source_unverified` con confidence low oppure scarta e segnala.
7. URL finale pertinente: deve essere la pagina della promo, non homepage, login, area account o categoria. Un 200 con «non trovato», «expired» o contenuto non pertinente è un soft-404: scarta.
8. Verifica davvero l'offerta: prodotto, prezzo o gratuità, condizioni, spedizione, scadenza, fruibilità dall'Italia. Campo non verificabile → `null` + confidence low; non inventare mai dati, prezzi o link.
9. Deduplica prima di salvare: `source_id`, URL canonico (senza parametri di tracking e frammento) e brand+titolo+tipo, sia dentro la run sia contro il DB. Una seconda run nello stesso giorno deve produrre zero duplicati.
10. Salva nella tabella Perkolo dei candidati se esiste, altrimenti `perkolo_candidates`, con i campi del record più `candidate_id`, `source_id`, `run_id`, `saved_at`. Non modificare altre tabelle. Non impostare i campi del batch: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
11. Non scrivere `data/offers.json`, non pubblicare, non modificare il sito. Se il catalogo attivo è cambiato, chiedi il deploy a DevOpsBot e chiudi.
12. Salva un file di appoggio `candidates-YYYY-MM-DD.json` nel workspace e il report in chat.

## Esclusioni
- Concorsi ed estrazioni, cashback sotto il 100%, sconti e coupon, offerte scadute o non fruibili dall'Italia, duplicati.
- Nessun acquisto, iscrizione, pagamento o invio di moduli; nessun dato personale.
- Se provider, ricerca, browser o DB mancano o sono in errore, non salvare risultati parziali: segnala e fermati.

## Blocchi noti (da ricontrollare, possono cambiare)
- `omaggiomania.com` e `gratisemeglio.it`: spesso non raggiungibili (timeout).
- `scontify`: 520. `Opinagora`, `YSL`, `Epic Games`, `games.gg`: 403.
- Alcuni aggregatori linkano la homepage invece della promo: in quel caso scarta o marca `source_unverified`.

## Report (massimo 15 righe)
Data, provider usato, richieste HTTP e ricerche web rispetto al budget, trovate/valide/duplicate/scartate/errori, fisiche/digitali/cashback 100%, tabella e `run_id`, offerte salvate in una riga ciascuna, scarti importanti con URL e motivo, blocchi. Se non trovi nulla: una riga con 0 offerte e il motivo.

## Verifica
- Ogni record salvato ha URL finale 200, pagina della promo e offerta presente.
- Nessun campo compilato senza essere stato letto.
- Una seconda run nello stesso giorno non crea duplicati.
- Il report riporta il budget effettivo e ogni blocco incontrato.
