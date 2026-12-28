# common/docs/docling_convert.it.py

**Scopo:** converte documenti (soprattutto PDF con tabelle complesse) in Markdown o JSON con il tool esterno `docling`, usando conversione locale.

## Dipendenze

- Python 3.10+ (solo libreria standard per il wrapper)
- Tool esterno `docling` installato
- Venv dedicato consigliato: `python3 -m venv ~/.local/share/docling-venv && ~/.local/share/docling-venv/bin/pip install docling`
- Al primo uso `docling` può scaricare i propri modelli

## Uso

```bash
python3 common/docs/docling_convert.it.py regolamento.pdf --output regolamento.md
python3 common/docs/docling_convert.it.py tabella.pdf --format json --output tabella.json
python3 common/docs/docling_convert.it.py scansione.pdf --no-ocr --timeout 600
python3 common/docs/docling_convert.it.py tabella.pdf --dry-run
```

### Parametri

| Parametro | Descrizione |
|---|---|
| `input` | file da convertire (es. PDF) |
| `--format` / `-f` | formato output: `md` o `json` (default `md`) |
| `--output` / `-o` | file di output (default stdout) |
| `--ocr` / `--no-ocr` | abilita/disabilita l'OCR |
| `--tables` / `--no-tables` | abilita/disabilita il riconoscimento tabelle |
| `--timeout` | timeout in secondi (default 900) |
| `--docling-bin` | percorso (o nome) dell'eseguibile `docling` |
| `--dry-run` | stampa il comando risolto senza eseguirlo |

## Note

- Più lento e pesante di `markitdown_convert.it.py`, ma ricostruisce meglio le tabelle: usalo quando le tabelle contano.
- Il binario viene cercato in ordine: `--docling-bin`, variabile `DOCLING_BIN`, `~/.local/share/docling-venv/bin/docling`, poi `docling` nel PATH o in `~/.local/bin`.

## Exit code

- `0` ok
- `1` errore di conversione
- `2` argomenti, input o binario non validi
- `124` timeout
