name: hermes-extraction-patterns
description: "Script hermes per extraction pattern skills/triggers/output: estrae pattern ricorrenti da prompt/istruzioni agenti, riduce ripetizioni e migliora qualità output."

version: 1

## Procedura

1. **Esegui la routine** alle 18:45 Europe/Rome (oppure manualmente: `openbot.run_routine hermes-extraction-patterns`).
2. **Lo script analizza** i prompt e le istruzioni degli agenti per rilevare pattern ricorrenti.
3. **Per ciascun prompt/istruzione:**
   - Identifica pattern strutturali (formato, tono, struttura richiesta)
   - Rimuove ripetizioni non essenziali
   - Suggerisce ottimizzazioni per ridurre token mantenendo qualità
4. **Salvataggio:** pattern estratti salvati in `shared/openbot-scripts/hermes/extracted-patterns.json`.
5. **Output:** stampare 1 riga con numero pattern estratti e 1 rina con eventuali suggerimenti di ottimizzazione.
6. **Integrazione Mem0:** pattern estratti registrati per tracking (budget 50K add/mese).

## Vincoli
- Orario fisso: 18:45 Europe/Rome (prima della routine modelli delle 19:00).
- Ogni pattern deve avere un'etichetta identificativa univoca.
- Le ottimizzazioni sono suggerite ma non imposte: decisione finale all'utente.
- Costo: 1 call API per batch di prompt (minimo), batch mode disponibile per >10 prompt.
- Formato output JSON: label, description, token_risparmio_stimato.

## Verifica
- Run manuale: `python skills-patterns.it.py` deve stampare "Pattern estratti: N" e "Suggerimenti: M".
- Run scheduled: la routine alle 18:45 Europe/Rome esegue i passi 2-5 automaticamente.
- Output atteso: esempio `Pattern estratti: 8, Suggerimenti: 3` seguito dal percorso del file JSON.

## Note
- Ispirazione da `hermes/skills-patterns`: estrazione pattern per agenti italiani.
- Si integra con la routine "Verifica settimanale usage Mem0" per tracciare gli estratti.
- Riduce consumo token rimuovendo ripetizioni non necessarie (stima: 10-15% in meno per prompt lunghi).
- Compatibile con tutti gli agenti: i pattern sono configurabili per ciascun agente.
- Riutilizzabile: gli stessi pattern possono essere applicati a prompt simili in futuro.