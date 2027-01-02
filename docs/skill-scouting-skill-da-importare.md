# scouting-skill-da-importare

Cerca su Reddit, Hacker News, dev.to, GitHub e web skill/risorse importabili in OpenBot, le valuta con criteri di sicurezza e costi, evita i duplicati con un log condiviso e propone solo i candidati migliori.

## Scopo

Skill generica per agenti OpenBot: procedura riusabile per il giro di scouting di skill, MCP e tool esterni, senza installare nulla durante la ricerca.

## Quando usarla

- Nella routine giornaliera di scouting skill.
- A richiesta, quando serve una skill nuova per un agente.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/scouting-skill-da-importare/` dal repo al workspace dell'agente (o usa la copia locale equivalente).
2. Leggi `SKILL.it.md` e segui i passi in ordine: scope, fonti, valutazione, log anti-duplicati, proposta, verifica.
3. Adatta i riferimenti al contesto del tuo agente (log condiviso, registro repo valutati, ruoli esistenti).

## Esempio

Chiedi all'agente: «Esegui la routine di scouting skill: cerca nuove skill importabili in OpenBot su Reddit/HN/dev.to/GitHub, valuta i candidati e proponi solo le novità rispetto al log».

Sorgente: skill locale di OpenBot, resa generica il 2026-12-30.
