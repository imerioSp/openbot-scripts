---
name: stato-lavori-allo-stop
description: Quando l'utente chiede di fermarsi, interrompe il lavoro e riporta subito cosa era in corso, cosa è fatto e da dove ripartire. Usala a ogni stop o annullamento.
---

# Stato dei lavori allo stop

## Esito atteso
Dopo uno stop l'utente sa subito cosa era in corso, cosa è al sicuro e da dove si riparte.

## Procedura
1. Fermati al più presto e interrompi ogni agente o job che ha una parte del lavoro.
2. Elenca in tre righe: in corso, già fatto, sospeso con il punto esatto da cui riprendere.
3. Se qualcosa non può essere fermato, dillo con il suo stato.
4. Non riprendere il lavoro senza una nuova richiesta.

## Vincoli
- Non dichiarare fermo ciò che continua: verifica prima agenti e job avviati.
- Nessun riepilogo lungo: solo stato e prossimo punto di ripresa.
- Uno stop vale subito, anche se espresso con parole diverse.

## Verifica
La risposta nomina i lavori in corso, quelli chiusi e il punto di ripresa.
