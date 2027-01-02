---
name: Corrección de lint y permisos del repositorio
description: Corrige errores de lint (ruff, EXE001, mypy) en repos clonados con core.fileMode false, restaurando los bits ejecutables mediante git index y aplicando fix minimos. Usa cuando la CI indica scripts no ejecutables o warning mypy repetidos en un branch de auditoría.
---

## Procedimiento

1. **Diagnóstico**: lancia el linter/verifier del repo (es. `ruff check`, mypy) sul branch e raccogli l'elenco completo dei problemi. Raggruppa per categoria (EXE001, I001 import, formattazione, mypy).
   - Regola: se la CI segnala decine/centinaia di "script non eseguibile", verifica subito `git config core.fileMode`: se è `false` i bit esecutivi si sono persi durante il clone e il problema è di indice, non di codice.

2. **Chmod esecutivi via index**: per ogni script segnalato lancia `git update-index --chmod=+x <file>` (o un ciclo `for` sui file da ruff/EXE001).
   - Regola: usa `update-index --chmod=+x` e non `chmod +x` locale, perché con `core.fileMode false` il chmod locale non viene registrato da git e la CI continuerebbe a fallire.

3. **Import e formattazione**: applica i fix automatici (`ruff check --fix` per I001, poi `ruff format`) e verifica con `ruff check` pulito.

4. **Mypy con fix minimo**: per warning ripetuti su punti generici (es. attributo opzionale restituito da una API stdlib), applica il fix meno invasivo che risolve: un `assert` di narrowing sul valore, oppure annotazioni esplicite sui moduli toccati.
   - Regola: preferisci l'assert di narrowing a modifiche invasive (refactor, wrapper, tipi custom): il fix resta minimale, leggibile e reversibile.

5. **Commit separati per categoria**: un commit per chmod+I001, uno per format, uno per mypy: facilita review e revert.

6. **Attribuzione dei problemi**: prima di attribuire i problemi al branch, controlla se esistono anche su `main` (es. lancia il verifier su main o confronta i run CI).
   - Regola: molti errori lint sono preesistenti su main e il branch li espone solo perché esegue il verifier per primo: dichiararlo evita di dare la colpa sbagliata al branch.

7. **Verifica finale**: fai girare il verifier/CI sul branch fino a verde; dopo il merge controlla che la CI su `main` sia verde.

8. **Report**: al coordinatore passa l'elenco dei commit con hash, la categoria di fix per ciascuno, lo stato del verifier e la nota su cosa era preesistente su main.

## Risultato atteso

- `ruff check` e mypy senza errori; CI del PR verde e CI su `main` verde dopo il merge.
- Fix minimi e separati per categoria, niente refactoring non richiesti.

## Verifica

- `git ls-files -s` mostra mode `100755` sugli script toccati.
- Rilancio del verifier locale pulito prima del push.
- Run CI del PR e di `main` successivi al merge con esito success.