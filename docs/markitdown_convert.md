# common/docs/markitdown_convert.it.py

**Scopo:** converte documenti locali (PDF, DOCX, PPTX, XLSX, HTML, CSV, ...) in Markdown con il tool esterno `markitdown`.

## Dipendenze

- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `markitdown` installato
- Per convertire PDF serve l'extra PDF nell'interprete che esegue `markitdown` (es. `pip install "markitdown[pdf]"`)

## Uso

```bash
python3 common/docs/markitdown_convert.it.py documento.pdf --output documento.md
python3 common/docs/markitdown_convert.it.py tabella.csv dati.xlsx
cat pagina.html | python3 common/docs/markitdown_convert.it.py - --extension .html
```

### Parametri

| Parametro | Descrizione |
|---|---|
| `inputs` | file da convertire; `-` o nessuno = stdin |
| `--extension` / `-x` | estensione suggerita per stdin (es. `.pdf`, `.html`) |
| `--mime-type` / `-m` | MIME type suggerito per stdin |
| `--charset` / `-c` | charset suggerito (es. `utf-8`) |
| `--keep-data-uris` | mantieni i data URI (immagini base64) |
| `--plugins` | abilita i plugin di terze parti installati |
| `--format` | formato output (solo `markdown`) |
| `--output` / `-o` | file Markdown di output (default stdout) |
| `--timeout` | timeout per file in secondi (default 120) |
| `--bin` | percorso (o nome) dell'eseguibile `markitdown` |
| `--dry-run` | stampa il comando risolto senza eseguirlo |

## Note

- Con più file ogni sezione è preceduta da un'intestazione con il nome del file.
- La conversione è locale: le opzioni cloud di markitdown (Document Intelligence, Content Understanding) non sono usate.

## Exit code

- `0` ok
- `1` errore di conversione
- `2` argomenti, input o binario non validi
- `124` timeout
