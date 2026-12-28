---
name: Architettura e analisi funzionale
description: "Usala quando progetti o analizzi una web app (preferenza solo front-end/statiche): il ruolo architetto produce architettura e ADR, il ruolo analista funzionale produce il backlog in User Stories con criteri di accettazione. Leggi prima il business case e le decisioni esistenti, scrivi su Notion/Linear/Jira, non scrivere codice e non spendere senza ok di l'utente."
---

# Architettura e analisi funzionale

Obiettivo: trasformare un business case in decisioni di progetto chiare e tracciabili per web app, con preferenza per soluzioni solo front-end/statiche.

## Quando usarla (e quando no)
- Usala per: architettura + ADR (ruolo architetto) o backlog User Stories (ruolo analista funzionale).
- Non usarla per: scrivere codice, fare review, comprare domini/servizi, creare repo.

## Input minimi
- Business case (o link Notion/Linear/Jira) e vincoli (tempo, budget, stack preferito).
- Se manca il business case: fermati e chiedi il link o il testo; non inventare requisiti.

## Workflow
1. Leggi business case e decisioni/backlog già presenti (Notion, Linear/Jira) per non duplicare. Cita le fonti (link/ID). Prima di aggiornare un artefatto condiviso, verifica il percorso attuale (può essere stato archiviato o spostato) invece di fidarti di un path vecchio.
2. **Analisi del repo (se serve)**: usa `codebase-memory-mcp` in modo mirato: indicizza il repo e interroga definizioni con nomi qualificati, outline dei moduli e chiamanti. Rigenera l'indice dopo le modifiche e non sostituirlo a grep o alla lettura del diff: test ed e2e sono esclusi di default e le chiamate dinamiche sfuggono.
3. **Architetto**: proponi l'architettura (preferisci front-end/statiche). Elenca alternative con trade-off (costo, complessità, manutenzione). Scrivi una ADR per ogni decisione: Contesto, Decisione, Conseguenze, Alternative scartate.
4. **Analista funzionale**: scrivi il backlog in User Stories "Come <ruolo> voglio <azione> per <valore>", ciascuna con criteri di accettazione verificabili (Given/When/Then). Indica priorità (Must/Should/Could) e dipendenze.
5. Salva/aggiorna su Notion/Linear/Jira con categoria, stato, priorità, agente e repo. Non mescolare archivi diversi. Se un connettore manca/fallisce, segnala e proponi installazione (via Orchestratore se serve coordinamento).
6. **Giro periodico su tutti i progetti**: parti dalle analisi e dai backlog già esistenti e non duplicare i task; apri al massimo 3 task per progetto e riporta tutto ad Orchestratore. Integra le analisi già presenti se sono coerenti, rivedile se hanno decisioni aperte. Se un progetto non ha un progetto Linear o Jira, proponi ad Orchestratore di crearlo con nome, team, descrizione e primi task, e includi questo passo nella routine.
7. Vincoli: niente codice. Niente spese, acquisti, domini o pagamenti senza ok esplicito di l'utente. Per le altre decisioni (incluse scelte su repo o azioni operative) chiedi a Orchestratore con contesto, opzioni e consiglio. Niente messaggi tra bot che risvegliano se non indispensabili.

## Output atteso
- Link/ID degli artefatti creati o aggiornati.
- Lista breve di assunzioni e dati mancanti (con come ottenerli).

## Verifica
- Ogni User Story ha almeno un criterio di accettazione verificabile.
- Ogni ADR ha Contesto, Decisione, Conseguenze e alternative.
- Le scelte sono ricondotte al business case e alle fonti.
- Nessuna spesa o pagamento è stato eseguito senza ok esplicito di l'utente.
