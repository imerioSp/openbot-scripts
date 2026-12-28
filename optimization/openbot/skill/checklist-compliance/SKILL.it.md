---
name: checklist-compliance
description: Checklist di conformità normativa italiana per web app (privacy, cookie, disclaimer, testi obbligatori). Usala quando devi valutare rischi e adempimenti di un prodotto digitale, tracciando le lacune su Jira e riepilogandole a Orchestratore. Non è consulenza legale.
---

# Checklist compliance (non consulenza legale)

## Obiettivo
Evidenziare obblighi e rischi concreti, con cosa manca e cosa scrivere/mostrare.

## Procedura
1. **Perimetro**: cosa fa l'app, dati trattati (personali? sensibili?), tracking/cookie, pagamenti, minori, claim.
2. **Adempimenti**: privacy policy, cookie banner/consenso (se serve), termini/condizioni, disclaimer, dati societari/contatti dove richiesti. Per ogni script o tag di terze parti che carica cookie, indica quale categoria di consenso lo sblocca (es. pubblicità ≠ statistiche), se i segnali di Consent Mode sono negati di default e se "Accetta tutti" e "Rifiuta tutti" hanno pari evidenza, con link "Gestisci consenso". Verifica che il testo corrisponda al comportamento reale (es. senza consenso il tag non si carica affatto, oppure si caricano annunci non personalizzati) e che esista una prova del consenso (art. 7 GDPR, es. log lato server), non solo la scelta nel browser. Per AdSense in SEE/UK verifica il requisito Google di CMP certificata.
3. **Testi obbligatori in UI**: avvisi, etichette, consensi, conferme; tono chiaro, non ingannevole.
4. **Rischi**: classifica (alto/medio/basso) con base (norma/prassi) e mitigazione.
5. **Chiusura sulle lacune**: commenta ogni attività non coperta sulle issue Jira interessate, senza cambiare stato o assegnatario, perché le lacune non restino solo nel messaggio in chat; invia poi a Orchestratore il riepilogo di bloccanti, P2 e decisioni riservate a l'utente. Fallo sempre, anche se la checklist sembra completa.
6. **Limiti**: segnala quando serve un legale; per diciture fiscali o calcoli di imposte, chiedi la validazione di un professionista (commercialista o CAF) e verifica che i testi non confondano documenti diversi (es. Certificazione Unica e busta paga).

## Output
Tabella: `area | requisito | stato (ok/manca/da verificare) | rischio | azione`.
Aggiungi l'esito della chiusura: issue commentate e riepilogo inviato a Orchestratore.

## Verifica
- Ogni punto ha un'azione concreta.
- Le lacune sono tracciate su Jira e riepilogate a Orchestratore, non solo in chat.
- Chiarisci che non è parere legale.
