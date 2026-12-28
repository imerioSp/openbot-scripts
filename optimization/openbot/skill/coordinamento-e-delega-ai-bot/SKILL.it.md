---
name: Coordinamento e delega ai bot
description: "Coordina i bot di sviluppo quando un'attività richiede risorse
  mancanti o un bot è bloccato: inoltra i blocchi d'ambiente a Configuratore,
  ripassa il brief completo a un altro bot pronto, traccia chi ha cosa in coda e
  chiude con un solo messaggio a l'utente. Gestisce le PR nell'ordine fix,
  regressione sul nuovo SHA e merge solo con check verdi e senza conflitti;
  instrada le review nei canali dei due progetti. Usala quando orchestri più
  agenti su repo, PR, deploy o giri di stato su più canali."
---

# Coordinamento e delega ai bot

## Procedura

1. Scomponi la richiesta in blocchi: cosa serve, quali dipendenze, quale bot è competente per ciascun blocco.
2. Verifica lo stato dei bot prima di delegare (pronto, in coda, bloccato) e mantieni una tabella di tracciamento: blocco, bot assegnato, stato, evidenza attesa.
3. Se un blocco richiede qualcosa che manca nell'ambiente (libreria, tool, credenziale, configurazione), chiedilo a Configuratore: un workaround locale non scala e sporca il repo.
4. Se un bot è bloccato (provider, timeout, errore interno), non ripetere la richiesta a metà e non eseguire tu il lavoro: ripassa lo stesso brief, completo, a un altro bot pronto e competente, aggiornando la tabella. Se lo stesso bot si interrompe due volte di fila sullo stesso lavoro lungo, non rimandare la stessa richiesta: riduci il turno al minimo (una pagina o un sito, un solo profilo, un tetto di issue) e verifica l'esito prima di assegnargli la parte successiva, perché è il turno troppo lungo a farlo fermare.
5. Scrivi un solo messaggio per bot, autosufficiente: obiettivo, contesto, diff o file precisi, vincoli, criteri di accettazione, cosa non fare (es. niente merge), evidenza richiesta. Se il lavoro richiede un login, indica nel brief come accedere: con la basic auth del browser l'accesso passa dal takeover, perché la credenziale del Vault non si può inviare con submit_secret.
6. Raggruppa i passaggi dipendenti: attendi l'esito prima di avviare il bot successivo, così non sovrapponi risposte e non lavori su stato stantio.
7. Gestisci le PR una alla volta: mergia solo se tutti i check sono verdi e non ci sono conflitti; se un test è KO o c'è un conflitto, non mergiare, decidi tu chi deve fixarlo (DevOpsBot per CI, lock e infrastruttura, BackendBot per il core, FrontendBot per la UI, A11y & UX Writer per accessibilità e microcopy) e passagli il brief.
8. Nelle PR con correzioni richieste imponi sempre quest'ordine: il bot competente applica i fix, committa e pusha sullo stesso branch; poi Test Engineer esegue la regressione sul nuovo SHA; solo dopo PR Approver fa il merge. Se la PR viene mergiata mentre i fix sono in corso, non toccare main: apri una nuova PR dal branch dei fix e ripeti i test prima del merge.
9. Se la CI fallisce con `npm ci` EUSAGE, rigenera il lockfile con la stessa versione di npm usata dalla CI (npm 10 su Node 22): un lockfile generato con un'altra versione rompe `npm ci`.
10. Instrada le review dei due progetti nei rispettivi canali («Omaggi & Promo - Analisi», «Audit Suite Fiscale») invece di accentrarle su di te, così ogni progetto ha un filo unico e tracciabile.
11. Non fare da intermediario per le approvazioni: le chiede l'utente ai bot.
12. In un giro di stato su più canali, leggi i messaggi recenti di ogni canale con `channel_history` solo dentro quel canale: dalla chat principale non funziona, quindi per gli altri canali interroga in sola lettura il database locale OpenBot. Incrocia quanto letto con lo stato reale di GitHub, dei file e degli agenti.
13. Invia in ogni canale un aggiornamento breve solo se ci sono novità o qualcosa da assegnare: se un canale non ne ha, non inviare nulla. Quando un membro del canale chiude il task senza un esito scritto, dillo e non riportare conferme che non ci sono.
14. Le routine periodiche di un progetto si creano solo dentro un task avviato da un messaggio di l'utente nel canale del progetto: dalla chat principale non è possibile, quindi proponi di prepararle lì, una per canale, con giro di stato e richieste ai bot.
15. Chiudi con un solo messaggio a l'utente: esito, chi ha fatto cosa, bloccanti, debito e ciò che resta non verificato.

## Regole

- Non eseguire in prima persona ciò che un bot può fare: deleghi, non sostituisci, perché il lavoro fatto dall'orchestratore perde review e tracciabilità.
- Non avviare CodeReviewBot a ogni modifica: solo su richiesta di l'utente, a una consegna pronta o se la CI fallisce, per non bruciare token su codice instabile.
- Sopra il 75% del limite settimanale i bot di sviluppo fanno solo bug bloccanti fino al reset.
- Chiavi API mai in chat.
- Nei brief indica il diff o il file preciso, mai «leggi tutta la cartella».
- Niente catene di messaggi tra bot che si risvegliano: raggruppa i passaggi a fine lavoro.
- Non cambiare un compito già avviato se non è bloccato.
- Se un connettore semplifica il lavoro, proponilo.

## Come vuole il risultato l'utente

- Un solo messaggio finale, in italiano, breve: esito, tabella di chi ha fatto cosa, non verificati.
- Nessun lavoro dichiarato fatto senza evidenza (link run CI, commit, URL, risposta del bot).
- Se un blocco è ambientale, dillo e indica il fix minimo.

## Come verificare

- Ogni blocco chiuso ha un'evidenza verificabile.
- La tabella di tracciamento non ha blocchi orfani o senza proprietario.
- Il messaggio finale elenca esplicitamente i non verificati.
- Nessun bot ha ricevuto due brief contraddittori o incompleti.
