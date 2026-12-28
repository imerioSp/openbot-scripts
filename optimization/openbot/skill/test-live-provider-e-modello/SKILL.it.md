---
name: Test live provider e modello
description: "Verifica in pochi minuti che un provider o modello AI risponda
  davvero con la chiave configurata: presenza della chiave, chiamata minima
  reale, controllo della risposta e del nome del modello, gestione degli ID
  modello anomali nel catalogo e report con esito. Usala quando cambi modello o
  provider, una chiave è sospetta, un agente va in blocco o il catalogo mostra
  ID modello strani."
---

# Test live provider e modello

## Obiettivo

Distinguere in fretta tre casi: chiave mancante o sbagliata, provider giusto ma modello errato o in errore, oppure tutto funzionante. Niente test teorici: una chiamata reale minima.

## Workflow

1. **Identifica la configurazione attesa**
   - Provider esatto, id del modello esatto (con eventuale variante), account collegato.
   - Attenzione ai nomi simili: un provider può ospitare modelli con prefisso diverso. Verifica l'id nel catalogo (`openbot.list_models`) prima del test.
   - **ID anomali nel catalogo**: se un ID appare corrotto (prefisso alterato, caratteri strani), non correggere subito i dati. Prova nel runtime entrambe le forme: spesso raggiungono lo stesso modello ed è solo un bug di visualizzazione.
   - **Correzione**: in Server settings > Providers modifica solo l'ID che il runtime non risolve, per esempio un nome troncato a cui manca un carattere. Lascia invariati gli altri ID, anche se il catalogo li mostra male.

2. **Verifica la chiave**
   - Chiavi e account si leggono dall'OpenBot Vault o dai provider configurati (`openbot.list_api_keys`), mai dalla chat né da file di testo.
   - Non stampare mai la chiave, nemmeno parziale: riporta solo presente/assente e l'account.

3. **Chiamata minima reale**
   - Un prompt brevissimo («rispondi solo con OK») sul modello indicato.
   - Registra: latenza, risposta, eventuale errore testuale completo (401/403 = chiave; 404 = modello o base URL; 429 = limite/quota; timeout = rete).
   - Controlla anche il contenuto: un 200 con risposta vuota (ragionamento che consuma tutti i token) è un fallimento pratico, non un OK.
   - Se esiste un endpoint di listing del provider, verifica che il modello compaia.

4. **Test del caso d'uso**
   - Una seconda chiamata piccola ma tipica (es. una tool call o un JSON strutturato) solo se il modello serve per quello.
   - Controlla che la risposta arrivi dal modello giusto: alcuni gateway silenziosamente rimappano su un default.

5. **Report**
   - Esito: OK / chiave / modello / quota / rete.
   - Provider, modello, account, latenza.
   - Se fallisce: il messaggio d'errore esatto e la correzione proposta (nuova chiave, altro modello, altro provider, ID da correggere in Server settings > Providers).
   - Se funziona: se è un buon candidato primario o solo fallback.
   - Se il catalogo mostra un ID anomalo ma il runtime risponde con entrambe le forme, segnalalo come bug di visualizzazione: non proporre modifiche ai dati.

## Regole

- Mai testare contro servizi esterni con effetti collaterali: solo chiamate di lettura o generazione minima.
- Non incollare chiavi nei comandi, nei log o nel report.
- Se il provider è al limite del pool free, dillo: un test «fallito» per quota non significa chiave rotta. Anche un modello "free" può rispondere 429 per limite giornaliero o quota esaurita.
- Per modelli di ragionamento, imposta un budget output sufficiente nel test: altrimenti il modello può spendere tutti i token nel ragionamento e restituire contenuto vuoto.
- Non modificare la configurazione dei provider senza conferma esplicita: in Server settings > Providers correggi solo l'ID che il runtime non risolve.

## Verifica di successo

Esiste una chiamata reale riuscita sul modello indicato, oppure un errore riprodotto con la sua causa esatta e la correzione proposta.
