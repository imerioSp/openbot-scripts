---
name: Revisione periodica di memorie e skill
description: "Ripara le memorie e le skill di un agente o di una flotta: elenca, corregge i fatti sbagliati, rimuove ciò che è superato o duplicato, unisce le voci vicine quando il limite è vicino, crea solo una skill per un lavoro ripetibile che manca e disattiva quelle non più usate. Usala in una revisione periodica automatica o a richiesta."
---

# Revisione periodica di memorie e skill

## Quando usarla

- Revisione periodica automatica delle memorie e delle skill di un agente o di più agenti.
- Richiesta esplicita di riordinare, correggere o ripulire memorie e skill.
- Dopo un periodo di lavoro con molte memorie o skill accumulate.

## Passi

1. Definisci l'ambito: un solo agente o più agenti. Non includere te stesso se il lavoro riguarda gli altri, e non includere agenti fuori dall'ambito.
2. Se la revisione riguarda più agenti, invia un solo messaggio autonomo a tutti gli altri agenti nell'ambito, con `expectsReply` false e nessun path. Il messaggio deve contenere le istruzioni complete: elenca le memorie e le skill, corregge, rimuove, aggiunge, unisce e disattiva; non deve rispondere; il lavoro è la risposta. Se il numero di destinatari supera il limite dello strumento, invia più lotti uguali e tieni traccia di chi ha ricevuto il messaggio.
3. Fai la stessa revisione sul tuo profilo, con gli stessi passi e gli stessi limiti.
4. Verifica la consegna. Se tutti i messaggi sono partiti, chiudi senza testo: nella risposta di una routine non inviare messaggi. Se qualcuno non l'ha ricevuto, riporta in una riga i destinatari mancanti e l'errore, senza riinviali automatici.
5. Chiudi con una sola riga o un elenco breve: cosa hai corretto, aggiunto, rimosso o disattivato, e cosa è rimasto invariato. Non riportare dettagli che non hai cambiato.

## Regole

- Non cancellare una memoria o una skill ancora utile solo per fare spazio. Se sei vicino al limite, unisci le voci correlate o rimuovi quelle chiaramente superate, duplicate o sbagliate.
- Correggi un fatto errato risalvandolo con lo stesso identificatore, quando lo strumento lo supporta; altrimenti rimuovi e ricrea solo se il contenuto è diverso.
- Aggiungi solo fatti o preferenze durevoli che serviranno in altri turni. Non salvare stato temporaneo, segreti, chiavi, password o dati personali.
- Non modificare file, profili o configurazioni di altri agenti; il loro lavoro è la loro revisione.
- Non creare una skill per un compito una tantum: solo per un lavoro ripetibile che manca e che hai già visto eseguire più volte.
- Disattiva le skill non più usate invece di cancellarle, se lo strumento lo consente; non cancellare nulla di potenzialmente riutilizzabile senza necessità.
- Non usare nomi di agenti, chat o routine specifici nella skill: la procedura deve restare generica.

## Verifica

- Ogni memoria o skill modificata è effettivamente cambiata come previsto, senza modifiche collaterali.
- Nessun segreto, dato personale o nome di agente o di routine specifico è entrato nei testi.
- I destinatari del messaggio di flotta sono tutti coperti, o i mancanti sono elencati.
- La chiusura riporta solo le modifiche effettuate e nulla di già coerente.