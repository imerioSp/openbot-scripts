"""Utilities shared by the repo scripts (standard library only).

Scripts in subfolders load it with ``importlib`` (the file name carries a language suffix and is not importable the usual way)::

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

In the example, replace ``<lang>`` with the language of the importing script (e.g. ``openbot_io.en.py``).

Functions:
- csv_safe / csv_safe_row: neutralize CSV formula injection;
- ensure_parent: creates the parent folder of an output file;
- write_output: writes text to a file (creating folders) or to stdout;
- atomic_write_text: atomic write (temporary file + os.replace).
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
    """Neutralize a CSV cell that a spreadsheet would interpret as a formula.

    Text cells starting with ``=``, ``+``, ``-``, ``@``, tab or carriage return get a
    leading apostrophe. Numbers (including negative ones) and non-text values stay unchanged.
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
    """Create the parent folder of ``path`` if missing, and return the path."""
    p = Path(path)
    if p.parent and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    return p


def atomic_write_text(path: str | os.PathLike[str], text: str, encoding: str = "utf-8") -> None:
    """Write ``text`` atomically: temporary file in the same folder and os.replace."""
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
    """Write ``text`` to ``path`` (creating parent folders), or to stdout if ``path`` is empty."""
    if newline and not text.endswith("\n"):
        text += "\n"
    if path:
        ensure_parent(path).write_text(text, encoding=encoding)
    else:
        sys.stdout.write(text)
