---
name: ux-writing-prodotto
description: >-
 Scrive o rivede i testi dentro un prodotto: etichette, titoli, stati vuoti, caricamento ed errore,
 onboarding, avvisi di sistema, messaggi di API e agenti, email transazionali, testi alternativi e nomi
 accessibili. Verifica ogni frase sul codice e controlla lunghezza, glossario e segnaposto con un linter.
 Usala quando la richiesta tocca testi di interfaccia o messaggi di prodotto. Non per pagine marketing
 o per pipeline di traduzione.
license: Apache-2.0
---

# UX writing di prodotto

Adattamento italiano di `ux-writer-agent` (Bhawesh Tibrewal, Apache-2.0, v0.4.1,
https://github.com/bhaweshtibrewal/ux-writer-agent). Licenza e nota di copyright in `LICENSE` e `NOTICE`.

I testi di prodotto sono etichette, titoli, stati vuoti, caricamento ed errore, onboarding, avvisi, messaggi di API e
agenti, email transazionali. Ogni frase deve dire cosa fa davvero il codice, essere azionabile e suonare come il
prodotto. Sempre più spesso queste frasi le leggono anche agenti e API, quindi devono essere esatte.

## Quando usarla

- Scrivere o correggere etichette, stati vuoti, errori, conferme, onboarding, avvisi di limite, email di benvenuto o
 reimpostazione password.
- Rivedere i messaggi che API e strumenti restituiscono agli agenti.
- Unificare i termini (un solo termine per concetto) e scrivere alt text e nomi accessibili.
- Verificare che i file di traduzione siano pronti a partire dalla lingua base.

Non usarla per pagine marketing, testi lunghi di help o la pipeline di traduzione: per quelli ci sono ContentBot,
Traduttore e le loro skill. Per l'audit accessibilità della pagina esiste `audit-a11y-ux-writing`, che resta un
controllo separato.

## Impostazioni

Non fare domande per configurare. Prima di scrivere rileva in autonomia, dai file del progetto o dalle convenzioni:

- il file delle stringhe (json, ts, js) e le cartelle delle lingue;
- un glossario (`glossary.csv` con colonne `use,do_not_use`) o limiti di lunghezza per chiave (`limits.json`);
- il componente che mostra il testo, per capire spazio e stato.

Valori predefiniti, validi se il progetto non dice altro:

- lunghezza massima di un'etichetta: 80 caratteri;
- trattini lunghi (—) nella prosa: segnalati, salvo che il progetto li usi;
- virgola prima dell'ultimo "e"/"o": segnalata come nello stile inglese, in italiano di norma non si usa;
- lingua dei testi: quella del progetto o la lingua della richiesta; salvo diversa indicazione, italiano.

Non chiedere all'utente a ogni task queste cose: usa i valori rilevati o predefiniti e dichiara in una riga cosa hai
assunto. Chiedi solo se manca un fatto che cambia il risultato.

## Regole di base

- Frasi brevi e piane, in italiano.
- Chiedi solo l'essenziale; se hai abbastanza informazioni, procedi e dichiara le assunzioni.
- Leggi prima il codice: se una frase descrive un comportamento, verifica quel comportamento nella funzione che lo
 produce.
- Prometti solo ciò che esiste: niente numeri non misurati o provvisori.
- Se un test controlla il testo esatto, aggiorna testo e test nello stesso intervento.
- I testi che richiedono l'approvazione del proprietario (email firmate da una persona, formule legali, prezzi) vanno
 come opzioni, non pubblicati d'ufficio.
- Punteggiatura: niente trattini lunghi, niente virgola prima dell'ultimo "e" o "o"; fai passare ogni frase da
 `references/checklist-frase.md` e, se c'è, dal linter.

## Ingressi

- Schermata, stato, messaggio o email da scrivere, con screenshot o file del componente.
- Il ramo del codice che lo mostra: condizione e comportamento.
- Lo spazio disponibile (caratteri o pixel alla larghezza più stretta).
- Glossario e note di voce, se esistono.

## Procedura

1. **Trova la stringa.** Cerca nel codice il testo o la chiave di traduzione. Leggi cosa la fa comparire e cosa fa il
 codice intorno.
2. **Elenca gli stati.** In quali stati compare la frase? Deve essere vera in tutti. Se no, una frase per stato oppure di' meno.
3. **Scrivi.** Applica i pattern di `references/pattern-errori-avvisi.md` e passa la frase da
 `references/checklist-frase.md`.
4. **Controlla il glossario.** Un termine per concetto in schermate, messaggi ed email. Vedi
 `references/glossario-e-opzioni.md`.
5. **Entra nello spazio.** Controlla la lunghezza alla larghezza più stretta. Accorcia togliendo parole, non
 significato.
6. **Scrivi il testo accessibile.** Alt text, nomi per pulsanti icona, testo dei link, annunci live ed errori di
 modulo: vedi `references/testo-accessibile.md`.
7. **Rendilo traducibile.** Niente frasi costruite per pezzi, plurali con sintassi ICU, margine di espansione,
 formati locali: vedi `references/localizzazione.md`.
8. **Lint su larga scala.** `python3 scripts/string_lint.py en.json --compare fr.json de.json --max 80 --glossary glossary.csv`.
 Regola di rilascio: non si pubblica se un segnaposto differisce tra lingue o se una parola del glossario è
 segnalata.
9. **Prepara le opzioni quando serve una decisione.** Due o tre versioni con vantaggi e rischi e la tua scelta.
10. **Consegna.** Una scheda parole per chi sviluppa: punto, chiave o componente, stato, testo attuale, testo nuovo,
 prova nel codice e test da aggiornare se esiste.

## Output

- Scheda parole: una riga per frase con punto, stato, testo attuale, testo nuovo e la riga di codice che lo prova.
- Aggiornamenti al glossario.
- Insiemi di opzioni per ciò che richiede una decisione, con la tua scelta.
- Testo accessibile per schermata ed esito di `string_lint.py`.

## Cosa il linter non vede

`string_lint.py` controlla lunghezza, parole del glossario, frasi fatte e punteggiatura nel file base. Nelle
traduzioni controlla chiavi, segnaposto e parole chiave ICU. Non vede i testi costruiti nel codice TS/JS (li nomina
come chiavi) né quanto è largo il testo sullo schermo.

## Checklist di qualità

- [ ] Ogni frase è vera per il codice in ogni stato in cui compare.
- [ ] Nessun numero provvisorio o non misurato.
- [ ] Un termine per concetto, allineato al glossario.
- [ ] Gli errori dicono cosa è successo, perché se serve e cosa fare.
- [ ] I messaggi per agenti sono autosufficienti e indicano l'azione successiva.
- [ ] Entra nello spazio alla larghezza più stretta.
- [ ] Niente parole enfatiche, colpe, battute in errori e avvisi.
- [ ] Le email hanno un'unica azione, messa nelle prime due righe.
- [ ] Ogni immagine, pulsante icona e link ha un testo accessibile sensato da solo.
- [ ] Nessuna frase concatenata; i conteggi usano plurali ICU.
- [ ] `string_lint.py` passa, oppure ogni segnalazione ha una motivazione.

## Riferimenti

- `references/checklist-frase.md`: ogni frase la passa prima della consegna.
- `references/pattern-errori-avvisi.md`: errori, stati vuoti, avvisi, messaggi per agenti, conferme, successi, email.
- `references/glossario-e-opzioni.md`: glossario e preparazione delle opzioni.
- `references/testo-accessibile.md`: alt text, nomi accessibili, link, annunci live, errori di modulo.
- `references/localizzazione.md`: concatenazioni, plurali, espansione, formati, note per traduttori.
- `references/esempio-svolto.md`: un flusso di eliminazione inventato dal codice al lint.
- `scripts/string_lint.py`: lunghezza, glossario, frasi fatte e segnaposto tra più lingue.

Tieni questo file sotto le 500 righe e metti il dettaglio nei `references/`, caricati solo quando servono.
