# fix-lint-e-permessi-su-repo

Corregge errori di lint (ruff, EXE001, mypy) su repo clonati con `core.fileMode false`, ripristinando i bit esecutivi via git index e applicando fix minimi.

## Scopo

Skill generica per agenti OpenBot: procedura riusabile per riportare la CI a verde con commit piccoli e separati per categoria, senza refactoring non richiesti.

## Quando usarla

- Quando la CI segnala script non eseguibili o warning mypy ripetuti su un branch di audit.
- Quando `ruff check` o `ruff format` falliscono su un repository clonato.

## Come si usa

1. Copia la cartella `optimization/openbot/skill/fix-lint-e-permessi-su-repo/` dal repo al workspace dell'agente.
2. Leggi `SKILL.it.md` e segui i passi: diagnosi, chmod esecutivi via index, import/formattazione, mypy con fix minimo, commit separati, attribuzione dei problemi, verifica finale.
3. Adatta i comandi del linter al progetto.

## Esempio

Chiedi all'agente: «La CI segnala decine di script non eseguibili e warning mypy sul branch: applica la skill fix-lint-e-permessi-su-repo con fix minimi e commit separati».

Sorgente: skill locale di OpenBot, resa generica il 2026-12-30.
