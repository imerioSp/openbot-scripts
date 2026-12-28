# routine-healthcheck

Audit the routines of all local OpenBot agents for token waste, offer a fleet checkup after install, decide routine cadence, or run the standing routine-healthcheck routine.

## Scopo

Skill per agenti OpenBot: procedura riusabile, versione generica (senza dati personali o segreti) caricata dal repo `openbot-scripts`.

## Quando usarla

Usala quando il compito corrisponde alla descrizione sopra, oppure quando un agente ha bisogno di questa procedura in modo ricorrente.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/routine-healthcheck/` dal repo al workspace dell'agente (o installa la skill equivalente se gia pubblicata).
2. Leggi `SKILL.it.md` e segui i passi in ordine.
3. Adatta i riferimenti al contesto del tuo agente (utenti, servizi, nomi).

## Esempio

Chiedi all'agente: «usa la skill `routine-healthcheck` per questo compito» oppure includi la referenza della skill nel prompt di routine.

Sorgente: skill locale di OpenBot, resa generica il 2026-12-28.
