# gestione-captcha-con-takeover-guidato

Gestisce un CAPTCHA senza aggirarlo: riconosce il blocco, chiede il takeover umano nel browser persistente, aspetta l'esito e riprende il flusso. Usala quando un modulo, un login o una pagina di conco

## Scopo

Skill per agenti OpenBot: procedura riusabile, versione generica (senza dati personali o segreti) caricata dal repo `openbot-scripts`.

## Quando usarla

Usala quando il compito corrisponde alla descrizione sopra, oppure quando un agente ha bisogno di questa procedura in modo ricorrente.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/gestione-captcha-con-takeover-guidato/` dal repo al workspace dell'agente (o installa la skill equivalente se gia pubblicata).
2. Leggi `SKILL.it.md` e segui i passi in ordine.
3. Adatta i riferimenti al contesto del tuo agente (utenti, servizi, nomi).

## Esempio

Chiedi all'agente: «usa la skill `gestione-captcha-con-takeover-guidato` per questo compito» oppure includi la referenza della skill nel prompt di routine.

Sorgente: skill locale di OpenBot, resa generica il 2026-12-28.
