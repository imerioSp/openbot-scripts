# common/docs/trafilatura_extract.it.py

**Scopo:** estrae il testo principale di una pagina web con il tool esterno `trafilatura`, da URL, file HTML locale o stdin.

## Dipendenze

- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `trafilatura` installato

## Uso

```bash
python3 common/docs/trafilatura_extract.it.py --url https://example.com/articolo --format markdown
cat pagina.html | python3 common/docs/trafilatura_extract.it.py
python3 common/docs/trafilatura_extract.it.py --input pagina.html --format json --output testo.json
```

### Parametri

| Parametro | Descrizione |
|---|---|
| `--url` / `-u` | URL della pagina da scaricare ed estrarre |
| `--input` / `-i` | file HTML locale (oppure HTML da stdin se omesso) |
| `--format` | formato output: `text`, `markdown`, `json`, `html`, `xml` (default `text`) |
| `--metadata` | includi i metadati (titolo, autore, data...) |
| `--precision` | preferisci la precisione (meno rumore) |
| `--recall` | preferisci il richiamo (più testo) |
| `--links` | mantieni i link |
| `--no-tables` | escludi le tabelle |
| `--no-comments` | escludi i commenti |
| `--target-language` | lingua di destinazione (codice ISO 639-1, es. `it`) |
| `--output` / `-o` | file di output (default stdout) |
| `--timeout` | timeout in secondi (default 60) |
| `--bin` | percorso (o nome) dell'eseguibile `trafilatura` |
| `--dry-run` | stampa il comando risolto senza eseguirlo |

## Note

- Trafilatura non ha un'opzione per un file HTML: il file viene passato su stdin dal wrapper.
- `trafilatura` 2.x blocca il download da indirizzi non pubblici (protezione SSRF). Per pagine locali usa `--input` o stdin.

## Exit code

- `0` ok
- `1` errore del tool, download fallito o nessun contenuto estratto
- `2` argomenti, input o binario non validi
- `124` timeout
