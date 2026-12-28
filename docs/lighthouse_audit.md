# common/seo/lighthouse_audit.it.py

**Scopo:** audit Lighthouse di una pagina (punteggi, metriche, audit non superati) con riepilogo compatto.

## Dipendenze
- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `lighthouse` + Chrome/Chromium

## Uso
```bash
python3 common/seo/lighthouse_audit.it.py https://example.com --categories seo,accessibility
python3 common/seo/lighthouse_audit.it.py https://example.com --preset desktop --chrome-flags="--headless=new"
python3 common/seo/lighthouse_audit.it.py https://example.com --format json --output report.json
```

Opzioni comuni: `--bin`, `--timeout`, `--output/-o`, `--format`, `--dry-run`. Chrome headless: `--chrome-flags="--headless=new --no-sandbox"` (sovrascrivibile).

## Exit code
- `0` ok
- `1` errore del tool o risultato non valido
- `2` argomenti/input/URL/binario non validi
- `124` timeout
