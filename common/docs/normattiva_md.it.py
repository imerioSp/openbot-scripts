#!/usr/bin/env python3
"""Converte norme italiane in Markdown con il tool esterno `normattiva2md`.

Sorgenti: file XML Akoma Ntoso locale (`--input FILE`) oppure URL di normattiva.it
(`--url URL`). Opzionale: un solo articolo (`--art`). L'output va su stdout o su `--output`.
La ricerca per nome (`--search`, che puo' richiedere una chiave Exa ed e' interattiva) non
e' esposta.

Exit code: 0 ok; 1 errore del tool o conversione vuota; 2 argomenti, input o binario non
validi; 124 timeout.

Esempi:
  python3 docs/normattiva_md.py --input legge.xml --output legge.md
  python3 docs/normattiva_md.py --url "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241"
  python3 docs/normattiva_md.py --input legge.xml --art 4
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
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.it.py"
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
        description="Conversione di norme (XML Akoma Ntoso o URL normattiva.it) in Markdown.",
        epilog="Exit code: 0 ok, 1 errore tool o conversione vuota, 2 input/binario non validi, 124 timeout.",
    )
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", "-i", help="file XML Akoma Ntoso locale")
    source.add_argument("--url", "-u", help="URL di normattiva.it")
    p.add_argument("--art", help="estrai un solo articolo (es. 4, 16bis)")
    p.add_argument("--with-urls", action="store_true", help="aggiungi i link a normattiva.it")
    p.add_argument("--no-notes", action="store_true", help="escludi i blocchi AGGIORNAMENTO")
    p.add_argument("--opendata", action="store_true", help="scarica l'Akoma Ntoso via API OpenData")
    p.add_argument("--format", choices=["markdown"], default="markdown", help="formato output (solo markdown)")
    p.add_argument("--output", "-o", help="file Markdown di output (default stdout)")
    p.add_argument("--timeout", type=positive_float, default=120, help="timeout in secondi (default 120)")
    p.add_argument("--bin", help="percorso (o nome) dell'eseguibile normattiva2md")
    p.add_argument("--dry-run", action="store_true", help="stampa il comando risolto senza eseguirlo")
    return p


def check_normattiva_url(url: str) -> str:
    value = validate_url(url)
    host = (urlsplit(value).hostname or "").lower()
    if host != "normattiva.it" and not host.endswith(".normattiva.it"):
        raise WrapperError(f"--url deve puntare a normattiva.it, ricevuto host {host!r}")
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
            source = str(require_file(args.input, "file XML").resolve())
        else:
            source = check_normattiva_url(args.url)
        if args.art and not ART_RE.match(args.art):
            raise WrapperError(f"--art non valido: {args.art!r} (esempi: 4, 16bis)")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args, source)
        if args.dry_run:
            print_dry_run(cmd)
            return 0
        proc = run_tool(cmd, timeout=args.timeout, env=child_env())
        if proc.returncode != 0:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"normattiva2md uscito con codice {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if args.art and "## Art" not in proc.stdout and "Art." not in proc.stdout:
            return fail(PROG, f"articolo {args.art} non trovato nel documento", EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(proc.stderr)
            return fail(
                PROG, f"conversione vuota (articolo inesistente o documento non riconosciuto)\n{detail}".rstrip(), 1
            )
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"errore di I/O: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
