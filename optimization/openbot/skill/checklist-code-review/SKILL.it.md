---
name: checklist-code-review
description: Checklist per code review di PR/diff (correttezza, sicurezza, test,
  leggibilità) con report standard senza righe ambigue e apertura delle issue
  sui rilievi. Usala quando devi rivedere codice o una pull request e quando
  devi approvare o mergiare, distinguendo un check instabile da un errore reale.
---

# Checklist code review

## Obiettivo
Trovare bug reali e rischi, con fix minimo e concreto.

## Procedura
1. **Contesto**: cosa cambia, area a rischio, file toccati.
2. **Correttezza**: casi limite, errori, null/vuoti, concorrenza, regressioni.
3. **Sicurezza**: input non fidati, authz, secret, injection, dipendenze.
4. **Test**: copertura del caso nuovo/bug, test fragili.
5. **Semplicità**: codice morto, complessità inutile, nomi chiari.
6. **SHA del fix**: prima di dichiarare una PR pronta o mergiabile, confronta lo SHA del commit del fix con l'head della PR: un fix pushato su un branch nuovo non aggiorna la PR, quindi va portato sul branch giusto senza force push e va atteso il nuovo CI su quello SHA.
7. **Check richiesti**: prima di assegnare a un altro agente il fix di un check obbligatorio rosso, verifica se è instabile: rilancia il job fallito e, se passa e `mergeable_state` è `clean`, approva e mergia. Un timeout di un test E2E non è di per sé un errore della PR, perché può dipendere dall'ambiente; se il rerun resta rosso, non mergiare e assegna il fix all'agente responsabile indicando PR, check, test e riga. Se `Audit (high)` fallisce per un pacchetto transitivo, verifica se la vulnerabilità è già presente su main: se sì, non chiedere un downgrade breaking, ma un override npm alla patch successiva dello stesso major.
8. **Rilievi**: se la review trova anomalie, migliorie o ottimizzazioni, apri sempre una issue e avvisa Orchestratore con il link, senza fermarti al report; se Linear rifiuta per limite di issue, apri su Jira (`ispbot.atlassian.net`, progetto `MYP`) invece di rimandare l'apertura.

## Output
- Lista findings: `severità | file:linea | problema | fix minimo`.
- Poi: cosa è ok / cosa manca per approvare.

## Report standard per una PR
Una riga per PR, senza placeholder:
`PR #<numero> | <titolo> | stato: <aperta/mergiata> | check: <verdi/rossi/pendenti> | mergeable: <sì/no/conflitto> | SHA rivisto: <sha> | azione: <approvata/mergiata/in attesa/bloccata> | motivo o blocco`

Regole:
- Non scrivere "(corretto sotto)" senza una correzione esplicita nella stessa riga.
- Se mergi, riporta lo SHA del merge e il check successivo.
- Se non mergi, indica in una riga chi deve fare cosa.
- Non dichiarare un check verde senza averlo letto.

## Verifica
- Ogni finding punta a riga/file reale.
- Nessun falso allarme spacciato per certezza.
- Ogni riga del report ha numero PR, SHA e azione coerenti.
