---
name: Libri low-content su Amazon KDP
description: "Crea e valida libri low-content (planner, diari, quaderni) da
  pubblicare su Amazon KDP come pipeline: ricerca nicchie con dati US/IT e
  strumenti gratuiti, bozza, revisione PDF/copertina secondo le linee guida KDP,
  metadati validati SEO e gate umano prima di ogni caricamento. Usala quando
  l'utente chiede un prodotto KDP a basso contenuto o un piano per venderlo con
  capitale basso."
---

# Procedura

## 1. Imposta mandato e pipeline
- Leggi il registro del progetto: budget, saldo, spese approvate, ricavi e deadline.
- Orchestra il lavoro come pipeline: ricerca nicchie, selezione e bozza, revisione PDF e copertina, metadati SEO, approvazione umana, caricamento in bozza. Non saltare una fase: ognuna produce un artefatto e un esito registrato.
- Registra nicchie, snapshot, libri, review, metadati e log nelle tabelle `kdp_*` man mano che la pipeline avanza; non eliminare righe esistenti.
- Non spendere, non iscriverti, non caricare e non pubblicare nulla senza un'approvazione esplicita dell'utente per quella singola azione: un'approvazione vale solo per quell'azione.
- Se il registro non esiste, crealo con il budget e la deadline concordati.

## 2. Ricerca nicchie con dati US/IT e strumenti gratuiti
- Parti da candidate specifiche, non da un quaderno generico: cerca un pubblico che si riconosce in una frase, un'occasione regalo e un acquisto ripetibile.
- Raccogli dati per paese, almeno US e IT: volume di ricerca, numero di competitor su Amazon e interesse della nicchia. Usa prima strumenti gratuiti e connettori già disponibili; non attivare servizi a pagamento senza approvazione.
- Usa l'autocomplete di Amazon e di Google per la query principale; conta i risultati su Amazon; apri i primi 10 prodotti e annota prezzo, recensioni, BSR, numero di pagine e posizionamento.
- Tratta il BSR solo come stima: convertilo con un calcolatore pubblico e dichiara che è una stima, non un dato ufficiale Amazon.
- Classifica le nicchie e salva i risultati in `kdp_*`.
- Decisione: se l'autocomplete non conferma la domanda nella lingua scelta, cambia lingua, mercato o nicchia. Non scegliere una nicchia solo perché la concorrenza è bassa.
- Se Amazon blocca il fetch, non inventare i numeri: fai la verifica manuale oppure dichiara il dato come non verificato.

## 3. Scegli mercato e posizionamento
- Parti dal marketplace dove esistono autocomplete e risultati reali nella lingua del pubblico: Amazon.com per l'inglese, Amazon.it per l'italiano. Non assumere che il mercato con meno concorrenza sia quello giusto.
- Scrivi titolo e sottotitolo con la keyword principale nelle prime parole, sotto i 200 caratteri, senza marchi, senza `free` o `best` e senza tutto maiuscolo.
- Prepara 7 slot keyword da massimo 50 caratteri, senza ripetere parole già presenti nel titolo; includi varianti senza accento e intento regalo.

## 4. Produci il manoscritto
- Definisci una struttura ripetibile: introduzione, sezioni principali, pagine speciali, note e disclaimer se ci sono consigli medici o finanziari.
- Per un diario o planner punta a circa 100 pagine utili; verifica comunque il minimo KDP per il formato scelto.
- Genera il testo con uno script o un flusso riproducibile, non a mano pagina per pagina.
- Verifica con uno script: numero di pagine, marker di sezione, assenza di parole vietate o claim assoluti, presenza del disclaimer.
- Non passare alla revisione senza una bozza completa e il suo esito registrato in `kdp_*`.

## 5. Revisione e impaginazione del PDF interno
- Usa il trim concordato, di norma 6x9 in.
- Applica i margini KDP per il numero di pagine: nel progetto 0,7 in orizzontale e 0,6 in verticale; aggiungi margine di sicurezza.
- Incorpora i font e controlla che ogni pagina abbia la dimensione esatta, per 6x9: 432x648 pt.
- Verifica pagina di copyright, disclaimer e coerenza tra testo, immagini e metadati del documento.
- Verifica il PDF con `pdfinfo` e `pdffonts`, poi con il Previewer KDP prima del caricamento.
- Registra la review in `kdp_*` e correggi prima di passare alla copertina.

## 6. Prepara la copertina wrap
- Calcola il dorso: pagine × spessore della carta. Per carta bianca usa il valore KDP corrente e arrotonda per eccesso. Ricalcola il dorso ogni volta che cambia il numero di pagine.
- Aggiungi bleed e area di sicurezza; usa 300 dpi e un profilo colore adatto a KDP.
- Controlla che dorso, larghezza e altezza corrispondano all'interno e al formato scelto.
- Verifica area barcode libera, safe zone, contrasto, gerarchia e leggibilità in thumbnail; fai una review visiva prima di considerarla definitiva.
- Genera l'arte a costo zero quando possibile e metti il blurb sul retro.
- Registra la review della copertina in `kdp_*`.

## 7. Prepara e valida la scheda SEO
- Prezza 9,99 € o 9,99 $: sotto 9,98 la royalty scende al 50%.
- Calcola la royalty con: prezzo × 60% − costo stampa, per la distribuzione Amazon. Verifica sempre il costo stampa nel calcolatore KDP.
- Esempio di controllo: 120 pagine b/n in Italia a 9,99 € rendono circa 3,80 € netti; a 6,99 € scendono a circa 1,31 €.
- Prepara descrizione, categorie, 7 keyword e nome d'autore. Non promettere rendimenti.
- Fai validare keyword, categorie e apertura della descrizione da una revisione SEO; salva la versione validata in `kdp_*`.

## 8. Chiedi approvazione, carica in bozza e pubblica
- Fai approvare con una card esplicita: nome d'autore, copertina, scheda, prezzo e caricamento. Indica importo, rischio e motivo.
- Carica solo in bozza dopo l'approvazione e registrala in `kdp_*`.
- Pubblica solo con un sì esplicito e separato: non premere Publish senza conferma.
- Non toccare conti o carte e non usare denaro non approvato.
- Se manca un dato necessario, come autore, contatto, marketplace o prezzo, fermati e chiedilo: non inventarlo.

# Come vuole il risultato
- Rispondi breve, in italiano, concreto, per euro: speso, incassato, saldo, prossimo passo.
- Se non c'è nulla di nuovo, scrivi solo `Nessuna novità, saldo X €` e, se c'è, il prodotto o l'idea proposta.
- Consegna file locali pronti e con nomi chiari: interno PDF, copertina, script di build e scheda KDP.
- Aggiorna il registro con i numeri verificati e le idee scartate con il motivo.
- Niente entusiasmo finto e niente promesse di rendimento.

# Come verificare
- Domanda confermata da autocomplete e conteggio risultati; dati mancanti dichiarati come tali.
- Dati delle nicchie US/IT e relative review salvati nelle tabelle `kdp_*`.
- Titolo e sottotitolo sotto i 200 caratteri; 7 keyword entro 50 caratteri, senza ripetere parole del titolo.
- PDF interno con pagine esatte, dimensioni corrette, font incorporati, margini KDP, copyright e disclaimer.
- Copertina con dorso calcolato e dimensioni coerenti con l'interno.
- Metadati validati SEO e salvati in `kdp_*`.
- Prezzo 9,99 e royalty ricalcolata, non stimata a memoria.
- Approvazione dell'utente registrata prima di ogni caricamento o pubblicazione; nessun upload senza gate umano.
