---
name: revisione-testi-legali
description: Rilegge bozze e pagine legali (privacy, cookie, termini, contatti, disclaimer) di un sito o prodotto digitale, elenca i problemi per gravità, propone il testo corretto pronto da incollare e separa ciò che va confermato dal titolare o da un avvocato.
---

# Revisione testi legali (non consulenza legale)

## Obiettivo
Dare una revisione concreta di un testo legale: cosa manca, cosa è rischioso o incoerente, cosa riscrivere.

## Procedura
1. **Perimetro**: leggi il testo o i file indicati e ricostruisci cosa fa il prodotto (dati raccolti, cookie/analytics, pagamenti, minori, account, upload di contenuti di terzi). Quando c'è il codice o la config, confronta il testo con il comportamento reale (tag, script, banner, storage, cookie effettivi).
2. **Confronto con i fatti noti**: titolare, indirizzo, P.IVA, dominio, contatti, provider, date. Non inventare mai questi dati: se mancano, scrivi `[DA CONFERMARE]`.
3. **Controllo per documento**:
   - privacy: base giuridica, finalità, conservazione, destinatari/trasferimenti extra-SEE, diritti, contatti, prova del consenso (art. 7 GDPR, es. log server e non solo scelta nel browser).
   - cookie/consenso: categorie reali, consenso prima degli script, rifiuto facile quanto l'accettazione, link "Gestisci consenso", segnali (es. Consent Mode) negati di default, coerenza testo-codice (senza consenso il tag si carica o no?).
   - termini: età minima, uso accettabile, contenuti utente, responsabilità, recesso se consumatore.
   - disclaimer: limiti del servizio (es. risultato non garantito).
   - contatti/dati societari dove richiesti.
4. **Fonti normative**: per una norma o una sentenza usa gov-it-legal-mcp (Normattiva, TAR/CdS) e cita articolo e link; ricorda che il testo MCP non è ufficiale e va verificato su Gazzetta Ufficiale o portale GA.
5. **Classifica** ogni problema come **bloccante**, **alto**, **medio**, **basso**, con il perché in una riga.
6. **Correzione**: per ogni punto scrivi il testo suggerito pronto da incollare.
7. **Chiusura**: lista `da confermare con il titolare/avvocato` e, se richiesto, commenta le lacune sulle issue Jira senza cambiarne stato o assegnatario.

## Controlli rapidi che evitano errori frequenti
- Il testo dice la stessa cosa del codice (caricamento script, durata conservazione, opzioni di consenso).
- Nomi norme corretti (es. direttiva ePrivacy, non "eIDeA"); date e tempi verbali coerenti; niente duplicati.
- Per AdSense/annunci in SEE/UK: verificare il requisito Google di CMP certificata quando si usa un banner proprio.
- Nessun dato personale o segreto nei testi di esempio.

## Output
1. Riepilogo in 2-3 righe con il numero di bloccanti.
2. Elenco per gravità: `[gravità] problema → correzione suggerita`.
3. Testi pronti da incollare.
4. Da confermare.

## Verifica
- Nessun dato inventato; ogni placeholder è marcato.
- Ogni problema ha una correzione almeno abbozzata.
- È chiaro che non è un parere legale e quando serve un avvocato o un commercialista.
