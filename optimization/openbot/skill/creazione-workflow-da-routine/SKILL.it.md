---
name: Creazione workflow da routine
description: "Converte le routine attive in workflow OpenBot: elenca routine_id,
  titolo, orario/fuso, agentId e istruzione di ogni routine attiva, chiede
  all'utente di creare il workflow in chat (trigger, nodo agent, nodo output
  notify, archi) e poi di mettere in pausa le routine originali. Usare per
  migrare routine senza duplicare le esecuzioni."
---

# Creazione workflow da routine

## Procedura

1. Leggere le routine proprie
   - Eseguire `openbot.list_routines` senza `agentId`.

2. Leggere le routine degli altri agenti
   - Per ciascun agente proprietario, ottenere l'`agentId` con `openbot.list_agents`.
   - Eseguire `openbot.list_routines agentId=<id>` per ciascun agente.

3. Leggere le routine di canale
   - Aprire il database di sola lettura `/data/.config/OpenBot/openbot.db`, tabelle `projection_channel_routines` e `projection_agent_routines`.
   - Se non accessibile, segnalarlo nel rapporto.

4. Verificare i workflow esistenti
   - Per ogni routine trovata, eseguire `openbot.read_workflow` con il titolo della routine.
   - Se esiste già un workflow con lo stesso titolo, saltare la conversione.

5. Convertire le routine non ancora convertite
   - Per ciascuna, elencare all'utente: `routine_id`, titolo, orario, fuso, `agentId`, istruzione completa.
   - Chiedere all'utente di creare il workflow nella chat OpenBot con `openbot.edit_workflow` senza `workflowId`, passando:
     - `title` = nome della routine
     - `trigger` = stesso orario e fuso della routine
     - nodo `agent` = stesso `agentId` e stessa istruzione della routine
     - nodo `output` = `target: notify`
     - `edges`: trigger → agent → output
   - Dopo la creazione del workflow, mettere in pausa la routine originale:
     - propria → `openbot.update_routine active:false`
     - di altro agente → `openbot.send_message` al proprietario chiedendo di impostare `active:false`, senza altre modifiche
     - di canale → annotare "da fare da una persona nel canale" (le modifiche di routine di canale richiedono richiesta umana diretta nel canale).

6. Rapportare l'esito
   - Elencare workflow creati, routine messe in pausa, richieste di pausa inviate ai proprietari e routine di canale bloccate in attesa di azione umana.

## Regole

- Non usare `openbot.edit_workflow` da agente: solo una persona direttamente nella chat OpenBot può creare, cancellare o eseguire un workflow. Non riprovare, l'operazione resta negata.
- Non delegare a Configuratore: è anch'esso un agente e incontra lo stesso blocco.
- Elencare tutte le routine all'utente prima di chiedere la creazione dei workflow, per non saltare conversioni.
- Creare il workflow prima di mettere in pausa la routine originale, per non lasciare scoperta l'esecuzione.
- Non modificare le routine di canale da agente: servono richieste umane dirette nel canale.
- Non includere date, numeri PR o issue, citazioni dell'utente, segreti o dati personali nel rapporto.

## Risultato atteso e verifica

- Ogni routine attiva ha un workflow corrispondente con stesso titolo, trigger, agente, istruzione e nodo output notify.
- Le routine originali convertite sono in pausa (`active:false`).
- Il rapporto elenca i workflow creati, le pause effettuate, le richieste inviate ai proprietari e le routine di canale in attesa di azione umana.
