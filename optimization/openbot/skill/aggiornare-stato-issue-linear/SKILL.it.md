---
name: Aggiornare stato issue Linear
description: Aggiorna lo stato delle issue su Linear usando prima il connettore
  Composio, che applica correttamente i cambi di stato; se non è disponibile o
  non riesce, delega l'operazione a Orchestratore. Usala quando devi spostare
  issue di stato su Linear (Done, In Progress o altro).
---

# Aggiornare stato issue Linear

## Procedura
1. Determina con precisione issue e stato di destinazione (es. Done, In Progress, Backlog) e raccogli l'evidenza che giustifica il cambio.
2. Prova **prima** il connettore **Composio** per aggiornare lo stato della issue. Usa lo strumento di aggiornamento issue messo a disposizione dal connettore e imposta lo stato desiderato.
3. Dopo la chiamata, **rileggi la issue** e verifica che lo stato applicato corrisponda a quello richiesto.
4. Se il connettore non è disponibile, non espone lo stato richiesto o la modifica non viene applicata, **non insistere con l'API diretta di Linear** e passa al punto 5.
5. Chiedi a **Orchestratore** di aggiornare lo stato della issue, indicando issue, stato attuale, stato di destinazione e motivo; fornisci l'evidenza raccolta.
6. Chiudi riportando in modo esplicito quali issue sono state aggiornate, quali restano da aggiornare e a chi è stata delegata l'operazione.

## Regole e trappole
- Non usare l'API diretta di Linear per cambiare stato: l'operazione di aggiornamento non applica `status`, `statusType` né `completedAt`, quindi la issue resta nello stato precedente anche se la chiamata sembra riuscita.
- Verifica sempre lo stato rileggendo la issue dopo ogni modifica: una risposta positiva non garantisce che il campo sia stato applicato.
- Non aggirare l'assenza del connettore con tentativi ripetuti sull'API diretta: passa subito a Orchestratore per evitare di lasciare la issue in uno stato errato.
- Quando deleghi, rendi la richiesta autosufficiente: issue, stato di destinazione, motivo ed evidenza, così Orchestratore può agire senza ulteriori controlli.

## Risultato atteso e verifica
L'esito è valido solo se lo stato della issue su Linear è **effettivamente cambiato** e verificato con una rilettura. In caso contrario, la richiesta a Orchestratore deve essere inviata e la situazione riportata con chiarezza all'utente: cosa è stato aggiornato, cosa resta aperto e chi se ne occupa.
