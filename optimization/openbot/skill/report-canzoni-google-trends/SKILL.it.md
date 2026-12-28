---
name: Report canzoni Google Trends
description: "Genera il report giornaliero delle 4 canzoni più cercate in Italia, Germania, Francia, Inghilterra e Repubblica Ceca: usa il fork gtfa-fork come primo segnale per i numeri normalizzati, Google Trends via browser come fallback, integra fonti verificabili, traduzione, motivazione e spunti ItPhonk/spim/Traduzioni. Usalo quando l'utente chiede il report trend canzoni."
---

## Procedura

Regola fissa: se l'utente incolla di nuovo la procedura del report, non riscriverla e non chiedergli conferme; eseguila, applica subito ogni regola nuova o diversa e aggiorna la routine, perché la procedura salvata è la fonte operativa.

### 1. Primo segnale: CLI gtfa (fork nostro)
- Usa il fork nostro `gtfa-fork` (o `node /data/OpenBot/Shared/gtfa-fork/dist/cli.js`), non `npx google-trends-for-agent`. È il primo segnale per i numeri normalizzati.
- Usa SEMPRE `--geo` del mercato target (IT, DE, FR, GB, CZ) e `--json`; salva l'output con data e finestra temporale.
- Comandi: `ask` per il momentum di un termine; `compare` per 2-5 termini di scala simile; `snapshot` per curva completa e query correlate; `now` per il trending in tempo reale. Per più termini in una richiesta usa `batch "termine 1" "termine 2" --format tsv`.
- Esegui una query per coppia paese/brano con il geo corrispondente (IT, DE, FR, GB, CZ), limitandoti a 5 coppie.
- I numeri sono 0-100 RELATIVI, non conteggi assoluti: non confrontare snapshot diversi senza `--calibrate`.
- Leggi sempre `status` (ok/partial) e `warnings`: i buchi low-sample non sono zeri.
- `relatedQueries` può andare in rate limit: ritenta più tardi, non interpretarlo come nessun interesse.
- La cache su disco è attiva con scadenza per finestra: usa `--fresh` solo per dati aggiornati, `--no-cache` per un test. Non martellare Google Trends; su 429 aspetta e ritenta (il fork rispetta Retry-After), non leggere il vuoto come assenza di trend.
- Usa gtfa come primo segnale, mai come verità assoluta: scala relativa e campioni bassi ingannano.

### 1bis. Fallback: Google Trends via browser
- Se gtfa non è disponibile o fallisce, prova UNA sola volta il browser: apri un tab pulito in `openbot_browser` su `https://trends.google.com/trends/explore?geo=IT&time=now%207-d`, poi geo=DE, FR, GB, CZ.
- Se la pagina mostra 429 o 401/reCAPTCHA sui dati delle serie, non insistere e non ripetere il tentativo; passa al punto 3 e dichiara che i numeri Trends non sono verificati oggi.

### 2. Lettura dei dati via browser (se Trends risponde)
- Usa `evaluate()` in `openbot_browser.run_script`, non curl e non Python.
- GET `https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req=<JSON>` con `comparisonItem=[{keyword:<brano>,geo:<geo>,time:'now 7-d'}]`, `category:0`, `property:''`.
- Dal widget `TIMESERIES` prendi `token` e `request`.
- GET `https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req=<request con resolution:'DAY'>&token=<token>`.
- Leggi `timelineData[].value[0]` come interesse normalizzato 0-100 e spiega sempre che non è un conteggio assoluto, perché è una scala relativa di popolarità.
- Limite: al massimo 5 coppie paese/brano, con 2 secondi di pausa tra le chiamate, perché superare il limite causa il blocco.

### 3. Fonti di supporto verificabili
- Cerca sempre fonti pubbliche aggiornate: ytop.lt, ppc.land, recotop.com, YouTube Charts e Tavily per la ricerca web.
- Incrocia sempre con YouTube/TikTok/Spotify per capire il perché: gtfa dà solo il quanto.
- Cita link e data di lettura per ogni dato.
- Non inventare numeri, percentuali o classifiche.
- Se mancano i numeri normalizzati sia da gtfa sia dal browser, scrivi numero di ricerche non verificabile oggi invece di una cifra, perché una cifra non supportata sarebbe inventata.

### 4. Output in chat, in italiano per l'utente
- Scrivi una frase di sintesi.
- Tabella di 4 righe: canzone | paese | interesse o variazione % | perché | traduzione IT.
- Le righe devono venire dai 5 paesi richiesti (Italia, Germania, Francia, Inghilterra, Repubblica Ceca); se un paese non ha un brano verificato, escludilo invece di forzare un dato, perché la tabella deve restare verificabile.
- Grafico a barre in blocco `chart` solo se i numeri sono verificati via gtfa o browser; altrimenti omettilo, perché un grafico con dati non verificati è fuorviante.
- Il grafico a barre deve avere esattamente le stesse righe della tabella: stessi brani, stessi paesi e stesso ordine; non aggiungere barre per dati fuori tabella, perché un grafico diverso dalla tabella sembra un dato in più e confonde.
- Aggiungi una riga per canale con spunto concreto: ItPhonk, spim, Traduzioni.
- Chiudi con le fonti, link e data di lettura.

### 5. Limiti
- Non creare musica, non pubblicare, non scrivere ad altri agenti.
- Non aggiornare la Page dei trend: scrivi solo qui in chat, perché il report va consegnato a l'utente.

### 6. Nessun dato verificato
- Se né gtfa né browser danno numeri e non ci sono fonti verificati, riporta nessun dato verificato oggi e basta, perché non esistono basi per un report.

## Verifica del risultato
- Controlla che ci siano esattamente 4 righe, ognuna con traduzione IT e motivazione supportata da fonte con link e data.
- Controlla che la colonna interesse sia un valore normalizzato 0-100 verificato via gtfa o browser, mai un volume assoluto, e dica non verificabile solo se entrambe le fonti sono senza dati.
- Controlla che il grafico rispetti i criteri del punto 4.
- Controlla che i confronti usino `gtfa compare`, che siano stati letti `status` e `warnings` e che non siano stati confrontati snapshot senza `--calibrate`.
- Controlla che gli spunti ItPhonk/spim/Traduzioni siano presenti e che non sia stata creata o pubblicata musica né scritto ad altri agenti.
- Esegui il report ogni giorno.
