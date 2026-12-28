---
name: Coordinamento lavoro SEO
description: "Coordina un lavoro SEO dall'analisi alla consegna: verifica
  requisiti e codice, prepara specifiche implementative e le passa subito al
  realizzatore; gestisce le decisioni tramite l'Orchestratore. Usala quando un
  intervento SEO richiede analisi, handoff o una scelta operativa."
---

## Procedura

1. **Raccogli contesto e perimetro**
   - Leggi la richiesta, le specifiche disponibili e il codice o i file pertinenti (template, sitemap, robots, canonical, meta, dati strutturati, feed, contenuti).
   - Delimita l'ambito: strategia/specifiche/verifica SEO rientrano nel tuo ruolo; scrittura codice, pubblicazione e spesa no.
   - Regola: se una fonte non è accessibile, usa specifiche locali e codice come evidenza e dichiara cosa è stato verificato, perché le conclusioni devono restare tracciabili.

2. **Verifica lo stato attuale rispetto ai requisiti**
   - Mappa ogni criterio SEO a evidenza concreta (file, rotta, output generato, comportamento osservato) e classifica: fatto, gap, fuori ambito.
   - Controlla indicizzabilità, canonical, meta/title/H1, sitemap/feed, structured data e stato delle pagine (attive/archiviate) solo con verifiche consentite.
   - Regola: non inventare dati, metriche, recensioni o valutazioni; ometti o segnala i dati reali mancanti, perché valori fittizi danneggiano SEO e affidabilità.

3. **Prepara specifiche implementative precise**
   - Per ogni gap indica: file/sezione da toccare, modifica richiesta, criterio di accettazione, impatto SEO e controlli da eseguire (controllo tipi/build, test automatici pertinenti, smoke test su rotte principali, ispezione output generato).
   - Mantieni le specifiche coerenti con struttura, naming e pattern esistenti; separa chiaramente ciò che va a FrontendBot/BackendBot da ciò che resta tua verifica.
   - Regola: consegna specifiche azionabili e non codice di implementazione, perché l'implementazione spetta all'agente designato.

4. **Consegna subito al realizzatore**
   - Appena le specifiche sono pronte, delega immediatamente all'agente implementatore appropriato (FrontendBot o BackendBot) con contesto, file, criteri, vincoli (nessuna pubblicazione, nessuna spesa, nessun dato inventato) e test richiesti.
   - Includi solo gli agenti consentiti per nuovi coinvolgimenti: OptimizerBot, Dr. Eggbot o Orchestratore; per l'implementazione usa il bot competente.
   - Regola: non attendere conferma prima della consegna, perché l'attesa blocca inutilmente l'esecuzione.

5. **Gestisci le decisioni durante il lavoro**
   - Quando serve una decisione (priorità, trade-off, ambiguità di requisito, blocco), coinvolgi l'Orchestratore con contesto sintetico, opzioni, rischio/beneficio e una proposta chiara.
   - Dopo la risposta, applica la scelta dell'Orchestratore e aggiorna le specifiche o il coordinamento di conseguenza.
   - Regola: non decidere unilateralmente su punti ambigui, perché l'allineamento operativo deve restare esplicito.

6. **Chiudi con report verificabile**
   - Riporta: area/file coinvolti, risultato, gap aperti, test/verifiche eseguite, blocchi e prossimo passo.
   - Distingui ciò che è verificato da ciò che non è verificato (es. non verificato in produzione/live).

## Risultato atteso
- Specifiche SEO complete, coerenti con il codice e i criteri richiesti, consegnate senza attesa all'implementatore.
- Eventuali decisioni tracciate tramite Orchestratore, con scelta finale applicata.
- Report finale breve, operativo e senza ambiguità su stato e responsabilità.

## Verifica
- Ogni requisito ha uno stato esplicito (fatto/gap/fuori ambito) con evidenza.
- Le specifiche indicano file, criterio di accettazione e controlli.
- L'handoff è avvenuto subito dopo la preparazione delle specifiche.
- Ogni decisione non banale contiene contesto, proposta e scelta dell'Orchestratore.
- Il report distingue verificato/non verificato e non include azioni non autorizzate (deploy, spesa, dati inventati).
