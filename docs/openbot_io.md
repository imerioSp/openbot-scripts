# common/openbot_io.it.py (modulo interno)

**Scopo:** utility condivise dagli script del repo (solo libreria standard). Non è uno script da eseguire direttamente.

## Cosa fornisce
- `csv_safe` / `csv_safe_row`: neutralizzano la CSV formula injection.
- `ensure_parent`: crea la cartella padre di un file di output.
- `write_output`: scrive testo su file (creando le cartelle) o su stdout.
- `atomic_write_text`: scrittura atomica (file temporaneo + `os.replace`).

## Uso (import)
```python
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from openbot_io import csv_safe, write_output
```
