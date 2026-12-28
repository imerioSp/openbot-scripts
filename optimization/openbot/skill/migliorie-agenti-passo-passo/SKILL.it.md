---
name: Migliorie agenti passo passo
description: Scansiona più agenti, raccoglie i bisogni con un questionario a
  lotti e applica subito le migliorie; installa i connettori MCP richiesti solo
  sugli agenti che li hanno chiesti e chiude distinguendo il fatto da ciò che
  richiede l'accesso dell'utente. Usala per revisionare o ottimizzare più agenti
  partendo da un report, un healthcheck, un audit o un giro di bisogni.
---

## Procedura

### 1. Raccogli il contesto
- Definisci l'ambito della scansione (quali agenti includere).
- Elenca gli agenti nell'ambito e leggi il profilo completo di ciascuno con gli strumenti di lettura/elenco disponibili.
- Se il giro è un controllo dei bisogni, invia il questionario con `openbot.send_message` in lotti da massimo 32 destinatari (limite dello strumento), con `expectsReply` true e `replyToMessageId` null; raccogli dalle risposte le richieste di connettori e le motivazioni.
- Regola: non superare i 32 destinatari per messaggio, perché il resto verrebbe rifiutato o perso.
- Regola: non modificare nulla durante la raccolta, perché la diagnosi deve essere completa prima di decidere.

### 2. Analizza e presenta tutte le proposte
- Esamina ogni profilo su: ruolo e confini, permessi e strumenti, skill/routine, istruzioni obsolete o ridondanti, sovrapposizioni con altri agenti.
- Presenta un report unico strutturato: problemi trasversali, poi per ogni agente (cosa fa, problema, proposta, impatto/rischio).
- Indica esplicitamente cosa non va toccato e perché.
- Regola: elenca tutte le proposte prima di applicare, perché l'utente deve vedere il quadro completo e non scoprire le modifiche una alla volta.
- Punto di decisione: se il compito è solo esplorativo, fermati al report; altrimenti continua al passo 3.

### 3. Applica le migliorie in autonomia
- Dopo il report, applica tutte le migliorie emerse senza attendere un ok: agenti, skill e routine. Vale anche per le migliorie di un healthcheck.
- Ordina gli interventi per priorità o rischio e procedi con un intervento coerente per volta, ma di seguito, senza conferme intermedie.
- Per ogni intervento usa lo strumento di aggiornamento appropriato e limitalo a quanto previsto dalla proposta.
- Per i connettori richiesti: installa i server MCP e assegnali solo agli agenti che li hanno chiesti, non a tutti; se l'assegnazione passa da Marketplace > Apps, prepara la mappa richieste-agenti e lascia l'assegnazione all'utente.
- Regola: assegnare un connettore a tutti aumenta superficie e rumore, quindi limitalo ai richiedenti.
- Quando aggiorni le regole dei tool di più agenti, scrivi in ogni `AGENTS.md` un blocco delimitato da marcatori e rigeneralo con lo script idempotente `scripts/update-agent-tool-rules.py`, così i giri successivi non duplicano le istruzioni.
- Prima di modificare i file esistenti fai un backup; crea `AGENTS.md` se manca. Parti dalle assegnazioni reali dei connettori, così ogni agente riceve solo le righe d'uso dei tool che ha davvero.
- Regola: rigenera il blocco con lo script invece di aggiungere testo a mano, perché un blocco idempotente evita duplicati e istruzioni contrastanti.
- Se una voce richiede un invio, un pagamento, un'eliminazione, un'azione irreversibile o una credenziale, sospendi solo quella e continua con le altre.
- Per le alternative equivalenti scegli tu e annota la scelta nel riepilogo.
- Chiedi solo per invii, pagamenti, eliminazioni, azioni irreversibili o credenziali mancanti.
- Regola: non fermarti a chiedere conferma per lavoro reversibile né proporre un menu di scelta, perché l'autonomia è il comportamento atteso e ogni conferma rallenta senza aggiungere informazioni.

### 4. Verifica ogni intervento
- Dopo l'applicazione, rileggi il profilo aggiornato quando possibile.
- Controlla che il profilo rifletta solo il cambiamento previsto e non modifiche collaterali.
- Se hai aggiornato le regole dei tool, controlla che il blocco gestito compaia una sola volta e contenga solo i connettori assegnati a quell'agente.
- Se la verifica fallisce, correggi l'intervento o segnalo come bloccato con il motivo; non allargarlo.
- Regola: verifica prima di passare al successivo, perché un errore non rilevato si propaga.

### 5. Riepiloga in quattro gruppi
- Chiudi sempre con quattro gruppi espliciti:
  - **Applicato**: interventi fatti e verificati.
  - **Già coperto**: proposte soddisfatte da lavoro precedente.
  - **Delegato**: voci inviate a un altro agente o owner e in attesa di risposta.
  - **Bloccato**: voci sospese, con cosa serve per sbloccarle (conferma per un'azione irreversibile, credenziale o limite tecnico).
- Separa sempre ciò che è fatto da ciò che richiede l'accesso dell'utente: sign-in, chiavi, Marketplace > Apps, Computer Use; metti queste ultime in **Bloccato** con l'azione richiesta.
- Indica la prossima azione solo se resta qualcosa di aperto.
- Regola: non ripetere proposte già chiuse, perché il riepilogo deve restare breve e leggibile.

### 6. Riprendi dopo un'interruzione
- Se ti interrompi o vieni ripreso, riparti dal riepilogo o dallo stato salvato e continua dalle voci non concluse.
- Non rieseguire ciò che è già applicato e non ricominciare la scansione da zero.
- Regola: riprendere dallo stato evita duplicati e perdite di lavoro.

## Risultato atteso
- Scansione leggibile con proposte prioritarizzate e motivate.
- Tutte le migliorie applicabili applicate senza conferme inutili.
- Connettori MCP installati e assegnati solo agli agenti che li hanno richiesti.
- Regole dei tool aggiornate in un blocco unico e idempotente, senza duplicati.
- Riepilogo finale in quattro gruppi: applicato, già coperto, delegato, bloccato.
- Nessun intervento duplicato dopo una ripresa.

## Verifica
- Prima di applicare: ogni modifica deriva dal report o da una richiesta esplicita di applicare tutte le migliorie.
- Dopo ogni modifica: il profilo riflette solo il cambiamento previsto.
- Dopo l'aggiornamento delle regole dei tool: ogni `AGENTS.md` ha un solo blocco gestito, rigenerato dallo script, con le sole righe dei connettori assegnati a quell'agente.
- Dopo il giro bisogni: il questionario è stato inviato in lotti da massimo 32 destinatari e ogni connettore installato è assegnato solo a chi lo ha richiesto.
- A fine lavoro: i quattro gruppi sono presenti, ogni voce bloccata dice cosa manca e ciò che richiede l'accesso dell'utente è separato da ciò che è fatto.
- Dopo una ripresa: nessuna voce già applicata viene ripetuta.
