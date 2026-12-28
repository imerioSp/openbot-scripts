# common/qa/axe_audit.it.py

**Scopo:** audit di accessibilità WCAG con axe-core, con riepilogo per impatto.

## Dipendenze
- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `axe` + Chrome/ChromeDriver

## Uso
```bash
python3 common/qa/axe_audit.it.py https://example.com
python3 common/qa/axe_audit.it.py https://example.com --format json --fail-on-violations
```

Opzioni comuni: `--bin`, `--timeout`, `--output/-o`, `--format`, `--dry-run`. Tag predefiniti: `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`.

## Exit code
- `0` ok
- `1` errore del tool o violazioni (con `--fail-on-violations`)
- `2` argomenti/input/URL/binario non validi
- `124` timeout
