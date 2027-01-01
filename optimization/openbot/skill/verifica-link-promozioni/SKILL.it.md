---
name: Verifica link promozioni
description: "Verifica i link delle promozioni e degli omaggi aprendo davvero la
  pagina: conferma che l'offerta esista, scarta pagine generiche o non
  pertinenti e segna come non verificate quelle bloccate. Usala prima di salvare
  qualsiasi candidato."
---

# Verifica link promozioni

## Procedura
1. Parti dal candidato con URL, brand, titolo e tipo ricavati dalla ricerca.
2. Canonicalizza l'URL (rimuovi parametri di tracking e frammenti) e usalo come chiave di deduplicazione.
3. Apri l'URL con una richiesta HTTP reale alla pagina: non fidarti del solo snippet di ricerca, perché lo snippet può descrivere un'offerta scaduta o diversa da quella pubblicata.
4. Fai una richiesta per dominio alla volta, con pausa di 2-5 secondi, e rispetta robots.txt.
5. Segui i redirect e annota status finale e URL finale.
6. Interpreta lo status: 200 → continua; 404/410 → scarta; 429, captcha, blocco o timeout → non aggirare, marca `source_unverified` con `confidence` low oppure scarta, e segnala il blocco.
7. Controlla l'URL finale: deve essere la pagina della promo, non homepage, login, area account o pagina generica di categoria.
8. Leggi il contenuto della pagina: verifica che l'offerta ci sia davvero (prodotto, prezzo o gratuità, condizioni, spedizione, scadenza, fruibilità dall'Italia). Un 200 con «non trovato» o contenuto non pertinente è un soft-404: scarta.
9. Se la promo è presente e valida, costruisci il record Offer + CashbackDetails (`cashback_details` annidato) usando solo i dati letti dalla pagina.
10. Campo non verificabile → `null` + `confidence` low; non inventare mai dati, prezzi o link. `notes_flags` ammessi: `price_to_verify`, `manual_review`, `shipping_risk_low`, `source_unverified`, `trial_renewal`.
11. Prima di salvare cerca nel DB condiviso OpenBot lo stesso `source_id`, URL canonico o brand+titolo+tipo; se esiste salta, o aggiorna solo con dati migliori verificati, così una seconda run non crea duplicati.
12. Salva nella tabella il progetto dei candidati se esiste, altrimenti crea solo `progetto_candidates` con i campi del record più `candidate_id`, `source_id`, `run_id`, `saved_at`. Non modificare né cancellare altre tabelle.
13. Non impostare i campi assegnati dal batch: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
14. Non scrivere `data/offers.json`, non pubblicare e non modificare il sito.

## Esclusioni
- Scarta concorsi ed estrazioni, cashback sotto il 100%, sconti e coupon, offerte scadute o non fruibili dall'Italia, e duplicati.
- Se provider, ricerca, browser o DB sono assenti o in errore, non salvare risultati parziali: segnala e fermati.
- Nessun acquisto, iscrizione, pagamento o invio di moduli; nessun dato personale.

## Risultato atteso
- Solo candidati verificati salvati nel DB; ogni scarto con URL e motivo.
- Report in chat in italiano, asciutto, massimo 15 righe: data, provider usato, richieste HTTP e ricerche web rispetto al budget, trovate/valide/duplicate/scartate/errori, fisiche/digitali/cashback 100%, tabella e `run_id`, blocchi. Se non trovi nulla, una riga con 0 offerte e il motivo.

## Verifica
- Ogni record salvato ha URL finale 200, pagina della promo e offerta effettivamente presente.
- Nessun campo è compilato senza essere stato letto; i non verificabili sono `null` con confidence low.
- Una seconda run nello stesso giorno produce zero duplicati.
- Il report riporta il budget effettivamente usato e ogni blocco incontrato.
