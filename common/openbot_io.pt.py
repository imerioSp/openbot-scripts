"""Utilitários partilhados pelos scripts do repositório (apenas biblioteca padrão).

Os scripts nas subpastas carregam-no com ``importlib`` (o nome do ficheiro inclui um sufixo de idioma e não é importável da forma habitual)::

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

No exemplo, substitua ``<lang>`` pelo idioma do script que importa (ex. ``openbot_io.en.py``).

Funções:
- csv_safe / csv_safe_row: neutralizam a injeção de fórmulas em CSV;
- ensure_parent: cria a pasta pai de um ficheiro de saída;
- write_output: escreve texto num ficheiro (criando as pastas) ou no stdout;
- atomic_write_text: escrita atómica (ficheiro temporário + os.replace).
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
    """Neutraliza uma célula CSV que uma folha de cálculo interpretaria como fórmula.

    As células de texto que começam com ``=``, ``+``, ``-``, ``@``, tabulação ou retorno de
    linha recebem um apóstrofo inicial. Os números (inclusive negativos) e os valores não
    textuais permanecem inalterados.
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
    """Cria a pasta pai de ``path`` se faltar e devolve o caminho."""
    p = Path(path)
    if p.parent and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    return p


def atomic_write_text(path: str | os.PathLike[str], text: str, encoding: str = "utf-8") -> None:
    """Escreve ``text`` de forma atómica: ficheiro temporário na mesma pasta e os.replace."""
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
    """Escreve ``text`` em ``path`` (criando as pastas pai) ou no stdout se ``path`` estiver vazio."""
    if newline and not text.endswith("\n"):
        text += "\n"
    if path:
        ensure_parent(path).write_text(text, encoding=encoding)
    else:
        sys.stdout.write(text)
