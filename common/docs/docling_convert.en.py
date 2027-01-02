#!/usr/bin/env python3
"""Converts documents (mostly PDFs with complex tables) to Markdown or JSON with `docling`.

Local wrapper for the external `docling` tool (offline conversion; models are downloaded
by docling only on first use). The binary is looked up in this order: `--docling-bin`,
the `DOCLING_BIN` environment variable, `~/.local/share/docling-venv/bin/docling`
(a dedicated venv is recommended), `docling` in the PATH or in `~/.local/bin`.

Exit code: 0 ok; 1 conversion error; 2 invalid arguments, input or binary; 124 timeout.

Examples:
  python3 docs/docling_convert.py regulation.pdf --output regulation.md
  python3 docs/docling_convert.py table.pdf --format json --output table.json
  python3 docs/docling_convert.py table.pdf --dry-run
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.en.py"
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
        description="Local conversion of documents (PDFs with complex tables) to Markdown or JSON with docling.",
        epilog="Exit code: 0 ok, 1 conversion error, 2 invalid input/binary, 124 timeout.",
    )
    p.add_argument("input", help="file to convert (e.g. PDF)")
    p.add_argument("--format", "-f", choices=["md", "json"], default="md", help="output format (default md)")
    p.add_argument("--output", "-o", help="output file (default stdout)")
    p.add_argument("--ocr", action=argparse.BooleanOptionalAction, default=None, help="enable/disable OCR")
    p.add_argument(
        "--tables",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="enable/disable table recognition",
    )
    p.add_argument("--timeout", type=positive_float, default=900, help="timeout in seconds (default 900)")
    p.add_argument("--docling-bin", help="path (or name) of the docling executable")
    p.add_argument("--dry-run", action="store_true", help="print the resolved command without running it")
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
            print_dry_run(build_command(binary, source, args.format, Path("<temp-folder>"), args))
            return 0
        with temp_dir("openbot-docling-") as outdir:
            cmd = build_command(binary, source, args.format, outdir, args)
            proc = run_tool(cmd, timeout=args.timeout, env=child_env())
            if proc.returncode != 0:
                detail = tail_lines(proc.stderr, limit=6) or tail_lines(proc.stdout)
                raise WrapperError(f"docling exited with code {proc.returncode} on {source.name}\n{detail}".rstrip(), 1)
            produced = sorted(outdir.glob(f"*{EXT[args.format]}"))
            if not produced:
                produced = sorted(p for p in outdir.rglob(f"*{EXT[args.format]}"))
            if not produced:
                detail = tail_lines(proc.stderr, limit=6)
                raise WrapperError(f"docling did not produce a {EXT[args.format]} file\n{detail}".rstrip(), 1)
            text = produced[0].read_text(encoding="utf-8")
        emit(text, args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"I/O error: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
