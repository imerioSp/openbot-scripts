name: triage-jira-myp-veloce
description: "Script per triage rapido issue Jira MYP: legge le issue assegnate/non assegnate, genera 1 commento per bot, aggiorna stato/assegnatario se il tool lo permette. Riutilizza la logica già scritta nelle outbox della routine "Triage issue Jira e KDP" (23/12 07:00)."
version: 1

## Procedura

1. **Esegui la routine** alle 07:00 Europe/Rome (oppure manualmente: `openbot.run_routine triage-jira-myp-veloce`).
2. **Leggi le issue Jira** assegnate al bot corrente usando il tool Jira disponibile in Composio (o via API se configurato).
3. **Per ogni issue:**
   - Se status = "To Do" e nessun assegnatario: imposta assegnatario al bot corrente e aggiungi commento "🤖 Automated triage: assegnato a bot corrente per revisione".
   - Se status = "In Progress" da > 48h senza aggiornamenti: cambia stato in "Blocked" e aggiungi commento "⚠️ Blocco segnalato: nessun aggiornamento da 48h".
   - Se issue già triageata oggi: salta (check data run).
4. **Aggiorna stato/assegnatario** solo se il tool Jira lo permette (permissions check).
5. **Output**: stampare 1 riga per issue triageata: `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
6. **Non modificare issue chiuse o in Review** senza approvazione esplicita.

## Vincoli
- Orario fisco: 07:00 Europe/Rome (prima della routine modelli delle 07:40).
- Output: massimo 1 riga per issue triageata.
- Tool: Composio Jira o API key nel Vault.
- Idempotenza: check data run corrente prima di modificare.
- Nessuna modifica a issue chiuse/In Review senza approvazione del proprietario del progetto.

## Verifica
- Run manuale: `python triage_jira.py` deve stampare righe `ID: XXXX - Stato: YYYY - Assegnato a: ZZZZ`.
- Run scheduled: la routine alle 07:00 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: esempio `IME-123 - Stato: Blocked - Assegnato a: BackendBot`.

## Note
- Riutilizza la logica già scritta nelle outbox della routine "Triage issue Jira e KDP" (23/12 07:00).
- Se tool Jira non disponibile, segnala "Tool Jira non configurato: salta triage".
- Budget token: minimo (1 call API per issue).