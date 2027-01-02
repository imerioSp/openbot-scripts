#!/usr/bin/env python3
"""Converte normas italianas em Markdown com a ferramenta externa `normattiva2md`.

Fontes: um arquivo XML Akoma Ntoso local (`--input FILE`) ou uma URL de normattiva.it
(`--url URL`). Opcional: um único artigo (`--art`). A saída vai para stdout ou para
`--output`. A busca por nome (`--search`, que pode exigir uma chave Exa e é interativa)
não é exposta.

Código de saída: 0 ok; 1 erro da ferramenta ou conversão vazia; 2 argumentos, entrada ou
binário inválidos; 124 timeout.

Exemplos:
  python3 docs/normattiva_md.py --input lei.xml --output lei.md
  python3 docs/normattiva_md.py --url "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241"
  python3 docs/normattiva_md.py --input lei.xml --art 4
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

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
    validate_url,
)

PROG = "normattiva_md.py"
TOOL = "normattiva2md"
ART_RE = re.compile(r"^[0-9]+[A-Za-z]*(-[A-Za-z0-9]+)?$")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Conversão de normas (XML Akoma Ntoso ou URL normattiva.it) em Markdown.",
        epilog="Código de saída: 0 ok, 1 erro de ferramenta ou conversão vazia, 2 entrada/binário inválidos, 124 timeout.",
    )
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", "-i", help="arquivo XML Akoma Ntoso local")
    source.add_argument("--url", "-u", help="URL de normattiva.it")
    p.add_argument("--art", help="extrair um único artigo (ex. 4, 16bis)")
    p.add_argument("--with-urls", action="store_true", help="adicionar os links para normattiva.it")
    p.add_argument("--no-notes", action="store_true", help="excluir os blocos AGGIORNAMENTO")
    p.add_argument("--opendata", action="store_true", help="baixar o Akoma Ntoso via API OpenData")
    p.add_argument("--format", choices=["markdown"], default="markdown", help="formato de saída (apenas markdown)")
    p.add_argument("--output", "-o", help="arquivo Markdown de saída (padrão stdout)")
    p.add_argument("--timeout", type=positive_float, default=120, help="timeout em segundos (padrão 120)")
    p.add_argument("--bin", help="caminho (ou nome) do executável normattiva2md")
    p.add_argument("--dry-run", action="store_true", help="imprimir o comando resolvido sem executá-lo")
    return p


def check_normattiva_url(url: str) -> str:
    value = validate_url(url)
    host = (urlsplit(value).hostname or "").lower()
    if host != "normattiva.it" and not host.endswith(".normattiva.it"):
        raise WrapperError(f"--url deve apontar para normattiva.it, host recebido: {host!r}")
    return value


def build_command(binary: str, args: argparse.Namespace, source: str) -> list[str]:
    cmd = [binary, "--input", source, "--quiet"]
    if args.art:
        cmd += ["--art", args.art]
    if args.with_urls:
        cmd.append("--with-urls")
    if args.no_notes:
        cmd.append("--no-notes")
    if args.opendata:
        cmd.append("--opendata")
    return cmd


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        if args.input:
            source = str(require_file(args.input, "arquivo XML").resolve())
        else:
            source = check_normattiva_url(args.url)
        if args.art and not ART_RE.match(args.art):
            raise WrapperError(f"--art inválido: {args.art!r} (exemplos: 4, 16bis)")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args, source)
        if args.dry_run:
            print_dry_run(cmd)
            return 0
        proc = run_tool(cmd, timeout=args.timeout, env=child_env())
        if proc.returncode != 0:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"normattiva2md saiu com código {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if args.art and "## Art" not in proc.stdout and "Art." not in proc.stdout:
            return fail(PROG, f"artigo {args.art} não encontrado no documento", EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(proc.stderr)
            return fail(
                PROG, f"conversão vazia (artigo inexistente ou documento não reconhecido)\n{detail}".rstrip(), 1
            )
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erro de E/S: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
