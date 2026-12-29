#!/usr/bin/env python3
"""Konvertiert italienische Rechtsvorschriften mit dem externen Tool `normattiva2md` in Markdown.

Quellen: eine lokale Akoma-Ntoso-XML-Datei (`--input FILE`) oder eine normattiva.it-URL
(`--url URL`). Optional: ein einzelner Artikel (`--art`). Die Ausgabe geht nach stdout
oder nach `--output`. Die Suche nach Name (`--search`, die einen Exa-Schlüssel erfordern
kann und interaktiv ist) wird nicht angeboten.

Exit-Code: 0 ok; 1 Tool-Fehler oder leere Konvertierung; 2 ungültige Argumente, Eingabe
oder Programm; 124 Timeout.

Beispiele:
  python3 docs/normattiva_md.py --input gesetz.xml --output gesetz.md
  python3 docs/normattiva_md.py --url "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241"
  python3 docs/normattiva_md.py --input gesetz.xml --art 4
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
    tail_lines,
    validate_url,
)

PROG = "normattiva_md.py"
TOOL = "normattiva2md"
ART_RE = re.compile(r"^[0-9]+[A-Za-z]*(-[A-Za-z0-9]+)?$")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Konvertierung von Rechtsvorschriften (Akoma-Ntoso-XML oder normattiva.it-URL) in Markdown.",
        epilog="Exit-Code: 0 ok, 1 Tool-Fehler oder leere Konvertierung, 2 ungültige Eingabe/Programm, 124 Timeout.",
    )
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", "-i", help="lokale Akoma-Ntoso-XML-Datei")
    source.add_argument("--url", "-u", help="normattiva.it-URL")
    p.add_argument("--art", help="einen einzelnen Artikel extrahieren (z. B. 4, 16bis)")
    p.add_argument("--with-urls", action="store_true", help="Links zu normattiva.it hinzufügen")
    p.add_argument("--no-notes", action="store_true", help="AGGIORNAMENTO-Blöcke ausschließen")
    p.add_argument("--opendata", action="store_true", help="das Akoma Ntoso über die OpenData-API herunterladen")
    p.add_argument("--format", choices=["markdown"], default="markdown", help="Ausgabeformat (nur markdown)")
    p.add_argument("--output", "-o", help="Markdown-Ausgabedatei (Standard stdout)")
    p.add_argument("--timeout", type=positive_float, default=120, help="Timeout in Sekunden (Standard 120)")
    p.add_argument("--bin", help="Pfad (oder Name) des normattiva2md-Programms")
    p.add_argument("--dry-run", action="store_true", help="den aufgelösten Befehl ausgeben, ohne ihn auszuführen")
    return p


def check_normattiva_url(url: str) -> str:
    value = validate_url(url)
    host = (urlsplit(value).hostname or "").lower()
    if host != "normattiva.it" and not host.endswith(".normattiva.it"):
        raise WrapperError(f"--url muss auf normattiva.it zeigen, erhaltener Host: {host!r}")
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
            source = str(require_file(args.input, "XML-Datei").resolve())
        else:
            source = check_normattiva_url(args.url)
        if args.art and not ART_RE.match(args.art):
            raise WrapperError(f"ungültiger --art: {args.art!r} (Beispiele: 4, 16bis)")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args, source)
        if args.dry_run:
            print_dry_run(cmd)
            return 0
        proc = run_tool(cmd, timeout=args.timeout, env=child_env())
        if proc.returncode != 0:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(
                PROG, f"normattiva2md beendete sich mit Code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR
            )
        if args.art and "## Art" not in proc.stdout and "Art." not in proc.stdout:
            return fail(PROG, f"Artikel {args.art} im Dokument nicht gefunden", EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(proc.stderr)
            return fail(
                PROG, f"leere Konvertierung (Artikel existiert nicht oder Dokument nicht erkannt)\n{detail}".rstrip(), 1
            )
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"E/A-Fehler: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
