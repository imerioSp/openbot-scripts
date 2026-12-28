---
name: validare-pronuncia-con-suno
description: Esegue un vero A/B su Suno per capire se una grafia guidata cambia davvero la pronuncia cantata, poi aggiorna i contenuti distinguendo ciò che è testato da ciò che resta ipotesi. Usala quando devi validare accenti, doppie, iato o altre correzioni fonetiche prima di pubblicarle, o quando arrivano nuovi esiti di test.
---

# Validare pronuncia con Suno

## Procedura

1. **Chiedi l'ok a crediti e account.** Usa l'account e i crediti Suno solo con autorizzazione esplicita. Non pubblicare e non spendere altro senza ok.
2. **Scegli una sola strofa di prova**, identica per A e B, che contenga le parole bersaglio. Cambia una sola variabile alla volta, altrimenti la differenza non è attribuibile.
3. **Definisci A e B:** A è la grafia normale, B la grafia guidata da verificare (accento, trattino, divisione in sillabe). Annota esattamente le varianti.
4. **Conta i crediti prima di generare.** Una generazione costa N crediti e ogni take si somma: calcola quante coppie A/B riesci davvero a fare. Con pochi crediti il test resta un'indicazione, non una prova.
5. **Genera con il connettore Suno MCP** (creazione audio, attesa, analisi, voci). Mantieni identici stile, voce e parametri per A e B.
6. **Confronta dentro lo stesso brano, con 2 take per variante.** Non confrontare brani diversi. Chiediti solo: la parola bersaglio è cambiata? Se sì, il caso è testato con esito; se no, la correzione va declassata.
7. **Registra lo stato di ogni caso:** testato-confermato, `[testato: nessun effetto]`, incompleto, non testato. Non contare tra le correzioni attive un caso smentito o privo di esito A/B. Un filtro copyright o un errore non sono un esito: sono un test incompleto.
8. **Aggiorna i file indicati** (versioni cliente IT ed EN, o solo quelle richieste): togli le correzioni smentite, marca `[ipotesi]` e `[non testato]`, aggiorna conteggio, sezione risultati, checklist e crediti residui.
9. **Non toccare il master interno** se la richiesta riguarda solo le versioni cliente, e **non pubblicare** senza ok.
10. **Rispondi con cosa hai cambiato** e il nuovo conteggio delle correzioni attive.

### Regole per evitare gli errori tipici

- Accento (es. parola sdrucciola o piana): può non cambiare l'uscita, perché il modello spesso ignora il segno grafico. Non presentarlo come soluzione senza un confronto A/B.
- Trattino: non crea una pausa nelle doppie né nello iato. Non proporlo come fix automatico.
- Doppie: spesso escono già geminate con la grafia normale. Verifica il caso base prima di inventare una grafia guidata.
- Iato: due vocali vicine possono già essere separate. Testa una generazione con più take, non un singolo ascolto.
- GL, GN, SC ed enfasi: nel test esteso la grafia guidata (fami-lia, fami-lya, si-nyo-ra, shenza, amooore) non ha cambiato la pronuncia in modo affidabile. Non aggiungerle alle correzioni attive senza un nuovo A/B.
- Filtro copyright: può bloccare una variante. Segnala il caso come incompleto e non dedurne nulla sulla pronuncia.

## Come l'utente vuole il risultato

- Italiano chiaro, tono diretto con il "tu"; nelle versioni cliente niente nomi interni, account o sezioni di lavorazione.
- Ogni correzione ha uno stato esplicito: testata (con esito), ipotesi o non testata/incompleta.
- Niente numeri inventati: dichiara sempre i crediti residui e ciò che manca.
- Conteggi coerenti tra titolo, sottotitolo, sezione risultati e checklist (casi totali distinti dalle correzioni attive).
- Se aggiorni italiano e inglese, mantienili allineati e con il marcatore di lingua corretto.
- Con pochi crediti scrivi chiaramente "indicazione, non prova".

## Come verificare

- Ogni caso A/B riporta: variante A, variante B, numero di take, esito.
- I casi smentiti sono marcati `[testato: nessun effetto]` e nessuna correzione smentita è ancora elencata come attiva.
- Correzioni attive = casi totali − casi smentiti − casi non testati o incompleti.
- I crediti residui sono annotati e coerenti con la possibilità o meno di fare altri test.
- Le versioni cliente non contengono nomi interni; i passaggi in altra lingua hanno il marcatore `lang` giusto.
- Il master interno non è cambiato se non richiesto e nulla è stato pubblicato senza ok.
