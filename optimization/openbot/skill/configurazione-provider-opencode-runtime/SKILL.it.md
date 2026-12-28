---
name: Configurazione provider OpenCode runtime
description: Configura e verifica un provider nel runtime OpenCode e nel
  catalogo OpenBot, aggiungendo le credenziali server e testando l'accesso con
  un modello. Usala quando un provider deve essere abilitato, esposto agli
  agenti o risulta non disponibile nel runtime.
---

## Procedura

1. **Dichiara l'azione**
   - Prima di modificare, spiega in una riga cosa farai e quale file o interfaccia toccherai.
   - Regola: non modificare la configurazione senza preavviso, perché l'utente deve poter confermare l'impatto.

2. **Recupera la credenziale in modo sicuro**
   - Ottieni la chiave o il token del provider da una fonte sicura (vault o modulo segreti). Non copiarla in chat, log, commit o output.
   - Per un provider custom del catalogo OpenBot, fai inserire la chiave in Server settings → Providers: non chiederla in chat.
   - Regola: non esporre mai la credenziale, perché le credenziali non devono essere divulgate.

3. **Configura il provider nel runtime OpenCode**
   - Modifica `/data/.config/opencode/opencode.json` aggiungendo o aggiornando la sezione del provider con le credenziali server richieste. Applica una modifica minima e preserva la struttura JSON esistente.
   - Regola: inserisci la credenziale nel file di configurazione server del runtime, non solo nel vault per-agente, perché il runtime OpenCode legge le credenziali dal file di configurazione server.

4. **Esponi il provider nel catalogo OpenBot**
   - Non scrivere `openbot-custom-providers-v1.json` da shell: le chiavi sono cifrate dal secure storage e si rischia di rompere i provider esistenti.
   - Fai aggiungere il provider da Server settings → Providers (solo owner/admin) con base URL e modelli, allegando la chiave dal Vault.
   - Regola: passa dall'interfaccia, perché solo l'app cifra correttamente la chiave e preserva gli altri provider.

5. **Riavvia il runtime OpenCode**
   - Riavvia OpenBot/OpenCode dopo ogni modifica dell'endpoint.
   - Regola: finché non si riavvia, `openbot.list_models` mostra `models: []` e il provider non è assegnabile agli agenti, perché OpenCode carica l'ultima modifica solo al riavvio o al termine del turno corrente.

6. **Verifica la visibilità del provider**
   - Esegui `opencode models` e controlla che il provider e i suoi modelli siano elencati. Se utile, filtra: `opencode models | grep <provider>`.
   - Controlla anche `openbot.list_models`: il provider custom deve comparire con i suoi modelli, non `models: []`.
   - Decisione: se il provider non appare, verifica sintassi e struttura del JSON e i campi richiesti prima di ripetere il test, perché una configurazione malformata impedisce al runtime di caricare il provider.

7. **Assegna agli agenti solo dopo il caricamento**
   - Assegna il provider solo quando i modelli sono visibili; prima controlla quanti modelli ha già la catena dell'agente.
   - Regola: non inserire un provider temporaneo o a scadenza in una catena piena senza richiesta esplicita, perché serve sostituire un modello già testato e programmare la rimozione prima della scadenza.

8. **Testa con una chiamata reale**
   - Esegui una chiamata reale a un modello piccolo/economico del provider (preferibilmente free) con un prompt minimo.
   - Decisione: se il provider è visibile ma il modello restituisce errore provider, riprova con un altro modello piccolo dello stesso provider, perché l'errore può dipendere dal singolo modello e non dalla validità della chiave.
   - Regola: non dichiarare la chiave non valida dopo un solo fallimento su un modello specifico, perché serve un secondo riscontro sullo stesso provider.

## Risultato atteso
- Riporta una sola riga con: esito del test (provider visibile/non visibile nel runtime e nel catalogo, modello testato, risposta OK o errore) e percorso della configurazione aggiornata, senza mostrare il valore della credenziale.

## Controllo
- `opencode models` elenca il provider atteso.
- `openbot.list_models` mostra il provider custom con i modelli caricati.
- Una chiamata reale a un modello piccolo del provider restituisce una risposta valida.
- Nessuna credenziale compare in chat, log o output.
