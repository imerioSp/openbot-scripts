"""Gemeinsame Hilfsfunktionen für die Skripte des Repositorys (nur Standardbibliothek).

Skripte in Unterordnern laden sie mit ``importlib`` (der Dateiname trägt ein Sprach-Suffix und ist nicht auf die übliche Weise importierbar)::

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

Im Beispiel ist ``<lang>`` durch die Sprache des importierenden Skripts zu ersetzen (z. B. ``openbot_io.en.py``).

Funktionen:
- csv_safe / csv_safe_row: neutralisieren CSV-Formelinjection;
- ensure_parent: erstellt den übergeordneten Ordner einer Ausgabedatei;
- write_output: schreibt Text in eine Datei (Ordner werden erstellt) oder auf stdout;
- atomic_write_text: atomisches Schreiben (temporäre Datei + os.replace).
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
    """Neutralisiert eine CSV-Zelle, die eine Tabellenkalkulation als Formel interpretieren würde.

    Textzellen, die mit ``=``, ``+``, ``-``, ``@``, Tabulator oder Wagenrücklauf beginnen,
    erhalten ein führendes Apostroph. Zahlen (auch negative) und Nicht-Textwerte bleiben
    unverändert.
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
    """Erstellt den übergeordneten Ordner von ``path``, falls er fehlt, und gibt den Pfad zurück."""
    p = Path(path)
    if p.parent and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    return p


def atomic_write_text(path: str | os.PathLike[str], text: str, encoding: str = "utf-8") -> None:
    """Schreibt ``text`` atomisch: temporäre Datei im selben Ordner und os.replace."""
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
    """Schreibt ``text`` nach ``path`` (erstellt übergeordnete Ordner) oder auf stdout, wenn ``path`` leer ist."""
    if newline and not text.endswith("\n"):
        text += "\n"
    if path:
        ensure_parent(path).write_text(text, encoding=encoding)
    else:
        sys.stdout.write(text)
