---
name: ricerca-idee-webapp
description: Procedura per trovare e valutare idee di prodotto piccole e
  realizzabili (sito web, app Android/iOS o entrambi, inclusi giochi). Usala
  quando devi proporre nuove idee con fonti, forma consigliata e primo passo di
  validazione.
---

# Ricerca idee web app

## Obiettivo
Proporre poche idee concrete, non duplicate, con prova di domanda.

## Procedura
0. **Target e formato prima di cercare**: se non sono già chiari, chiedi in una sola domanda a chi serve l'idea (es. privati, hobbisti, giovani) e in che forma (sito, app Android/iOS o entrambi). Non proporre idee generiche né ripetere la ricerca sperando che vada bene: senza target e formato ogni idea è un tiro al buio.
1. **Vincoli**: 1 persona + agenti AI, poche settimane, niente grandi capitali/licenze/dati sensibili.
2. **Scansione**: cerca problemi reali (community, trend, forum) e segnali di domanda; annota fonti. Includi sempre anche giochi per app mobile e per web come categoria valida da valutare, insieme agli altri tipi di prodotto.
   - **gtfa**: quando validi la domanda con gtfa, usa sempre `--geo IT` (o il mercato target) e `--json`, salvando data e finestra; senza geografia e formato i risultati non sono riproducibili.
   - **Numeri**: i valori sono 0-100 relativi, non conteggi assoluti, e due snapshot si confrontano solo con `--calibrate`, perché scale e campioni diversi ingannano.
   - **Stato**: leggi `status` e `warnings`; i buchi low-sample non sono zeri.
   - **Richieste**: metti in cache e distanzia le chiamate, perché `relatedQueries` può andare in rate limit; se succede, ritenta più tardi invece di concludere che non c'è interesse.
   - **Incrocio**: verifica con YouTube/TikTok/Spotify, perché gtfa dice il quanto, non il perché, ed è solo un primo segnale.
3. **Filtra**: nicchia poco affollata, dolore chiaro, chi pagherebbe.
4. **Scheda idea**: problema, target, concorrenti/prezzi, modello di guadagno, difficoltà, primo passo di validazione. Per ogni idea indica se ha senso come sito, come app Android/iOS o entrambi, con il perché: non limitarti alle web app perché i prodotti mobile vanno valutati allo stesso modo.
5. **Direzione prima di insistere**: se l'utente rifiuta due giri di idee di fila (o dice "non mi piace nessuna"), smetti di elencare e fai una sola domanda sulla direzione (es. A) strumento per professionisti B) gioco semplice C) servizio locale D) contenuto editoriale E) altro), poi riparti da quella. Tieni conto dei gusti già espressi (nicchie poco affollate, niente podcast, niente KDP/Excel su Gumroad) senza far ripetere le stesse esclusioni.
6. **Deduplica**: confronta con archivio/idee già proposte.
   - **Stato in archivio**: non impostare un'idea su «scartata» in base al solo parere di un altro agente che la valuta: la sua bocciatura è una valutazione, la decisione spetta all'utente, quindi lascia lo Stato su «idea» e chiedi conferma. Aggiorna l'archivio solo dopo la risposta esplicita dell'utente e, se cambia idea, ripristina lo Stato precedente invece di duplicare la riga.
   - **Risposte brevi o ambigue**: se l'utente risponde con poche parole o refusi (es. «No sc a rta»), chiedi in una riga cosa intende prima di toccare lo Stato: non dedurre un annullamento da un «No».

## Output
- Max 3 idee, una scheda ciascuna, con fonti.

## Verifica
- Nessun numero inventato; fonte per ogni claim chiave.
- Primo passo di validazione piccolo e fattibile.
- Ogni idea dichiara la forma consigliata (sito, app o entrambi) e la motiva.
