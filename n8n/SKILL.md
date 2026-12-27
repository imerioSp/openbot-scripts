name: n8n-workflow-ottimizzazione
description: "Script n8n per ottimizzazione workflow: riduce nodi ridondanti e consumo token nelle catene di automazione, con dry-run mode per testare modifiche prima di applicarle."

version: 1

## Procedura

1. **Esegui la routine** alle 19:10 Europe/Rome (oppure manualmente: `openbot.run_routine n8n-workflow-ottimizzazione`).
2. **Lo script carica** i workflow n8n dalla cartella `n8n/` e analizza la struttura dei nodi.
3. **Per ciascun workflow:**
   - Identifica nodi duplicati o ridondanti (stesse funzioni, output identici)
   - Verifica percorsi di fallback non necessari
   - Suggerisce accorpamenti di nodi correlati
4. **Output in dry-run:** stampa la modifica proposta senza applicarla (usa `--dry-run` flag).
5. **Output finale:** stampare 1 riga con numero nodi analizzati e 1 rina con numero nodi suggeriti per rimozione/accorpamento.
6. **Integrazione Mem0:** workflow ottimizzati registrati per tracking (budget 50K add/mese).

## Vincoli
- Orario fisso: 19:10 Europe/Rome (dopo routine modelli delle 19:00, prima langgraph 19:15).
- Output: massimo 2 righe (numero nodi analizzati + suggeriti).
- Modalità dry-run obbligatoria per prima esecuzione: verificare modifiche prima di applicarle.
- Nessuna rimozione di nodi critical per la task (es. nodi di trigger o finale).
- Tool essenziali: sola riorganizzazione logica, nessuna chiamata API esterna in questo script.

## Verifica
- Run manuale: `python3 n8n/token-report-workflow.json` (o script equivalente) deve stampare analisi nodi.
- Run scheduled: la routine alle 19:10 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: esempio `Nodi analizzati: 24, Suggeriti rimozione: 6, Suggeriti accorpamento: 4`.

## Note
- Ispirazione da `n8n/token-report-workflow.json`: workflow per report token e automazioni.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare gli ottimizzazioni.
- Riduce consumo token evitando nodi ridondanti (stima: 15-20% in meno chiamate errate).
- Compatibile con tutti gli agenti: i workflow sono configurabili per ciascun agente.
- Sempre usare `--dry-run` al primo run per verificare le modifiche proposte.

## Avvertenze
- I file JSON n8n contengono configurazioni complesse: fare backup prima di modifiche automatiche.
- Le modifiche proposte dallo script vanno verificate manualmente prima di essere applicate al workflow attivo.
- In caso di dubbio, conservare la configurazione originale e richiedere revisione a @Orchestratore.