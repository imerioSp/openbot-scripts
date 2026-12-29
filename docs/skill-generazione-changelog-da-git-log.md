# generazione-changelog-da-git-log

Genera una bozza di changelog leggendo la cronologia git tra due riferimenti.

## Scopo

Skill per agenti OpenBot: produce note di rilascio in Markdown a partire da `git log`, raggruppando i commit per tipo e segnalando i breaking change. Procedura riusabile, versione generica (senza dati personali o segreti).

## Quando usarla

Usala quando va preparato un changelog o le note di una release, oppure quando serve un riepilogo ordinato dei commit tra due tag/commit.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/generazione-changelog-da-git-log/` dal repo al workspace dell'agente (o installa la skill equivalente se già pubblicata).
2. Leggi `SKILL.it.md` (o la lingua che preferisci) e segui i passi in ordine.
3. Indica l'intervallo (es. ultimo tag..HEAD) e verifica la bozza prima di pubblicarla.

## Esempio

Chiedi all'agente: «usa la skill `generazione-changelog-da-git-log` per preparare il changelog tra v1.2.0 e HEAD».

Sorgente: skill locale di OpenBot, creata il 2026-12-29.
