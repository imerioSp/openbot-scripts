"""Utilitaires partagés par les scripts du dépôt (bibliothèque standard uniquement).

Les scripts dans les sous-dossiers le chargent avec ``importlib`` (le nom du fichier porte un suffixe de langue et n'est pas importable de manière classique)::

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

Dans l'exemple, remplacez ``<lang>`` par la langue du script importateur (ex. ``openbot_io.en.py``).

Fonctions :
- csv_safe / csv_safe_row : neutralisent l'injection de formules CSV ;
- ensure_parent : crée le dossier parent d'un fichier de sortie ;
- write_output : écrit du texte dans un fichier (en créant les dossiers) ou sur stdout ;
- atomic_write_text : écriture atomique (fichier temporaire + os.replace).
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
    """Neutralise une cellule CSV qu'un tableur interpréterait comme une formule.

    Les cellules de texte commençant par ``=``, ``+``, ``-``, ``@``, une tabulation ou un
    retour chariot reçoivent une apostrophe initiale. Les nombres (y compris négatifs) et
    les valeurs non textuelles restent inchangés.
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
    """Crée le dossier parent de ``path`` s'il manque et renvoie le chemin."""
    p = Path(path)
    if p.parent and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    return p


def atomic_write_text(path: str | os.PathLike[str], text: str, encoding: str = "utf-8") -> None:
    """Écrit ``text`` de manière atomique : fichier temporaire dans le même dossier puis os.replace."""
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
    """Écrit ``text`` dans ``path`` (en créant les dossiers parents), ou sur stdout si ``path`` est vide."""
    if newline and not text.endswith("\n"):
        text += "\n"
    if path:
        ensure_parent(path).write_text(text, encoding=encoding)
    else:
        sys.stdout.write(text)
