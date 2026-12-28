---
name: Adozione repo open source
description: "Valuta, testa e adotta repository open source per gli agenti
  OpenBot: controlla licenza e requisiti, installa in spazio utente, prova sui
  casi reali, assegna un voto e una decisione, poi coordina fork, adattamento,
  registrazione MCP, aggiornamento delle regole degli agenti e una seconda
  review finale."
---

# Adozione repo open source

Usa questa skill quando va valutato uno o più repo open source per gli agenti OpenBot e va deciso se adottarli, testarli o scartarli.

## Regole di base
- Non modificare agenti, profili o configurazioni condivise senza OK esplicito dell'utente.
- Azioni rischiose (post, delete, spese, modifiche irreversibili) solo con approvazione.
- Installazioni solo in spazio utente: su questo server non esiste sudo/root.
- Niente dati privati oltre al necessario; mai chiavi o segreti in chat o nei report.

## Procedura

1. **Raccogli candidati e scopo.** Elenca i repo proposti e, per ognuno, il caso d'uso reale degli agenti (chi lo usa, quale processo migliora). Se manca il caso d'uso, chiedilo prima di testare: testare senza un bisogno reale spreca lavoro.

2. **Ispeziona il repo.** Leggi README e uso, licenza, ultimo commit e attività, dipendenze (Python/Node, modelli ML, API a pagamento), presenza di test. Se la licenza non è dichiarata, sospendi e non riusare il codice: senza licenza non hai diritti di riuso.

3. **Valuta licenza e implicazioni d'uso.** Controlla permessi, obblighi (attribuzione, copyleft), uso commerciale e la licenza separata di modelli, pesi e dati restituiti: la licenza del codice non copre i dati né i pesi del modello. Per TTS/ML verifica la licenza del motore e della voce.

4. **Verifica requisiti e installa in spazio utente.** Usa ambienti dedicati (micromamba/uv/venv) e wrapper in `~/.local/bin`, senza toccare ambienti condivisi. Se le installazioni spettano all'agente Configuratore, inoltra la richiesta precisa (pacchetti, versione, percorso). Conferma con import e versione.

5. **Prova sui casi reali degli agenti, non su demo.** Usa input realistici e misura qualità, tempo, errori e casi limite; salva comandi e output come evidenza. Ripeti su almeno due modalità o input diversi per distinguere un limite dell'ambiente da un bug del tool, e confronta con lo strumento attualmente in uso. Se un test non parte per una dipendenza mancante, non dichiararlo fallito: segnala il blocco, chiedi l'installazione e riprendi quando l'ambiente è pronto.

6. **Dai voto 1-5 e decisione.** Scegli ADOTTARE / TESTARE / SCARTARE con una riga di motivo. Riferimento: 5 = pronto e migliore dello strumento attuale; 4 = utile, adottabile con regole d'uso; 3 = promettente ma non sostituibile; 2 = scarso; 1 = inutile. Nessun voto senza il test che lo sostiene.

7. **Smista le attività** per i TESTARE/ADOTTARE agli agenti competenti (chi testa, chi valuta nei processi, chi ispeziona la licenza) e tieni traccia delle risposte. Invia un messaggio completo per bot, senza catene né ripetizioni.

8. **Forka se il repo resta.** Crea il fork in una cartella condivisa mantenendo licenza, copyright e NOTICE originali; non pubblicare su repo o registry pubblici senza OK. Rimuovere l'attribuzione viola la licenza.

9. **Adatta default e output ai nostri agenti.** Lingua italiana, output compatti, descrizioni dei tool chiare, gestione dei risultati parziali, cache e backoff sui rate limit. Aggiungi un test per ogni modifica.

10. **Registra il server MCP solo con OK esplicito dell'utente.** Preferisci stdio se non c'è un servizio che tenga vivo un server HTTP dopo un riavvio. Dopo la registrazione verifica che sia ready e quali tool espone. Segnala che un server globale va assegnato ai singoli agenti in Marketplace > Apps: è un passo manuale dell'utente.

11. **Aggiorna le regole degli agenti interessati** con l'uso corretto (quando usarlo, comandi, limiti, cosa verificare), solo dopo l'OK per le configurazioni condivise. Non toccare agenti non interessati.

12. **Seconda review completa.** Fallla fare a CodeReviewBot sulla versione finale, non sulla prima, e riporta gli esiti.

13. **Chiudi con un report consolidato.**

## Come deve essere il risultato
- Report in italiano con: tabella `repo | voto | decisione | motivo | verifica reale`; cosa è stato fatto testare e a chi; cosa funziona e cosa no; proposte di adattamento con costo stimato; bloccanti e cosa aspetta l'utente.
- Breve e concreto: comandi, output chiave, tempi. Nessun segreto, nessun dato personale.

## Come verificare
- Ogni riga della tabella ha almeno un test o un'evidenza allegata.
- Ogni ADOTTARE ha fork con licenza mantenuta, regole aggiornate e seconda review.
- Ogni TESTARE indica il blocco e chi lo sblocca.
- Ogni SCARTARE ha una motivazione (licenza assente, qualità, inutilità).
- Nessuna configurazione condivisa risulta modificata senza OK dichiarato.
