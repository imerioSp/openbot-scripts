"""Utility condivise dagli script del repo (solo libreria standard).

Gli script nelle sottocartelle lo caricano con ``importlib`` (il nome del file ha il suffisso della lingua e non è importabile nel modo classico)::

    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "openbot_io", str(Path(__file__).resolve().parents[1] / "openbot_io.<lang>.py"))
assert spec is not None
    openbot_io = importlib.util.module_from_spec(spec)
    sys.modules["openbot_io"] = openbot_io
    assert spec is not None
    assert spec.loader is not None
    spec.loader.exec_module(openbot_io)
    from openbot_io import csv_safe, write_output

Nell'esempio, ``<lang>`` va sostituito con la lingua dello script che importa (es. ``openbot_io.en.py``).

Funzioni:
- csv_safe / csv_safe_row: neutralizzano la CSV formula injection;
- ensure_parent: crea la cartella padre di un file di output;
- write_output: scrive testo su file (creando le cartelle) o su stdout;
- atomic_write_text: scrittura atomica (file temporaneo + os.replace).
"""

from __future__ import annotations

import os
import re
import sys
import tempfile
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")
_PLAIN_NUMBER = re.compile(r"^[+-]?(\d+([.,]\d+)?|[.,]\d+)([eE][+-]?\d+)?%?$")


def csv_safe(value: Any) -> Any:
    """Neutralizza una cella CSV che un foglio di calcolo interpreterebbe come formula.

    Le celle testuali che iniziano con ``=``, ``+``, ``-``, ``@``, tabulazione o ritorno a
    capo ricevono un apostrofo iniziale. I numeri (anche negativi) e i valori non testuali
    restano invariati.
    """
    if not isinstance(value, str) or not value:
        return value
    if value[0] in _FORMULA_PREFIXES and not _PLAIN_NUMBER.match(value.strip()):
        return "'" + value
    return value


def csv_safe_row(row: Iterable[Any]) -> list[Any]:
    return [csv_safe(v) for v in row]


def csv_safe_mapping(row: Mapping[str, Any]) -> dict[str, Any]:
    return {k: csv_safe(v) for k, v in row.items()}


def ensure_parent(path: str | os.PathLike[str]) -> Path:
    """Crea la cartella padre di ``path`` se manca e restituisce il percorso."""
    p = Path(path)
    if p.parent and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    return p


def atomic_write_text(path: str | os.PathLike[str], text: str, encoding: str = "utf-8") -> None:
    """Scrive ``text`` in modo atomico: file temporaneo nella stessa cartella e os.replace."""
    p = ensure_parent(path)
    fd, tmp = tempfile.mkstemp(prefix=f".{p.name}.", suffix=".tmp", dir=str(p.parent))
    try:
        with os.fdopen(fd, "w", encoding=encoding) as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, p)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def write_output(text: str, path: str | None, *, encoding: str = "utf-8", newline: bool = True) -> None:
    """Scrive ``text`` in ``path`` (creando le cartelle padre) o su stdout se ``path`` e' vuoto."""
    if newline and not text.endswith("\n"):
        text += "\n"
    if path:
        ensure_parent(path).write_text(text, encoding=encoding)
    else:
        sys.stdout.write(text)
