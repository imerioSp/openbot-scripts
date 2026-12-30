---
name: Proposte canali copia-incolla
description: Presenta istruzioni o modifiche per i canali come blocchi di testo
  pronti da copiare e incollare in chat, uno per canale, senza passaggi
  intermedi né richieste di conferma. Da usare ogni volta che si propongono
  titoli, istruzioni o membri di canali all'utente.
---

## Procedura

1. **Prepara tutte le proposte in un unico giro.** Prima di rispondere, completa l'intera elaborazione (testo, titoli, membri): le proposte devono essere definitive, non bozze.
2. **Formato: un blocco di testo per canale.** Per ogni canale, un blocco di codice `text` incorniciato da sezioni `##` con il nome del canale (e id/id short se noto), pronto da copiare e incollare in chat. Un solo messaggio con tutti i canali.
3. **Struttura interna di ogni istruzione** (sostituzione completa): `Scopo:`, poi sezioni `Stato`/`Pipeline` (solo se serve), `Ruoli` (uno per riga, «Nome: compito»), `Vincoli` (spese 0€ senza ok esplicito, deploy/merge solo con ok e CI verde, segreti, decisioni operative al coordinatore con l'utente che approva solo spese/pagamenti), `Output` (deliverable, stato, prossima azione).
4. **Titoli:** se cambia il titolo, proponilo nel blocco o accanto alla sezione del canale, come testo pronto, non come spiegazione.
5. **Nessun passaggio intermedio:** non chiedere «procedo?» né presentare opzioni A/B/C per il formato; consegnare i blocchi è già l'azione.
6. **Nessuna conferma né ringraziamento:** dopo l'incollaggio dell'utente, applica le modifiche e riporta solo l'esito (cosa applicata, verificato).
7. **Evita i meta-riferimenti:** dentro i blocchi niente note su come sono state scritte le istruzioni o riferimenti a conversazioni precedenti; i blocchi devono essere autonomi e leggibili da chiunque li incollino nel canale.

## Pitfall
- Non incassare mai più canali in un unico blocco: se sono uniti, l'incollaggio va a finire nel canale sbagliato.
- Non marcare i blocchi come «proposta» o «da confermare»: l'utente incolla direttamente; un testo ambiguo crea un giro in più.
- Non pubblicare i blocchi se manca anche solo un canale richiesto: il giro deve coprire tutte le modifiche in una volta, altrimenti servono giri di completamento.
- Se un limite piattaforma blocca l'applicazione (es. coda o limite messaggi), signalalo in una riga dopo i blocchi, non interrompendo la consegna.

## Risultato atteso
Un solo messaggio con: sezione `##` per ogni canale, un blocco `text` copia-incollabile per ciascuno, tutte le modifiche (istruzioni, titoli, membri) coperte. Verifica finale: ogni blocco è autonomo, sostitutivo completo, senza segreti o dati personali, e il conteggio dei canali corrisponde a quello richiesto.
