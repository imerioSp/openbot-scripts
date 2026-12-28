# common/seo/seo_audit.it.py

**Scopo:** audit SEO tecnico + GEO di un sito con il tool esterno `seo-audit`, con riepilogo compatto.

## Dipendenze
- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `seo-audit` nel PATH (o `--bin`)

## Uso
```bash
python3 common/seo/seo_audit.it.py https://example.com --max-pages 20
python3 common/seo/seo_audit.it.py https://example.com --format json --output audit.json
python3 common/seo/seo_audit.it.py https://example.com --save-report report.json
```

Opzioni comuni: `--bin`, `--timeout`, `--output/-o`, `--format`, `--dry-run`. `--strict` propaga l'exit 1 del tool; di default il wrapper usa `--fail-on never` e riporta i findings.

## Exit code
- `0` ok
- `1` errore del tool o risultato non valido
- `2` argomenti/input/URL/binario non validi
- `124` timeout
