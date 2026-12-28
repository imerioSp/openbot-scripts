# common/cli_wrap.it.py (modulo interno)

**Scopo:** utility condivise dai wrapper CLI dei tool esterni (`common/seo/`, `common/qa/`, `common/docs/`, `common/llm/`). Non è uno script da eseguire direttamente.

## Cosa fornisce
- Risoluzione binario: `--bin` > `PATH` (`shutil.which`) > `~/.local/bin` > cartelle note.
- Exit code standard: `0` ok, `1` errore tool/risultato non valido, `2` argomenti/input/binario non validi, `124` timeout.
- `--dry-run`, timeout con chiusura dei processi figli (nuova sessione), output UTF-8 sicuro, file temporanei rimossi.
- Helper per parsing argomenti, URL, esecuzione processi, formattazione output.

## Uso (import)
```python
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cli_wrap import resolve_binary, run_tool, ...
```
