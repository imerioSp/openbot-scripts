---
name: Verifica e configurazione Modal
description: "Verifica e configura Modal quando il CLI non è compatibile:
  controlla la key nel vault, usa l'interfaccia web per endpoint e test, e
  valida inference e batch processing."
---

# Verifica e configurazione Modal

## Quando usare
Usa questa procedura quando il deployment CLI di Modal incontra problemi di compatibilità (es. Python 3.12, FastAPI entrypoints) o quando serve testare modelli inference e batch processing senza affidarsi al CLI.

## Procedura

1. **Verifica la Modal key nel vault**
   - Controlla che la chiave Modal sia presente nel vault del profilo utente.
   - Se manca, richiedila all'utente o fagli eseguire il sign-in su modal.com.
   - Non esporre mai la chiave in chat.

2. **Verifica lo stato dell'account Modal**
   - Accedi alla dashboard web di Modal con la key verificata.
   - Conferma che non ci siano app o endpoint già deployati in conflitto.

3. **Scegli CLI o interfaccia web**
   - Se il CLI `modal` funziona senza errori di entrypoint o versione Python, usa `modal deploy` o `modal serve`.
   - Se il CLI segnala errori di compatibilità (es. "no entrypoints", Python 3.12, FastAPI), passa all'interfaccia web di Modal (modal.com) per creare endpoint e testare modelli.

4. **Crea endpoint o funzione tramite l'interfaccia web**
   - Nella dashboard di Modal, crea l'endpoint per inference modello, batch job o embedding condiviso.
   - Configura runtime e dipendenze necessarie.

5. **Testa il flusso end-to-end**
   - Invoca l'endpoint creato e verifica che risponda correttamente.
   - Se il flusso include OpenBot, verifica che il payload arrivi e che la firma (HMAC o "Use the sender's secret") sia configurata.

6. **Documenta i risultati e valuta costi/benefit**
   - Confronta consumo e costi di Modal con i provider free-tier attuali.
   - Decidi se applicare Modal a nuovi flussi o limitarsi al webhook già funzionante.

## Regole
- Verifica sempre la Modal key nel vault prima di procedere → evita fallimenti di autenticazione ed esposizione accidentale di segreti.
- Non usare il CLI se segnala errori di entrypoint o versione Python → il deployment fallirebbe e richiederebbe workaround complessi.
- Preferisci l'interfaccia web quando il CLI non è compatibile → permette di testare inference e batch anche senza deployment CLI.
- Non esporre mai token o chiavi in chat → protegge le credenziali dell'account.
- Confronta costi e integrazione con i provider free-tier prima di estendere l'uso di Modal → evita spese inutili senza benefici misurabili.

## Risultato atteso e verifica
- La Modal key è verificata e attiva sul profilo corretto.
- L'endpoint o la funzione Modal è creata (tramite CLI se compatibile, altrimenti via web interface).
- Una chiamata di prova all'endpoint restituisce risposta 200 e il payload arriva a destinazione.
- I costi stimati sono confrontati con i provider free-tier e documentati.
