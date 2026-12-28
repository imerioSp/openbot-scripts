---
name: Catalogo concorsi Perkolo
description: "Prepara e aggiorna il catalogo pubblico dei concorsi gratuiti della sezione Concorsi di Perkolo: cerca piste, verifica pagina ufficiale e regolamento, applica il quality gate, scrive la tabella e esporta contests.json. Usala per la routine giornaliera del catalogo Perkolo."
---

# Catalogo concorsi Perkolo

## Contesto
Routine separata da quella personale: non iscriverti, non compilare moduli, non fare giocate e non toccare la tabella personale `concorsi`. Lavora solo sul catalogo pubblico Perkolo. Preferisci i connettori MCP al browser quando fanno la stessa cosa.

## Procedura

### 1. Prepara la run
- Leggi il catalogo esistente dalla tabella OpenBot `perkolo_concorsi` con `openbot.query_data`.
- Rispetta il budget giornaliero configurato (ricerche web, richieste HTTP, candidati, pubblicazioni).
- Ricorda i limiti fissi: cap totale di 100 concorsi attivi e massimo 2 concorsi per organizzatore per run.
- Prepara la deduplica per `url_ufficiale` o `slug`.
- Non riutilizzare concorsi già presenti come nuovi candidati.

### 2. Cerca candidati
- Usa ricerca web e fetch delle pagine in italiano, con query come «concorso gratuito senza acquisto», «regolamento concorso», «calendario avvento concorso», «giveaway ufficiale», «concorso letterario gratuito», «contest fotografico gratuito», «concorso Instagram regolamento» e varianti per brand noti.
- Considera aggregatori e listoni solo come pista: la fonte ufficiale è sempre il sito dell'organizzatore.
- Ammetti concorsi a premio di brand o enti gratuiti e senza acquisto obbligatorio, e contest creativi gratuiti.
- Ammetti i concorsi con attività social, ma registra l'attività richiesta nei requisiti e usa la categoria `social` quando il canale è il social.
- Escludi concorsi con acquisto obbligatorio, pagamento, abbonamento, lotterie o meccaniche gambling.
- Assegna la categoria: `viaggi`, `buoni`, `prodotti`, `esperienze`, `creativi`, `social`, `altro`.

### 3. Verifica la fonte
- Per ogni candidato apri la pagina ufficiale e il regolamento ufficiale.
- Entrambi devono rispondere 200. Controlla lo status con una richiesta esplicita, per esempio `curl -sS -o /dev/null -w '%{http_code}' <url>`.
- Se il fetch web del regolamento fallisce perché è un PDF (`Unsupported fetched file content type: application/pdf`), non scartare il concorso: scarica il PDF e estrai il testo in locale con `pdftotext`, per esempio `pdftotext regolamento.pdf -` oppure `pdftotext regolamento.pdf regolamento.txt`.
- Riporta nel catalogo quale fonte è stata realmente letta.
- Se dopo questi tentativi una fonte ufficiale resta irraggiungibile, scarta per `no_regulation` o `bad_link` secondo il caso.

### 4. Estrai i dati dal regolamento
Leggi e riporta solo ciò che è scritto: promotore, premio e valore, date di inizio e fine, requisiti (acquisto, età, account, attività social), ambito territoriale e divieto di partecipazione automatizzata.
- Se il regolamento vieta mezzi automatizzati, non iscriverti e segnala il concorso come solo informativo.
- Se un campo non è nel regolamento, lascialo nullo e scrivilo nelle note.
- Non inventare mai dati.

### 5. Applica il quality gate
Scarta con il motivo appropriato:
- `paid_entry`: non gratuito o acquisto obbligatorio.
- `no_regulation`: regolamento ufficiale non raggiungibile.
- `missing_promoter`: organizzatore non identificabile.
- `out_of_italy`: non partecipabile dall'Italia.
- `expired`: scaduto.
- `duplicate`: già nel catalogo.
- `bad_link`: pagina ufficiale non raggiungibile (non 200).

### 6. Scrivi in tabella
- Inserisci o aggiorna i concorsi verificati nella tabella `perkolo_concorsi` con `openbot.execute_data`.
- Campi: `slug`, `titolo`, `organizzatore`, `premio`, `premio_valore`, `categoria`, `inizio`, `fine`, `regione`, `requisiti`, `richiede_acquisto`, `richiede_account`, `eta_minima`, `url_ufficiale`, `url_regolamento`, `ultimo_controllo`, `verificato`, `stato`, `motivo_scarto`, `fonte`, `note`, `creato_il`, `aggiornato_il`.
- Usa `stato` = `attivo`, `scaduto` o `archiviato`.
- Se il concorso esiste già, aggiorna `ultimo_controllo` e i campi cambiati; non inserire doppioni.
- Archivia come `scaduto` i concorsi con `fine` passata.
- Scrivi il microcopy breve della card nel campo `note` con il prefisso «Microcopy card: », così tabella ed export restano allineati.

### 7. Esporta il catalogo
- Esporta i soli concorsi attivi in `/data/OpenBot/Shared/perkolo/data/contests.json`.
- Usa `schema_version` 1.1 con `generated_at`, `schema`, `count` e `contests[]`.
- Ogni voce deve contenere i campi produttori previsti dallo schema, con slug unici, date ISO e URL https.
- Valida il file prima di considerarlo pronto: JSON valido, conteggio coerente, slug unici, campi obbligatori presenti.

### 8. Pubblica le modifiche
- Committa solo il file del catalogo, senza toccare `offers.json`, `candidates.json` o i contatori.
- Se il push diretto sul branch protetto viene rifiutato, apri una PR invece di ritentare il push diretto.
- Se la CI è bloccata per una causa esterna (per esempio il limite di spesa di GitHub Actions), non restare in attesa: chiedi a l'utente l'ok esplicito al merge manuale. Con quell'ok mergia (override admin se serve) e chiedi a DevOpsBot il deploy in produzione.
- Avvisa DevOpsBot per il deploy quando il catalogo è pronto.
- Dopo il deploy verifica la home della sezione Concorsi e una scheda nuova (HTTP 200) e riporta l'esito.

## Come vuole il risultato il richiedente
Un solo messaggio finale, breve e in italiano, con: concorsi pubblicati, concorsi scartati e motivo, totale attivo, stato dell'export e del deploy, errori o blocchi. Niente dettagli inutili e niente messaggi intermedi.

## Come controllare
- Tabella ed export devono coincidere per conteggio e campi principali.
- Solo concorsi con pagina ufficiale e regolamento verificati.
- Nessun doppione e nessun concorso scaduto tra gli attivi.
- Ogni scarto ha un motivo del quality gate.
- Il file `contests.json` è JSON valido con slug unici, date ISO e URL https.
- La PR (se aperta) ha CI verde prima del deploy, oppure il deploy manuale è stato autorizzato esplicitamente da l'utente.
