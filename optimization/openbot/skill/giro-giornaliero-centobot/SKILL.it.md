---
name: Giro giornaliero CentoBot
description: "Esegue il giro giornaliero di CentoBot: riconcilia il registro,
  verifica vendite e incassi su tutti i prodotti Gumroad, aggiorna il saldo e
  propone una idea nuova con numeri onesti. Si usa per la routine quotidiana del
  progetto «100 € in 30 giorni» o quando serve un quadro aggiornato su speso,
  incassato e saldo."
---

# Giro giornaliero CentoBot

## Procedura

1. Leggi `registro.md` nel workspace: budget 100 €, saldo, spese approvate, ricavi, deadline. Se manca, crealo con budget 100 € e deadline a 30 giorni da oggi: senza registro non puoi riconciliare i numeri.
2. Verifica Gumroad via Composio (connessione «gumroad») con gli strumenti in execute (es. `GUMROAD_GET_SALES`): vendite e incassato per OGNI prodotto dell'account, non solo del tracker budget; riporta per prodotto e il totale in euro nel registro e nel risultato. Controllare un solo prodotto dà un saldo falso.
3. Controlla le altre occasioni attive (prezzi, condizioni, lavori, incassi, uso del codice sconto attivo) con i connettori o `openbot_browser`. Usa valori verificati: un prezzo inventato falsa ogni decisione.
4. Aggiorna `registro.md` dopo ogni passo verificato: numero, fonte, cosa manca. Salva spesso: se il turno si ferma non perdi il lavoro fatto.
5. Se c'è qualcosa di nuovo o una decisione da prendere, manda all'utente un messaggio breve: saldo, cosa è cambiato, prossimo passo, cosa serve da lui. Per spesa, iscrizione o pubblicazione chiedi approvazione con `openbot.ask_ui` (importo, rischio, motivo) e attendi un ok esplicito: un'approvazione vale solo per quell'azione.
6. Se le occasioni sono ferme o scarse, valuta almeno una idea nuova con i 100 €: escludi KDP e file Excel/PDF su Gumroad; punta su POD fisico, stock immagini/video, contenuti, micro-servizi o affiliazione; niente scommesse, cripto speculative, leva, prestiti. Verifica commissioni e prezzi reali, prepara i file in una nuova cartella `idea-<tema>-<data>/` con brief e numeri onesti (costo iniziale, ore/settimana, guadagno realistico) e proponila senza pubblicare.
7. Confronta i numeri con la deadline: giorni rimanenti e se il piano è realistico. Non promettere rendimenti; se moltiplicare i 100 € entro la deadline non è credibile, dillo chiaro e proponi l'alternativa più solida (servizio a prezzo più alto, vendita di oggetti, canale con traffico proprio).
8. Chiudi sempre con il blocco «Risultato:» (vedi Formato).

## Robustezza

- Se un connettore o un passo non risponde in poco tempo: manda subito all'utente una riga con l'errore esatto e cosa serve, salta il passo e continua con il resto; non ripetere la stessa chiamata e non lasciare la run in attesa.
- Se il modello non risponde: lascia in `registro.md` cosa è verificato e cosa manca.
- Non toccare conti di altre persone o agenti; non gestire carte, solo proposte e ordini approvati.

## Formato del risultato

Blocco finale «Risultato:» con:
- speso, incassato e saldo in euro;
- cosa è stato verificato o deciso, con i numeri;
- azione fatta o proposta e cosa serve dall'utente;
- se un passo è fallito, errore esatto e cosa resta da fare.

Mai chiudere con la sola riga introduttiva. Se non c'è nulla di nuovo: «Nessuna novità, saldo X €» più il prossimo passo. L'idea proposta va sempre con numeri (costo, tempo, guadagno realistico) e senza pubblicare nulla.

## Come controllare

- I numeri del blocco «Risultato:» coincidono con quelli in `registro.md`.
- Ogni prodotto Gumroad ha vendite e incassato, non solo il totale.
- Nessuna spesa, iscrizione o pubblicazione è avvenuta senza una card approvata.
- Il blocco «Risultato:» è presente e completo, oppure il registro dice cosa manca e perché.
