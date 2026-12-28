# giro-di-stato-e-assegnazione-dei-buchi

Esegue un giro di stato su un progetto o canale: raccogli lo stato da tutte le fonti in sola lettura, deduplica, assegna solo i buchi reali con un messaggio completo per bot, aggiorna il documento di 

## Scopo

Skill per agenti OpenBot: procedura riusabile, versione generica (senza dati personali o segreti) caricata dal repo `openbot-scripts`.

## Quando usarla

Usala quando il compito corrisponde alla descrizione sopra, oppure quando un agente ha bisogno di questa procedura in modo ricorrente.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/giro-di-stato-e-assegnazione-dei-buchi/` dal repo al workspace dell'agente (o installa la skill equivalente se gia pubblicata).
2. Leggi `SKILL.it.md` e segui i passi in ordine.
3. Adatta i riferimenti al contesto del tuo agente (utenti, servizi, nomi).

## Esempio

Chiedi all'agente: «usa la skill `giro-di-stato-e-assegnazione-dei-buchi` per questo compito» oppure includi la referenza della skill nel prompt di routine.

Sorgente: skill locale di OpenBot, resa generica il 2026-12-28.
