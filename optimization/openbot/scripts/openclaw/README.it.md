name: openclaw-route-messages
description: "Script per routing intenti messaggi chat: rileva l'intent e dirotta al handler appropriato, riducendo chiamate API sbagliate e consumo token."

version: 1

## Procedura

1. **Esegui la routine** alle 19:00 Europe/Rome (oppure manualmente: `openbot.run_routine openclaw-route-messages`).
2. **Il script analizza** il messaggio in arrivo usando mapping parole chiave per 5 intent principali:
   - `token_analysis`: report consumi, costi, modelli
   - `triage_jira`: issue Jira, assegnamenti, workflow
   - `prompt_optimization`: prompt, token, compressione
   - `qa_test`: test, screenshot, verifiche
   - `social_post`: pubblicazioni social, post
3. **Per ogni messaggio:**
   - Viene rilevate l'intent con punteggio parole chiave
   - Viene dirotto al handler designato (es. OptimizerBot per token, BackendBot per Jira)
   - Output: 1 riga JSON con intent, handler, azione
4. **Salvataggio:** risultati salvati in `.last-openclaw-YYYY-MM-DD` nella cartella agente.
5. **Integrazione Mem0:** intent rilevati registrati per tracking (budget 50K add/mese).

## Vincoli
- Orario fisco: 19:00 Europe/Rome (dopo routine modelli delle 19:10).
- Output: 1 riga JSON per messaggio processato.
- Mapping parole chiave: 5 intent principali + default.
- Nessuna modifica a messaggi chiusi o in review senza approvazione.
- Tool essenziali: solo rilevazione keyword, nessuna chiamata API esterna in questo script.

## Verifica
- Run manuale: `python openclaw.it.py` deve stampare output JSON per ciascun messaggio di esempio.
- Run scheduled: la routine alle 19:00 Europe/Rome esegue i passi 2-4 automaticamente.
- Output atteso: esempio `{"intent": "token_analysis", "handler": "OptimizerBot", "action": "Route to OptimizerBot for token analysis"}`.

## Note
- Ispirazione da `openclaw/openclaw`: routing lightweight per messaggi chat.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare i routing effettuati.
- Riduce consumo token evitando handler sbagliati (stima: 15-20% in meno chiamate errate).
- Compatibile con tutti gli agenti: gli handlers sono configurabili per ciascun agente.