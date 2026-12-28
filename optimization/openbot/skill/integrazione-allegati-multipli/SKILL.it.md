---
name: Integrazione allegati multipli
description: "Integra più allegati (JSON, JSONL, CSV) in un database o dataset in un solo turno, un file alla volta con checkpoint: valida, confronta i duplicati, salva i record e riporta i conteggi per file. Usala quando arrivano più file da unire o quando un turno lungo con molti allegati può fallire a metà."
---

# Integrazione allegati multipli

## Esito atteso

Tutti gli allegati validi sono integrati con zero duplicati, e un file rotto o un turno interrotto non perde il lavoro già fatto né obbliga l'utente a rimandare i file.

## Procedura

1. **Inventario.** Elenca ogni allegato con nome, dimensione e numero di record atteso. Se un file non è leggibile o è troncato, segnalalo e prosegui con gli altri.
2. **Un file alla volta.** Valida la struttura prima di toccare il database: parsing riuscito, campi obbligatori presenti, tipi coerenti. Un file non valido si salta con il motivo, non blocca gli altri.
3. **Chiave di deduplicazione.** Decidi la chiave prima di inserire (id esterno, URL, nome+città, hash del record) e confronta ogni record sia con il database sia con quanto hai già inserito in questo turno.
4. **Checkpoint.** Dopo ogni file salva su disco un piccolo stato: file elaborato, record inseriti e saltati, timestamp. Se il turno muore, il retry riparte da lì senza duplicare.
5. **Inserimento a lotti, una transazione per file.** O tutto il file o niente: non lasciare un file mezzo integrato.
6. **Verifica finale.** Conta i record nel database prima e dopo e confronta con il checkpoint. Riporta per ogni file: letti, validi, inseriti, duplicati saltati, errori.

## Vincoli

- Dopo un errore parziale non chiedere all'utente di rimandare i file: riprendi dal checkpoint.
- Non fidarti dei conteggi dichiarati: conta i record reali.
- Un duplicato si salta, non si aggiorna, se l'utente non ha chiesto un merge.
- Non incollare interi allegati nel report: solo conteggi e pochi esempi.
- Se un allegato contiene dati personali, non copiarli nel checkpoint né nel report.

## Verifica

- Database: record totali = record iniziali + inseriti, e nessun duplicato sulla chiave.
- Per ogni file esiste un checkpoint marcato completato, o il motivo dello scarto.
- Il report contiene i cinque conteggi per file.
