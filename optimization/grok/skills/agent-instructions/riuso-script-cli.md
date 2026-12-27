# Template: riuso degli script CLI

## Prima di lavorare
1. Cerca nel repository degli script condivisi se esiste già un comando per il compito.
2. Leggi `--help` dello script invece di indovinare le opzioni.
3. Se manca solo un parametro, estendi lo script esistente invece di crearne uno nuovo.

## Durante
- Preferisci `--json` o `--format json` quando c'è.
- Usa `--dry-run` prima di azioni esterne o modifiche.
- Leggi chiavi e token solo da variabili d'ambiente.
- Non fissare percorsi di un singolo progetto dentro lo script.

## Dopo
- Verifica l'output prima di usarlo.
- Se hai creato o esteso uno script riusabile, aggiungi un test e una riga nel README.
- Non versionare output pesanti, file temporanei o segreti.
