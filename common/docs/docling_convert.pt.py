#!/usr/bin/env python3
"""Converte documentos (principalmente PDFs com tabelas complexas) em Markdown ou JSON com `docling`.

Wrapper local da ferramenta externa `docling` (conversão offline; os modelos são
baixados pelo docling apenas no primeiro uso). O binário é procurado nesta ordem:
`--docling-bin`, a variável de ambiente `DOCLING_BIN`,
`~/.local/share/docling-venv/bin/docling` (um venv dedicado é recomendado), `docling`
no PATH ou em `~/.local/bin`.

Código de saída: 0 ok; 1 erro de conversão; 2 argumentos, entrada ou binário inválidos;
124 timeout.

Exemplos:
  python3 docs/docling_convert.py regimento.pdf --output regimento.md
  python3 docs/docling_convert.py tabela.pdf --format json --output tabela.json
  python3 docs/docling_convert.py tabela.pdf --dry-run
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.pt.py"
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
        description="Conversão local de documentos (PDFs com tabelas complexas) em Markdown ou JSON com docling.",
        epilog="Código de saída: 0 ok, 1 erro de conversão, 2 entrada/binário inválidos, 124 timeout.",
    )
    p.add_argument("input", help="arquivo a converter (ex. PDF)")
    p.add_argument("--format", "-f", choices=["md", "json"], default="md", help="formato de saída (padrão md)")
    p.add_argument("--output", "-o", help="arquivo de saída (padrão stdout)")
    p.add_argument("--ocr", action=argparse.BooleanOptionalAction, default=None, help="ativar/desativar o OCR")
    p.add_argument(
        "--tables",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="ativar/desativar o reconhecimento de tabelas",
    )
    p.add_argument("--timeout", type=positive_float, default=900, help="timeout em segundos (padrão 900)")
    p.add_argument("--docling-bin", help="caminho (ou nome) do executável docling")
    p.add_argument("--dry-run", action="store_true", help="imprimir o comando resolvido sem executá-lo")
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
            print_dry_run(build_command(binary, source, args.format, Path("<pasta-temporaria>"), args))
            return 0
        with temp_dir("openbot-docling-") as outdir:
            cmd = build_command(binary, source, args.format, outdir, args)
            proc = run_tool(cmd, timeout=args.timeout, env=child_env())
            if proc.returncode != 0:
                detail = tail_lines(proc.stderr, limit=6) or tail_lines(proc.stdout)
                raise WrapperError(f"docling saiu com código {proc.returncode} em {source.name}\n{detail}".rstrip(), 1)
            produced = sorted(outdir.glob(f"*{EXT[args.format]}"))
            if not produced:
                produced = sorted(p for p in outdir.rglob(f"*{EXT[args.format]}"))
            if not produced:
                detail = tail_lines(proc.stderr, limit=6)
                raise WrapperError(f"docling não produziu um arquivo {EXT[args.format]}\n{detail}".rstrip(), 1)
            text = produced[0].read_text(encoding="utf-8")
        emit(text, args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erro de E/S: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
