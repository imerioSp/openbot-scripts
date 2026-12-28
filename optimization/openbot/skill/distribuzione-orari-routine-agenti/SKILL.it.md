---
name: Distribuzione orari routine agenti
description: Ridistribuisce gli orari delle routine degli agenti per evitare
  conflitti, garantendo almeno 15 minuti tra un avvio e l'altro. Usala quando
  l'utente chiede di sistemare, controllare o ripianificare gli orari delle
  routine.
---

# Distribuzione orari routine agenti

## Procedura

1. **Raccogli tutte le routine di tutti gli agenti**: per ciascuna leggi nome, agente, stato (attiva o in pausa), espressione di pianificazione e fuso orario. Usa i tool routine dell'harness per lettura e modifica; se un dato manca, chiedilo invece di assumerlo.
2. **Normalizza gli orari in un unico fuso** (Europe/Rome) prima di confrontarli. Regola: converti le routine dichiarate in UTC, perché altrimenti crei falsi conflitti o ne perdi di reali.
3. **Simula i prossimi 60 giorni** calcolando ogni orario di avvio. Regola: rispetta l'ancoraggio reale di ogni routine (settimanale, feriale, mensile, ogni N giorni), perché assumere solo la ricorrenza settimanale falsa la simulazione delle routine mensili.
4. **Ordina gli avvii nel tempo e individua i conflitti**: coppie che partono a meno di 15 minuti. Regola: la soglia è tra orari di avvio; se l'utente intende la distanza tra fine di una routine e inizio dell'altra, chiedilo prima di procedere.
5. **Sposta solo le routine in conflitto**: scegli lo slot libero più vicino all'orario originale e mantieni frequenza, giorno e fascia oraria (mattina, pomeriggio, sera, notte). Regola: non riscrivere le routine già distanti almeno 15 minuti, perché un cambio inutile aumenta il rischio di nuovi conflitti.
6. **Lascia invariate le routine in pausa**. Regola: una routine in pausa non occupa uno slot, ma non va nemmeno spostata senza richiesta.
7. **Applica uno spostamento alla volta e ri-simula dopo ogni modifica**. Regola: spostare una routine può creare un nuovo conflitto, quindi la verifica va rifatta sull'intero insieme aggiornato.
8. **Riverifica i 60 giorni** dopo l'ultimo cambio: distanza minima almeno 15 minuti e zero conflitti.
9. **Riporta in chat un solo messaggio**, con solo le routine cambiate (agente, routine, da → a), il numero di routine invariate e quelle in pausa, e il giorno più carico con il numero massimo di avvii.

## Decisioni

- Se l'utente chiede anche un controllo periodico, crea una routine di controllo ogni 30 giorni in uno slot libero, con la stessa procedura. Regola: non creare routine di controllo se non è stato chiesto esplicitamente.
- Se non esiste uno slot libero nella fascia oraria originale, proponi lo slot più vicino e attendi conferma prima di applicarlo.
- Un ordine esplicito dell'utente vale come conferma; per modifiche non richieste chiedi prima il sì.

## Come l'utente vuole il risultato

- Italiano, conciso, una sola risposta: tabella dei soli cambi con il formato `Agente | Routine | Da → A`.
- Nessun elenco delle routine già a posto e nessun dettaglio del processo.

## Come verificare

- Ri-simula: distanza minima ≥ 15 minuti e nessuna coppia sotto soglia.
- Confronta prima e dopo: per ogni routine spostata frequenza, giorno e fascia oraria sono invariati.
- Le routine in pausa sono identiche a prima; il numero di routine attive non cambia.
- Nessun orario è stato interpretato nel fuso sbagliato.
- Se è stata creata la routine di controllo periodica, risulta attiva e in uno slot libero.
