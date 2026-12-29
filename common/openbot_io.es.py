"""Utilidades compartidas por los scripts del repositorio (solo biblioteca estándar).

Los scripts en subcarpetas lo cargan con ``importlib`` (el nombre del archivo incluye un sufijo de idioma y no se puede importar de la forma habitual)::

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

En el ejemplo, sustituye ``<lang>`` por el idioma del script que importa (p. ej. ``openbot_io.en.py``).

Funciones:
- csv_safe / csv_safe_row: neutralizan la inyección de fórmulas CSV;
- ensure_parent: crea la carpeta padre de un archivo de salida;
- write_output: escribe texto en un archivo (creando las carpetas) o en stdout;
- atomic_write_text: escritura atómica (archivo temporal + os.replace).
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
    """Neutraliza una celda CSV que una hoja de cálculo interpretaría como fórmula.

    Las celdas de texto que empiezan con ``=``, ``+``, ``-``, ``@``, tabulación o salto de
    línea reciben un apóstrofo inicial. Los números (también negativos) y los valores no
    textuales quedan sin cambios.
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
    """Crea la carpeta padre de ``path`` si falta y devuelve la ruta."""
    p = Path(path)
    if p.parent and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    return p


def atomic_write_text(path: str | os.PathLike[str], text: str, encoding: str = "utf-8") -> None:
    """Escribe ``text`` de forma atómica: archivo temporal en la misma carpeta y os.replace."""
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
    """Escribe ``text`` en ``path`` (creando las carpetas padre) o en stdout si ``path`` está vacío."""
    if newline and not text.endswith("\n"):
        text += "\n"
    if path:
        ensure_parent(path).write_text(text, encoding=encoding)
    else:
        sys.stdout.write(text)
