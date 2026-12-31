---
name: Deploy con approvatori
description: Porta un deploy in produzione dopo preview verificata, controlli e
  approvazioni previste, con rollback pronto; per il progetto servono gli ok di Test
  Engineer e CodeReviewBot. Usala per promuovere una preview o un deployment
  Vercel/Cloudflare in produzione.
---

# Deploy con approvatori

## Input
- Progetto, ambiente, URL o id del deployment candidato. Se manca, prendi l'ultimo deployment pronto della preview.

## Prima del deploy
1. Identifica il commit e lo SHA del candidato. Confronta con la produzione attuale. Regola: non promuovere un candidato ambiguo, perché il rollback e la verifica devono riferirsi a uno SHA preciso.
2. Verifica i check CI: nessun rosso, nessun check pendente che blocchi. Se il blocco dipende da una causa esterna al progetto, non fare merge finché la causa non è risolta, perché la CI resta la fonte di verità per il merge.
3. Apri la preview e fai uno smoke test breve: home, pagina principale, asset, console, mobile. Per il dettaglio usa la skill `Smoke test preview`. Regola: non saltare lo smoke test, perché un deploy "riuscito" può comunque servire una pagina rotta.
4. Controlla che non ci siano migrazioni distruttive o cambi di env non dichiarati. Regola: fermati se compaiono, perché possono rendere il rollback incompleto o rischioso.
5. Se la CI è bloccata da cause esterne, verifica la build di produzione in locale e pubblica o riusa la preview. Regola: la build locale verificata sostituisce solo la prova di build, perché la CI resta necessaria per il merge ma non deve bloccare il rilascio.

## Approvazione
- Prepara un riepilogo (anche con `openbot.ask_ui`) con: cosa va in produzione, SHA, URL preview, rischi, piano di rollback e raccomandazione. Regola: includi sempre il piano di rollback, perché serve una via di uscita immediata se la produzione degrada.
- Per i deploy il progetto raccogli gli ok espliciti di Test Engineer e CodeReviewBot dopo check verdi o, se la CI è bloccata da cause esterne, dopo build locale verificata e smoke test della preview. Senza entrambi gli ok, fermati e riporta il blocco.
- Un'approvazione vale solo per quel deployment. Se cambia lo SHA, raccogli di nuovo le approvazioni richieste, perché un nuovo artefatto può introdurre regressioni diverse.
- Quando preview, controlli (o verifica locale in caso di blocco CI esterno) e approvazioni previste sono a posto, procedi senza aspettare un'altra conferma di l'utente né lo sblocco esterno. Regola: non chiedere conferme aggiuntive, perché le approvazioni richieste e il piano di rollback sono già il gate previsto.
- In una routine, procedi solo se le approvazioni richieste sono già presenti nel contesto della routine; altrimenti riporta e fermati, perché la routine non può sostituire un gate mancante.

## Deploy
1. Promuovi il deployment con lo strumento Vercel/Cloudflare o la CLI del progetto. Regola: promuovi solo il deployment candidato approvato, perché evita di pubblicare un artefatto diverso.
2. Aspetta lo stato finale e verifica l'URL di produzione: status 200, versione/SHA atteso, health check, una pagina reale. Regola: non dichiarare successo sul solo stato della piattaforma, perché la produzione può rispondere in modo errato anche a deploy concluso.
3. Verifica il dato reale in produzione, non solo lo status: conta e controlla i contenuti chiave. Regola: controlla il contenuto, perché l'artefatto pubblicato può essere incompleto pur risultando online.
4. Controlla log e errori runtime dei primi minuti. Regola: monitora subito, perché gli errori di runtime possono comparire dopo il primo caricamento.
5. Se qualcosa fallisce, esegui subito il rollback al deployment precedente e verifica che la produzione torni sana. Regola: fai rollback prima dell'analisi approfondita, perché riduce l'impatto sull'utente.
6. Se la CI è bloccata da cause esterne e hai le approvazioni previste, fai il deploy manuale, verifica il dato reale in produzione e lascia aperta la PR. Regola: non chiudere la PR con il deploy manuale, perché il merge resta bloccato finché la causa esterna non è risolta.

## Risultato e verifica
- Una riga: `progetto | ambiente | SHA | URL | check | esito | rollback`.
- Poi al massimo 3 punti: cosa è cambiato, cosa resta da controllare, prossimo passo. Indica se è servito un deploy manuale.
- Se non hai deployato, dillo chiaramente e indica il blocco.
- Considera il lavoro riuscito solo se la produzione risponde correttamente, lo SHA/versione corrisponde e i contenuti chiave verificati sono presenti; altrimenti riporta il rollback o il blocco.
