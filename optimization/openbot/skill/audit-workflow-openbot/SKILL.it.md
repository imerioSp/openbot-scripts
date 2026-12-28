---
name: Audit workflow OpenBot
description: "Esegue l'audit dei workflow OpenBot: inventaria i workflow attivi,
  individua catene lunghe, guardie non propagate, canali di output non più
  attivi e azioni irreversibili senza approvazione, e propone divisioni,
  accorpamenti, eliminazioni o nuove routine. Usala quando devi verificare e
  ottimizzare i workflow OpenBot, anche come audit periodico."
---

# Audit workflow OpenBot

## Prima di iniziare
- Elenca i workflow attivi leggendo per ognuno titolo, descrizione, istruzioni, steps, trigger e output.
- Per ogni workflow recupera le run recenti e il loro esito.
- Verifica che ogni canale di output esista ancora attivo: un canale archiviato fa fallire la run anche se il lavoro è riuscito.
- Recupera le guideline OpenBot aggiornate (repo GitHub, Discord, doc ufficiale). Cita solo ciò che hai verificato; se una fonte non è raggiungibile, dichiaralo e non inventare.

## Inventario
- Costruisci una tabella: workflow, frequenza, passi agente (seriali/paralleli), output, ultima run, giudizio.
- Calcola dove si concentra il costo: pochi workflow con molti passi valgono più di ritocchi ai titoli.
- Segna i workflow senza run registrate: non sai se funzionano, dichiaralo invece di assumerlo.

## Analisi di ogni workflow
1. Conta i passi in serie. Dividi le catene lunghe: un passo fallito ferma tutti i nodi a valle e non c'è retry automatico.
2. Verifica la propagazione delle guardie "no work". Ogni passo vede solo l'output del passo precedente, quindi la guardia non si propaga da sola: metti un ramo condizionale subito dopo il pre-check che chiude il flusso con un messaggio breve quando non c'è lavoro.
3. Controlla gli strumenti usati. `routine_no_update` e `routine_report_failure` valgono solo nelle routine: in un workflow usa `[[no-update]]` per tacere e scrivi l'esito nel report.
4. Individua azioni irreversibili (merge, cancellazioni, deploy). Metti un nodo di approvazione prima di ognuna e uniforma la policy: se un workflow chiede approvazione e un altro no, allinea.
5. Cerca contesti fissi che invecchiano (numeri di riferimento, stati passati). Sostituiscili con la lettura dello stato attuale.
6. Cerca ridondanze: aree doppie tra workflow, issue duplicate da passi paralleli. Accorpa o riduci le aree e fai chiudere o unire le duplicate al passo di riepilogo.
7. Controlla i conflitti di orario: distanzia le run vicine e sposta gli anchor se due lavori partono a pochi minuti di distanza.
8. Valuta nuovi workflow o routine solo se coprono un buco reale; niente routine di controllo extra.
9. Rivedi titolo, descrizione, istruzioni e steps: chiarisci i titoli vaghi o ambigui; riduci istruzioni ripetute o contraddittorie senza riscrivere ciò che funziona.

## Decisioni
- Dividi se la catena è lunga e i passi sono indipendenti.
- Accorpa se due workflow fanno lo stesso lavoro o si sovrappongono.
- Elimina solo se il lavoro è già coperto e nessun output dipende da quel workflow; in caso di dubbio chiedi.
- Applica le migliorie senza attendere conferma, tranne spese, invii a persone, accessi o azioni irreversibili: per queste chiedi conferma con le parole esatte dell'utente.
- Una routine non può modificare i workflow: se la richiesta arriva da una routine o le modifiche devono essere applicate da qualcun altro, non applicarle tu.

## Output
- Se non c'è nulla di nuovo o rilevante, non inviare alcun messaggio.
- Se hai applicato le modifiche: un solo messaggio con sintesi in alto, tabella dell'inventario, problemi che contano, modifiche applicate. Descrivi ogni modifica con effetto misurabile (passi risparmiati, token, run più robuste), non con giudizi generici. Dichiara cosa non hai verificato (es. un ramo condizionale non ancora eseguito) e quando lo vedrai. Chiudi con la prossima scadenza utile (prossima run o prossimo audit) senza promettere test che non hai fatto.
- Se le modifiche devono essere applicate da qualcun altro: il risultato è solo il messaggio pronto da incollare a quella persona. Per ogni modifica indica cosa cambiare, dove (workflow/nodo/routine), cosa mantenere uguale e chiedi una conferma a lavoro fatto (nome elemento e revisione/stato aggiornato). Includi per ogni modifica l'effetto misurabile atteso. Non aggiungere altro testo fuori dal messaggio.

## Verifica finale
- Rileggi ogni workflow modificato: trigger, ordine dei passi, output, guardie.
- Conferma che i canali di output siano attivi e che le approvazioni precedano le azioni irreversibili.
- Conferma che non restino strumenti da routine o numeri fissi.
- Se hai inviato il report completo, conferma che includa prossima scadenza utile e limiti della verifica.
