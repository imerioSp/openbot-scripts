---
name: Gestione CAPTCHA con takeover guidato
description: "Gestisce un CAPTCHA senza aggirarlo: riconosce il blocco, chiede il takeover umano nel browser persistente, aspetta l'esito e riprende il flusso. Usala quando un modulo, un login o una pagina di concorso mostra un CAPTCHA che non puoi completare da solo."
---

# Gestione CAPTCHA con takeover guidato

## Esito

Il CAPTCHA viene risolto da una persona, oppure il blocco viene riportato con chiarezza. Non provi mai a risolverlo o aggirarlo da solo.

## Procedura

1. Riconosci il blocco: testo "captcha", "verifica di sicurezza", "non sei un robot", immagine da selezionare o widget che non risponde.
2. Fermati e non ricaricare la pagina a ripetizione. Un retry cieco consuma la sessione e non risolve.
3. Nel browser persistente, con `openbot_browser.request_takeover` con reason `captcha`, apri il takeover sulla pagina bloccata.
4. Aspetta l'esito del takeover. Quando torna, rifai uno snapshot della pagina e verifica che il CAPTCHA sia sparito.
5. Riprendi dal passo successivo del flusso originale, senza ricominciare da capo.
6. Se il takeover non è disponibile o va a vuoto due volte, riporta: sito, pagina, tipo di CAPTCHA, cosa hai provato e cosa serve.

## In una routine

Non chiami `request_takeover` in una run di routine. Riporta il blocco con sito e pagina e fermati lì.

## Vincoli

- Mai risolvere il CAPTCHA con riconoscimento automatico, servizi esterni o overlay finti.
- Mai dichiarare inviato un modulo se il CAPTCHA non è stato superato davvero.
- Non chiedere credenziali in chat.

## Verifica

Il flusso riprende dalla pagina sbloccata e l'azione successiva riesce, oppure il blocco è riportato con dati verificabili.
