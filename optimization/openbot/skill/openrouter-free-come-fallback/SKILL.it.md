---
name: OpenRouter free come fallback
description: Configura i modelli gratuiti di OpenRouter come fallback in
  OpenCode tramite un proxy locale che riscrive /v1 in /api/v1 e un provider
  personalizzato nell'interfaccia, senza modificare il runtime né spendere
  nulla.
---

# OpenRouter free come fallback

## Procedura

1. Verifica l'accesso diretto all'API OpenRouter usando la chiave già presente nel Vault (`OPENROUTER_API_KEY`), senza mostrarla. Testa ogni modello `:free` candidato con una chiamata reale e conserva solo quelli che rispondono correttamente.
   - Regola: non includere mai modelli non testati o con 429, timeout, errore 400 o risposta vuota.

2. Avvia un proxy locale persistente su `127.0.0.1:8788`.
   - Deve inoltrare a `https://openrouter.ai`.
   - Deve riscrivere il prefisso del path `/v1` in `/api/v1`.
   - Deve conservare l'header `Authorization` e gli altri header della richiesta.
   - Regola: non modificare il binario o il runtime di OpenCode; il proxy è l'unica correzione del percorso.

3. Verifica il proxy prima di toccare la configurazione.
   - Controlla che il processo sia attivo.
   - Esegui una chiamata di prova al proxy e conferma HTTP 200.
   - Regola: se il proxy non risponde, fermati e ripristina lo stato precedente; non aggiungere provider non funzionanti.

4. Aggiungi OpenRouter come provider personalizzato dall'interfaccia OpenCode, non modificando manualmente `opencode.json`.
   - Percorso UI: Server settings > Providers > Custom provider > Add.
   - Nome: `openrouter-proxy`.
   - Tipo: OpenAI-compatibile.
   - Base URL: `http://127.0.0.1:8788/v1`.
   - API key: seleziona `OPENROUTER_API_KEY` dal Vault; non incollarla in chiaro.
   - Modelli: solo i modelli `:free` già testati e funzionanti.
   - Regola: una voce scritta a mano nel file non viene letta senza riavvio e senza secret cifrato; usare sempre la UI.

5. Presenta all'utente gli elementi in formato copiabile: nome provider, tipo, base URL, riferimento alla chiave nel Vault e lista esatta dei modelli.
   - Regola: non esporre mai il valore della chiave.

6. Verifica che il provider compaia nel catalogo (`list_models`).
   - Se non compare, il runtime carica i provider all'avvio e non si aggiorna dinamicamente.
   - Regola: non riavviare il processo principale senza OK esplicito dell'utente, perché interrompe gli agenti in produzione.

7. Testa ogni modello attraverso il runtime, non solo via curl o proxy.
   - Usa il formato `openrouter-proxy/<modello>`.
   - Accetta solo modelli che restituiscono una risposta valida.
   - Regola: escludi modelli con rate limit, timeout o errore 400, anche se funzionano via API diretta.

8. Aggiorna le catene degli agenti solo dopo la verifica runtime.
   - Aggiungi i modelli funzionanti come fallback.
   - Mantieni invariate le catene operative finché il nuovo provider non è confermato nel catalogo.
   - Regola: nessuna spesa; usare solo modelli `:free`.

9. Mantieni il proxy in esecuzione.
   - Controlla periodicamente processo e risposta HTTP 200.
   - Regola: se il proxy si ferma, i modelli `openrouter-proxy` diventano inutilizzabili; non rimuovere i fallback esistenti prima di confermare il ripristino.

## Risultato atteso

I modelli free di OpenRouter diventano disponibili come fallback centrali, riducendo il carico sugli altri provider gratuiti, senza modificare il runtime e senza costi.

## Verifica

- Proxy attivo e test HTTP 200.
- Provider `openrouter-proxy` visibile nel catalogo.
- Ogni modello aggiunto testato con risposta valida via runtime.
- Catene aggiornate solo dopo verifica.
- Nessuna chiave o segreto mostrato.
