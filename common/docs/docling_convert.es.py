#!/usr/bin/env python3
"""Convierte documentos (sobre todo PDF con tablas complejas) a Markdown o JSON con `docling`.

Wrapper local de la herramienta externa `docling` (conversión sin conexión; los modelos
son descargados por docling solo en el primer uso). El ejecutable se busca en este
orden: `--docling-bin`, la variable de entorno `DOCLING_BIN`,
`~/.local/share/docling-venv/bin/docling` (se recomienda un venv dedicado), `docling`
en el PATH o en `~/.local/bin`.

Código de salida: 0 ok; 1 error de conversión; 2 argumentos, entrada o ejecutable no
válidos; 124 timeout.

Ejemplos:
  python3 docs/docling_convert.py reglamento.pdf --output reglamento.md
  python3 docs/docling_convert.py tabla.pdf --format json --output tabla.json
  python3 docs/docling_convert.py tabla.pdf --dry-run
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.es.py"
)
assert _cli_wrap_spec is not None
cli_wrap = importlib.util.module_from_spec(_cli_wrap_spec)
sys.modules["cli_wrap"] = cli_wrap
assert _cli_wrap_spec is not None
assert _cli_wrap_spec.loader is not None
_cli_wrap_spec.loader.exec_module(cli_wrap)
from cli_wrap import (
    EXIT_TOOL_ERROR,
    WrapperError,
    child_env,
    configure_stdio,
    emit,
    fail,
    positive_float,
    print_dry_run,
    require_file,
    resolve_binary,
    run_tool,
    tail_lines,
    temp_dir,
)

PROG = "docling_convert.py"
TOOL = "docling"
VENV_BIN = Path.home() / ".local" / "share" / "docling-venv" / "bin" / TOOL
EXT = {"md": ".md", "json": ".json"}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Conversión local de documentos (PDF con tablas complejas) a Markdown o JSON con docling.",
        epilog="Código de salida: 0 ok, 1 error de conversión, 2 entrada/ejecutable no válidos, 124 timeout.",
    )
    p.add_argument("input", help="archivo a convertir (p. ej. PDF)")
    p.add_argument("--format", "-f", choices=["md", "json"], default="md", help="formato de salida (predeterminado md)")
    p.add_argument("--output", "-o", help="archivo de salida (predeterminado stdout)")
    p.add_argument("--ocr", action=argparse.BooleanOptionalAction, default=None, help="activar/desactivar el OCR")
    p.add_argument(
        "--tables",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="activar/desactivar el reconocimiento de tablas",
    )
    p.add_argument("--timeout", type=positive_float, default=900, help="timeout en segundos (predeterminado 900)")
    p.add_argument("--docling-bin", help="ruta (o nombre) del ejecutable docling")
    p.add_argument("--dry-run", action="store_true", help="imprimir el comando resuelto sin ejecutarlo")
    return p


def find_binary(override: str | None) -> str:
    if not override and VENV_BIN.is_file():
        import os

        if os.access(VENV_BIN, os.X_OK):
            return str(VENV_BIN)
    return resolve_binary(TOOL, override, env_var="DOCLING_BIN")


def build_command(binary: str, source: Path, fmt: str, outdir: Path, args: argparse.Namespace) -> list[str]:
    cmd = [binary, "convert", str(source), "--to", fmt, "--output", str(outdir), "--quiet"]
    if args.ocr is not None:
        cmd.append("--ocr" if args.ocr else "--no-ocr")
    if args.tables is not None:
        cmd.append("--tables" if args.tables else "--no-tables")
    return cmd


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        source = require_file(args.input).resolve()
        binary = find_binary(args.docling_bin)
        if args.dry_run:
            print_dry_run(build_command(binary, source, args.format, Path("<carpeta-temporal>"), args))
            return 0
        with temp_dir("openbot-docling-") as outdir:
            cmd = build_command(binary, source, args.format, outdir, args)
            proc = run_tool(cmd, timeout=args.timeout, env=child_env())
            if proc.returncode != 0:
                detail = tail_lines(proc.stderr, limit=6) or tail_lines(proc.stdout)
                raise WrapperError(f"docling salió con código {proc.returncode} en {source.name}\n{detail}".rstrip(), 1)
            produced = sorted(outdir.glob(f"*{EXT[args.format]}"))
            if not produced:
                produced = sorted(p for p in outdir.rglob(f"*{EXT[args.format]}"))
            if not produced:
                detail = tail_lines(proc.stderr, limit=6)
                raise WrapperError(f"docling no produjo ningún archivo {EXT[args.format]}\n{detail}".rstrip(), 1)
            text = produced[0].read_text(encoding="utf-8")
        emit(text, args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"error de E/S: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
