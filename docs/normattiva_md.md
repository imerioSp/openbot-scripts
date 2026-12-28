# common/docs/normattiva_md.it.py

**Scopo:** converte norme italiane (XML Akoma Ntoso o URL di normattiva.it) in Markdown con il tool esterno `normattiva2md`.

## Dipendenze

- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `normattiva2md` installato

## Uso

```bash
python3 common/docs/normattiva_md.it.py --input legge.xml --output legge.md
python3 common/docs/normattiva_md.it.py --url "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241"
python3 common/docs/normattiva_md.it.py --input legge.xml --art 4
```

### Parametri

| Parametro | Descrizione |
|---|---|
| `--input` / `-i` | file XML Akoma Ntoso locale |
| `--url` / `-u` | URL di normattiva.it |
| `--art` | estrai un solo articolo (es. `4`, `16bis`) |
| `--with-urls` | aggiungi i link a normattiva.it |
| `--no-notes` | escludi i blocchi AGGIORNAMENTO |
| `--opendata` | scarica l'Akoma Ntoso via API OpenData |
| `--format` | formato output (solo `markdown`) |
| `--output` / `-o` | file Markdown di output (default stdout) |
| `--timeout` | timeout in secondi (default 120) |
| `--bin` | percorso (o nome) dell'eseguibile `normattiva2md` |
| `--dry-run` | stampa il comando risolto senza eseguirlo |

## Note

- Sorgenti ammesse: file XML Akoma Ntoso locale (`--input`) oppure URL di normattiva.it (`--url`).
- La ricerca per nome (`--search`), che può richiedere una chiave Exa ed è interattiva, non è esposta dal wrapper.

## Exit code

- `0` ok
- `1` errore del tool o conversione vuota
- `2` argomenti, input o binario non validi
- `124` timeout
