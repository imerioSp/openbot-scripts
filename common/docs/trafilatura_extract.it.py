#!/usr/bin/env python3
"""Estrae il testo principale di una pagina con il tool esterno `trafilatura`.

Sorgenti: `--url` (scaricato da trafilatura), `--input FILE` (HTML locale) oppure HTML da
stdin. Trafilatura non ha un'opzione per un file HTML: il file viene passato su stdin.
Output: testo (default), markdown, json (con metadati) oppure html/xml.

Exit code: 0 ok; 1 errore del tool, download fallito o nessun contenuto estratto;
2 argomenti, input o binario non validi; 124 timeout.

Esempi:
  python3 docs/trafilatura_extract.py --url https://example.com/articolo --format markdown
  cat pagina.html | python3 docs/trafilatura_extract.py
  python3 docs/trafilatura_extract.py --input pagina.html --format json --output testo.json
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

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
    stdin_has_data,
    tail_lines,
    validate_url,
)

PROG = "trafilatura_extract.py"
TOOL = "trafilatura"
FORMATS = {"text": "txt", "markdown": "markdown", "json": "json", "html": "html", "xml": "xml"}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Estrazione del testo principale (da URL, file HTML o stdin) con trafilatura.",
        epilog="Exit code: 0 ok, 1 errore tool o nessun contenuto, 2 input/binario non validi, 124 timeout.",
    )
    source = p.add_mutually_exclusive_group()
    source.add_argument("--url", "-u", help="URL della pagina da scaricare ed estrarre")
    source.add_argument("--input", "-i", help="file HTML locale (oppure HTML da stdin se omesso)")
    p.add_argument("--format", choices=list(FORMATS), default="text", help="formato output (default text)")
    p.add_argument("--metadata", action="store_true", help="includi i metadati (titolo, autore, data...)")
    p.add_argument("--precision", action="store_true", help="preferisci la precisione (meno rumore)")
    p.add_argument("--recall", action="store_true", help="preferisci il richiamo (piu' testo)")
    p.add_argument("--links", action="store_true", help="mantieni i link")
    p.add_argument("--no-tables", action="store_true", help="escludi le tabelle")
    p.add_argument("--no-comments", action="store_true", help="escludi i commenti")
    p.add_argument("--target-language", help="lingua di destinazione (codice ISO 639-1, es. it)")
    p.add_argument("--output", "-o", help="file di output (default stdout)")
    p.add_argument("--timeout", type=positive_float, default=60, help="timeout in secondi (default 60)")
    p.add_argument("--bin", help="percorso (o nome) dell'eseguibile trafilatura")
    p.add_argument("--dry-run", action="store_true", help="stampa il comando risolto senza eseguirlo")
    return p


def build_command(binary: str, args: argparse.Namespace) -> list[str]:
    cmd = [binary, "--output-format", FORMATS[args.format]]
    if args.url:
        cmd += ["--URL", args.url]
    if args.metadata or args.format == "json":
        cmd.append("--with-metadata")
    if args.precision:
        cmd.append("--precision")
    if args.recall:
        cmd.append("--recall")
    if args.links:
        cmd.append("--links")
    if args.no_tables:
        cmd.append("--no-tables")
    if args.no_comments:
        cmd.append("--no-comments")
    if args.target_language:
        cmd += ["--target-language", args.target_language]
    return cmd


def clean_stderr(stderr: str) -> str:
    skip = ("DependencyWarning", "warnings.warn(", "PySocks")
    return "\n".join(line for line in stderr.splitlines() if not any(s in line for s in skip))


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        if args.precision and args.recall:
            raise WrapperError("--precision e --recall sono alternativi")
        html: str | None = None
        if args.url:
            args.url = validate_url(args.url)
        elif args.input:
            path = require_file(args.input, "file HTML")
            html = path.read_bytes().decode("utf-8", errors="replace")
        elif stdin_has_data():
            if not args.dry_run:
                from cli_wrap import read_stdin_text

                html = read_stdin_text()
        else:
            raise WrapperError("nessun input: usa --url, --input FILE oppure HTML da stdin")
        if html is not None and not html.strip():
            raise WrapperError("input HTML vuoto")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args)
        if args.dry_run:
            source = "--url" if args.url else ("file su stdin" if args.input else "stdin")
            print_dry_run(cmd, notes=[f"input: {source}"])
            return 0
        proc = run_tool(cmd, timeout=args.timeout, input_text=None if args.url else (html or ""), env=child_env())
        stderr = clean_stderr(proc.stderr)
        if proc.returncode != 0:
            detail = tail_lines(stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"trafilatura uscito con codice {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(stderr)
            return fail(PROG, f"nessun contenuto estratto\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"errore di I/O: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
