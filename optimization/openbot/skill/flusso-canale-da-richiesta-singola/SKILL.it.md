---
name: "Canale: cambio da richiesta singola"
description: "Procedura per modificare un canale (messaggio, pin, impostazioni) quando i tool di canale esigono che il turno parta da un solo messaggio dell'utente. Usala quando una richiesta tocca un canale e il turno contiene anche messaggi di agenti."
---

# Canale: cambio da richiesta singola

Un solo lavoro: applicare la modifica richiesta a un canale, nel rispetto del vincolo della piattaforma (i turni che partono da messaggi di agenti o routine non possono usare i tool di canale).

## Flusso

1. **Componi prima di tutto.** Prepara il testo (o la modifica) completa del canale in bozza: nessun tool di canale ancora.
2. **Controlla il turno.** Se questo turno è partito da un solo messaggio dell'utente, applica subito con il tool di canale e verifica il risultato leggendo il canale.
3. **Se il turno non è idoneo, non riprovare.** Non tentare il tool di canale da un turno con messaggi di agenti: fallirà di nuovo. Componi la bozza, salvala nel messaggio, e chiedi all'utente una frase sola in chat (per esempio "manda il messaggio nel canale X") per avere un turno idoneo: solo allora applica.
4. **Routine: alternativa stabile.** Se la modifica è ricorrente, proponi una routine dedicata che parte dal trigger (turno idoneo di sua natura) e applica la bozza standard.
5. **Verifica.** Dopo l'applicazione, conferma leggendo lo stato del canale; riporta cosa è cambiato. Se è rimasta una bozza non applicata, dichiarala bozza, mai fatto.

## Anti-lavori

- Non aggirare il vincolo con altri tool o script: la piattaforma lo blocca di proposito.
- Non inviare nulla al canale che non sia la bozza richiesta e approvata.
