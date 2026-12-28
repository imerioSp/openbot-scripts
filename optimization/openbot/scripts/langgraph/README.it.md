name: langgraph-ridisegno-chain
description: "Script langgraph per ridisegno catene agenti a grafo con retry limitati: riduce chiamate API ridondanti e consumo token riorganizzando i modelli in grafi direzionali aciclici."

version: 1

## Procedura

1. **Esegui la routine** alle 19:15 Europe/Rome (oppure manualmente: `openbot.run_routine langgraph-ridisegno-chain`).
2. **Lo script carica** le catene agenti dai file di backup/configurazione esistenti.
3. **Per ogni catena:**
   - Estrae nodi unici con i relativi modelli
   - Crea edge di fallback e retry limitate tra i modelli
   - Ordina i modelli free-tier prima dei paid
   - Rimuove nodi duplicati o catene lunghe non necessarie
4. **Output:** stampare 1 riga con il numero di catene ridisegnate e 1 riga con il grafico risultante in formato leggibile.
5. **Salvataggio:** risultati salvati in `.last-langgraph-YYYY-MM-DD` nella cartella agente.
6. **Integrazione Mem0:** grafi ridisegnati registrati per tracking (budget 50K add/mese).

## Vincoli

- Orario fisso: 19:15 Europe/Rome (dopo routine modelli delle 19:00).
- Output: massimo 2 righe (numero catene + sintesi grafico).
- Priorità free-tier: i modelli gratuiti devono apparire prima di quelli a pagamento.
- Nessuna rimozione di modelli critical per la task (es. modelli principali per qualità).
- Tool essenziali: solo riorganizzazione logica, nessuna chiamata API esterna in questo script.

## Verifica

- Run manuale: `python chain-redesign.it.py` deve stampare il numero di catene analizzate e il grafico risultante.
- Run scheduled: la routine alle 19:15 Europe/Rome esegue i passi 2-4 automaticamente.
- Output atteso: esempio `Catene ridisegnate: 36` seguito dalla sintesi dei nuovi grafi.

## Note

- Ispirazione da `langchain-ai/langgraph`: framework per grafi di agenti con retry limitati.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare i ridisegni effettuati.
- Riduce consumo token evitando chiamate modello ridondanti (stima: 20-25% in meno).
- Compatibile con tutti gli agenti: i grafi sono configurabili per ciascun agente.
- I graph risultanti possono essere applicati aggiornando i file `catene-agenti*.json`.