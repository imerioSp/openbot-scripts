#!/usr/bin/env python3
"""Extrahiert den Haupttext einer Seite mit dem externen Tool `trafilatura`.

Quellen: `--url` (von trafilatura heruntergeladen), `--input FILE` (lokales HTML) oder HTML von
stdin. Trafilatura hat keine Option für eine HTML-Datei: die Datei wird über stdin übergeben.
Ausgabe: Text (Standard), markdown, json (mit Metadaten) oder html/xml.

Exit-Code: 0 ok; 1 Tool-Fehler, Download fehlgeschlagen oder kein extrahierter Inhalt;
2 ungültige Argumente, Eingabe oder Binary; 124 Timeout.

Beispiele:
  python3 docs/trafilatura_extract.py --url https://example.com/artikel --format markdown
  cat seite.html | python3 docs/trafilatura_extract.py
  python3 docs/trafilatura_extract.py --input seite.html --format json --output text.json
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.de.py"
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
        description="Extraktion des Haupttexts (von URL, HTML-Datei oder stdin) mit trafilatura.",
        epilog="Exit-Code: 0 ok, 1 Tool-Fehler oder kein Inhalt, 2 ungültige Eingabe/Binary, 124 Timeout.",
    )
    source = p.add_mutually_exclusive_group()
    source.add_argument("--url", "-u", help="URL der Seite zum Herunterladen und Extrahieren")
    source.add_argument("--input", "-i", help="lokale HTML-Datei (oder HTML von stdin, wenn weggelassen)")
    p.add_argument("--format", choices=list(FORMATS), default="text", help="Ausgabeformat (Standard text)")
    p.add_argument("--metadata", action="store_true", help="Metadaten einschließen (Titel, Autor, Datum...)")
    p.add_argument("--precision", action="store_true", help="Präzision bevorzugen (weniger Rauschen)")
    p.add_argument("--recall", action="store_true", help="Recall bevorzugen (mehr Text)")
    p.add_argument("--links", action="store_true", help="Links beibehalten")
    p.add_argument("--no-tables", action="store_true", help="Tabellen ausschließen")
    p.add_argument("--no-comments", action="store_true", help="Kommentare ausschließen")
    p.add_argument("--target-language", help="Zielsprache (ISO-639-1-Code, z. B. de)")
    p.add_argument("--output", "-o", help="Ausgabedatei (Standard stdout)")
    p.add_argument("--timeout", type=positive_float, default=60, help="Timeout in Sekunden (Standard 60)")
    p.add_argument("--bin", help="Pfad (oder Name) der trafilatura-Executable")
    p.add_argument("--dry-run", action="store_true", help="den aufgelösten Befehl ohne Ausführung ausgeben")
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
            raise WrapperError("--precision und --recall schließen sich aus")
        html: str | None = None
        if args.url:
            args.url = validate_url(args.url)
        elif args.input:
            path = require_file(args.input, "HTML-Datei")
            html = path.read_bytes().decode("utf-8", errors="replace")
        elif stdin_has_data():
            if not args.dry_run:
                from cli_wrap import read_stdin_text

                html = read_stdin_text()
        else:
            raise WrapperError("keine Eingabe: verwende --url, --input FILE oder HTML von stdin")
        if html is not None and not html.strip():
            raise WrapperError("leere HTML-Eingabe")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args)
        if args.dry_run:
            source = "--url" if args.url else ("Datei auf stdin" if args.input else "stdin")
            print_dry_run(cmd, notes=[f"Eingabe: {source}"])
            return 0
        proc = run_tool(cmd, timeout=args.timeout, input_text=None if args.url else (html or ""), env=child_env())
        stderr = clean_stderr(proc.stderr)
        if proc.returncode != 0:
            detail = tail_lines(stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"trafilatura beendete mit Code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(stderr)
            return fail(PROG, f"kein Inhalt extrahiert\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"E/A-Fehler: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
