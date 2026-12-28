---
name: Sblocco agenti OpenBot
description: "Sblocca agenti OpenBot fermi per errore interno del servizio:
  verifica prima errori locali con Configuratore, poi segnala alla piattaforma e
  chiedi restart all'utente, infine riesegui i compiti rimasti in attesa. Usala
  quando un agente risponde 'Internal service failure' o un turno fallisce per
  errore di servizio."
---

# Sblocco agenti OpenBot per errore interno del servizio

## Quando usare
- Un agente è `blocked` con `Internal service failure`.
- Un turno è fallito per errore di storage o servizio e la richiesta utente è rimasta senza risposta.
- Non usare per errori di configurazione locale già noti.

## Procedura
1. Annota i compiti rimasti in attesa: agenti bloccati, turni falliti, richieste utente senza risposta.
2. Chiedi a Configuratore di verificare errori locali sul server. Attendi la risposta. Non ispezionare log o riparare il servizio da solo.
3. Se Configuratore trova errori locali, lascia che li risolva o indichi il passo successivo; non chiedere il restart finché la causa non è chiara.
4. Se non ci sono errori locali, comunica all'utente che è un errore di servizio OpenBot. Chiedi di segnalare il problema al team piattaforma e di riavviare il servizio. Fornisci il link https://github.com/openbot-hub/openbot/issues/new/choose e un report con errore, agenti coinvolti, verifica di Configuratore e timestamp.
5. Se l'utente lo chiede, puoi anche chiedere supporto a Orchestratore per confermare il blocco e le azioni possibili.
6. Dopo il restart dichiarato dall'utente, invia messaggi di verifica agli agenti bloccati. Attendi una conferma esplicita; non dare per sbloccato senza risposta.
7. Se un agente conferma di essere sbloccato, riesegui subito i compiti rimasti in attesa. Raccogli risultati e segnala eventuali azioni manuali o limiti.
8. Se nessuno risponde, informa l'utente che il servizio potrebbe non essere tornato online e attendi conferma o nuova risposta.
9. Non riparare il servizio o i log; non cambiare routine di altri agenti senza richiesta esplicita.

## Verifica
- Ogni agente precedentemente bloccato ha risposto o ha eseguito il compito rimasto in attesa.
- I risultati sono riportati con evidenze e azioni manuali residue.
