---
name: Pulizia tracker Linear Jira Notion
description: "Routine di pulizia periodica di Linear, Jira e Notion: elimina solo attività davvero chiuse o abbandonate da più di 7 giorni senza modifiche, archivia lo storico recente e preserva backlog e feature previste. Usala quando l'utente chiede di ripulire i tracker o di impostare una routine giornaliera."
---
# Pulizia tracker Linear, Jira, Notion

## Obiettivo
Rimuovere solo attività davvero chiuse o abbandonate, conservare lo storico utile e non toccare il lavoro ancora previsto.

## Criteri di classificazione
Applica sempre `updated` (ultima modifica), non la data di creazione.

| Classe | Condizione | Azione |
|---|---|---|
| Elimina | Stato finale (Done, Closed, Canceled, Won't Do, Duplicate) oppure abbandonata, e nessuna modifica da più di 7 giorni | Eliminazione |
| Archivia | Chiusa o completata da 7 giorni o meno | Archiviazione |
| Lascia | Backlog, Todo, In corso, In review, pianificata, feature prevista, con assegnatario attivo o link aperti | Nessuna azione |
| Dubbio | Criteri non chiari, commenti o allegati rilevanti, collegamenti a item aperti | Segnala, non toccare |

Regola: un'attività vecchia ma ancora modificata o pianificata non è candidata, perché l'età da sola non indica abbandono.

## Procedura

1. **Connettiti tramite MCP** ai connettori Linear, Jira e Notion. Usa il browser o le API dirette solo se il connettore non offre l'operazione, perché il connettore è la via più rapida e sicura.

2. **Inventaria in sola lettura** per ciascuna piattaforma: filtra per stato finale o abbandonato e `updated` precedente a 7 giorni. Per ogni item registra: id, titolo, stato, ultima modifica, numero di commenti, allegati, sottotask, link e assegnatario.

3. **Classifica** ogni item nella tabella Elimina / Archivia / Lascia / Dubbio, separando i risultati per piattaforma.

4. **Verifica ogni candidata prima di eliminare**: apri il dettaglio e controlla commenti, allegati, sottotask, pagine figlie, item collegati e riferimenti da altri item. L'eliminazione è permanente e porta via commenti e storico, quindi un titolo promettente non basta.

5. **Fai un dry-run**: mostra la tabella con conteggi e azioni proposte, poi chiedi conferma esplicita. Non eliminare nulla senza un ok dell'utente o senza una regola già approvata.

6. **Esegui prima le archiviazioni**, che sono reversibili, poi le eliminazioni. Annota per ogni id l'esito (fatto, saltato, errore).

7. **Verifica dopo l'operazione**: riconta gli item, controlla eventuali errori di permessi o di lock e conferma che backlog e feature previste siano intatti. Se hai eliminato item, verifica con una ricerca che non esistano più. Registra gli id esaminati nel log condiviso per evitare di riproporli nei giri successivi.

8. **Riporta** una tabella finale per piattaforma con eliminati, archiviati, lasciati, dubbi e richieste all'utente.

## Regole per piattaforma

- **Linear**: archivia le Done recenti; elimina solo annullate, duplicati esatti e template di onboarding mai usati. Nei duplicati conserva l'item canonico e collega gli altri prima di eliminarli, perché altrimenti perdi il contesto.

- **Jira**: preferisci l'archiviazione all'eliminazione. Non eliminare un parent con subtask aperti o chiusi da poco, perché l'operazione può coinvolgere i figli. Verifica i bug in stato finale e senza aggiornamenti da più di 7 giorni. Se il connettore Jira non offre l'archiviazione delle issue, non sostituirla con l'eliminazione senza il consenso esplicito dell'utente: proponi l'archiviazione e procedi con l'eliminazione solo dopo una conferma chiara. Dopo l'operazione verifica con una ricerca che le issue non esistano più e registra gli id esaminati nel log condiviso per evitare di riproporli nei giri successivi.

- **Notion**: usa il cestino (recuperabile) invece dell'eliminazione definitiva. Non eliminare una pagina con pagine figlie o database inline senza averle ispezionate, perché porta via contenuti collegati.

## Routine giornaliera

- Esegui un giro al giorno, meglio fuori orario lavorativo (Europe/Rome).
- A ogni giro analizza solo gli item in stato finale modificati dall'ultimo giro e quelli che superano ora i 7 giorni, per evitare lavoro ripetuto.
- Mantieni un log degli id già esaminati: la routine deve essere idempotente e non riproporre gli stessi item.
- Applica automaticamente solo le regole approvate; tutto il resto resta in dry-run con richiesta di conferma.
- Se la piattaforma dà errori di lock o permessi, interrompi quel ramo e segnalalo invece di forzare.

## Formato del risultato

```
Piattaforma | Id | Titolo | Stato | Ultima modifica | Classe | Azione | Esito
```
Chiudi con i totali per classe e le domande aperte.

## Checklist finale

- [ ] Criterio basato su ultima modifica e stato finale
- [ ] Ogni candidata ispezionata prima dell'eliminazione
- [ ] Storico chiuso recente archiviato, non eliminato
- [ ] Backlog e feature previste intatti
- [ ] Conferma registrata per le eliminazioni
- [ ] Report con esiti e dubbi
