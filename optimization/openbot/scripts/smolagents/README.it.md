name: smolagents-ottimizza-prompt
description: "Script per ottimizzare i prompt usando un toolset essenziale (smolagents): riduce token e costo mantenendo qualità. Riutilizza logica di compressione da hermes-agent."

version: 1

## Procedura

1. **Esegui la routine** alle 18:30 Europe/Rome (oppure manualmente: `openbot.run_routine smolagents-ottimizza-prompt`).
2. **Inserisci il prompt** da ottimizzare (oppure passa un file .prompt come argomento).
3. **Lo script rimuove:**
   - Righe duplicate e placeholder eccessivi
   - Istruzioni non essenziali
   - Riduce a 1-2 esempi rappresentativi invece di molti
4. **Imposta un limite massimo di token** (default 2000, regolabile).
5. **Output:** stampare 1 riga con il prompt ottimizzato e 1 riga con il risparmio token.
6. **Salva** la versione ottimizzata in `.last-smolagents-YYYY-MM-DD` nella cartella dell'agente.

## Vincoli
- Orario fisco: 18:30 Europe/Rome (prima della routine modelli delle 19:00).
- Output: massimo 2 righe (prompt ottimizzato + meta).
- Riduzione token attesa: minimo 10%, target 30% per prompt lunghi.
- Nessuna rimozione di istruzionicritical per la task (es. regole WCAG, formati richiesti).
- Tool essenziali solo: db_query, token_count, format_output.

## Verifica
- Run manuale: `python smolagents.it.py` deve stampare il prompt ottimizzato e il risparmio token.
- Run scheduled: la routine alle 18:30 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: esempio `Risparmio: 150 token (25% riduzione)` seguito dal prompt compresso.

## Note
- Ispirazione da `huggingface/smolagents`: framework leggero per agenti con tool minimali.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare i risparmi accumulati.
- Compatibile con tutti gli agenti: il risparmio si accumula su Mem0.