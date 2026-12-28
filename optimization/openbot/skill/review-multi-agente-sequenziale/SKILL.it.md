---
name: Review multi-agente sequenziale
description: "Esegue una review multi-agente sequenziale: interroga un agente
  alla volta scegliendolo in base al bisogno reale, chiede a ciascuno un
  contributo essenziale per il suo ruolo e chiude con un unico report che separa
  bloccanti go-live, debito dichiarato e nice-to-have."
---

# Review multi-agente sequenziale

Usa questa skill quando l'utente chiede una verifica o review totale con più agenti su un progetto o repo, o quando devi coordinare più bot di sviluppo senza ingaggiarli insieme.

## Procedura

1. **Fissa lo stato di partenza** prima di contattare chiunque. Controlla branch e ultimo commit (`git log -1 --oneline`, `git status`), PR/issue aperte (`gh pr list`, `gh issue list`) e la produzione (`Invoke-WebRequest` sulle pagine chiave, status HTTP e header). Annota i valori: servono a distinguere novità da riconferme.
   - Non partire da un'assunzione: se un altro agente ha già riportato un esito, verificalo o dichiaralo da riconfermare, non copiarlo nel report.

2. **Scegli i ruoli che servono davvero** e ordinali per dipendenza: prima chi verifica stato operativo e infrastruttura (CI, deploy, segreti, ambienti), poi chi valuta architettura e contratti, poi chi cerca gap di QA e copertura test, infine chi cura qualità e pulizia del codice. Se un ruolo non ha nulla da aggiungere, saltalo.

3. **Interroga un agente alla volta.** Un solo messaggio per agente, completo e autosufficiente: contesto, domanda mirata e formato atteso (`Status`, `Result`, `Evidence`). Imposta `priority: false` salvo attesa bloccante.
   - Chiedi il contributo essenziale del suo ruolo, non un parere generico: cosa è verde, cosa manca al go-live, con evidenza. Evita richieste vaghe di review.
   - Indica file o diff precisi; mai chiedere di leggere tutta la cartella.
   - Non avviare l'agente di code review a ogni modifica: solo su richiesta esplicita, a una consegna pronta o se la CI è rossa.

4. **Attendi la risposta prima di passare al prossimo.** Non inviare un secondo brief mentre il primo è in volo: le risposte si sovrappongono e non sai a chi attribuire un gap. Scegli il prossimo in base a ciò che è emerso (un problema di CSP apre un ruolo sicurezza, un gap di test apre un ruolo QA).

5. **Gestisci le risposte senza rumore.** Se un agente riconferma un esito già noto, registra nessuna novità e non aprire un nuovo giro. Se è bloccato, riporta il blocco una volta con la causa e passa avanti: ripetere la stessa richiesta non cambia l'esito.

6. **Chiudi con un unico report** all'utente, non con più messaggi e non con un nuovo giro tra bot. Tre sezioni fisse:
   - **Bloccanti go-live**: cosa impedisce la produzione, con impatto e fix atteso.
   - **Debito dichiarato**: cosa può uscire così purché documentato in changelog o ADR.
   - **Nice-to-have**: miglioramenti che non bloccano.
   Per ogni voce: agente che l'ha rilevata, evidenza (file, comando, output), sforzo stimato se noto. Chiudi con cosa manca all'utente: azioni che solo lui può fare (dominio, segreti, approvazioni).

## Come vuole il risultato

- Un solo messaggio finale, sintetico, in italiano, con le tre sezioni nell'ordine sopra.
- Ogni affermazione ha un'evidenza verificabile; niente stato dedotto o copiato da un altro agente.
- Non mostrare chiavi API o segreti, nemmeno parziali.
- Non proporre un nuovo giro di agenti se non è indispensabile.

## Verifica prima di consegnare

- Stato di produzione controllato dal vivo (status HTTP, non solo report altrui).
- Ogni ruolo previsto ha risposto o è stato saltato con motivo.
- Nessuna voce duplicata tra le sezioni; ogni bloccante è davvero tale.
- Il report contiene le azioni richieste all'utente per il go-live.
