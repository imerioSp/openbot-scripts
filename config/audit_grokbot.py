#!/usr/bin/env python3
"""Shim di retrocompatibilita' per optimization/grok/config/audit_grokbot.it.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

_TARGET = Path(__file__).resolve().parents[1] / "optimization" / "grok" / "config" / "audit_grokbot.it.py"


def _load_target() -> Any:
    spec = importlib.util.spec_from_file_location("_openbot_shim_audit_grokbot", _TARGET)
    if spec is None or spec.loader is None:
        raise ImportError(f"Impossibile caricare {_TARGET}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


_mod = _load_target()
for _name in dir(_mod):
    if not _name.startswith("__"):
        globals()[_name] = getattr(_mod, _name)


def __getattr__(name: str) -> Any:
    return getattr(_mod, name)


if __name__ == "__main__":
    raise SystemExit(_mod.main())
