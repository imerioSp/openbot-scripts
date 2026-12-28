# common/seo/siteone_crawler.it.py

**Scopo:** crawl e analisi di un sito con il tool esterno `siteone-crawler`, con riepilogo compatto (punteggi, statistiche, problemi, 404).

## Dipendenze
- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `siteone-crawler` nel PATH (o `--bin`)

## Uso
```bash
python3 common/seo/siteone_crawler.it.py https://example.com --max-urls 50
python3 common/seo/siteone_crawler.it.py https://example.com --single-page --format json
```

Opzioni comuni: `--bin`, `--timeout`, `--output/-o`, `--format`, `--dry-run`.

## Note
- Il wrapper esegue il crawler in una cartella temporanea e disattiva i report HTML/TXT (il tool scriverebbe nella cartella corrente).

## Exit code
- `0` ok
- `1` errore del tool o risultato non valido
- `2` argomenti/input/URL/binario non validi
- `124` timeout
