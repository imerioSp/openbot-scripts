#!/usr/bin/env python3
"""Converts Italian legislation to Markdown with the external `normattiva2md` tool.

Sources: a local Akoma Ntoso XML file (`--input FILE`) or a normattiva.it URL
(`--url URL`). Optional: a single article (`--art`). Output goes to stdout or to
`--output`. Search by name (`--search`, which may require an Exa key and is
interactive) is not exposed.

Exit code: 0 ok; 1 tool error or empty conversion; 2 invalid arguments, input or binary;
124 timeout.

Examples:
  python3 docs/normattiva_md.py --input law.xml --output law.md
  python3 docs/normattiva_md.py --url "https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-08-07;241"
  python3 docs/normattiva_md.py --input law.xml --art 4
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
    validate_url,
)

PROG = "normattiva_md.py"
TOOL = "normattiva2md"
ART_RE = re.compile(r"^[0-9]+[A-Za-z]*(-[A-Za-z0-9]+)?$")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Conversion of legislation (Akoma Ntoso XML or normattiva.it URL) to Markdown.",
        epilog="Exit code: 0 ok, 1 tool error or empty conversion, 2 invalid input/binary, 124 timeout.",
    )
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", "-i", help="local Akoma Ntoso XML file")
    source.add_argument("--url", "-u", help="normattiva.it URL")
    p.add_argument("--art", help="extract a single article (e.g. 4, 16bis)")
    p.add_argument("--with-urls", action="store_true", help="add links to normattiva.it")
    p.add_argument("--no-notes", action="store_true", help="exclude AGGIORNAMENTO blocks")
    p.add_argument("--opendata", action="store_true", help="download the Akoma Ntoso via the OpenData API")
    p.add_argument("--format", choices=["markdown"], default="markdown", help="output format (markdown only)")
    p.add_argument("--output", "-o", help="output Markdown file (default stdout)")
    p.add_argument("--timeout", type=positive_float, default=120, help="timeout in seconds (default 120)")
    p.add_argument("--bin", help="path (or name) of the normattiva2md executable")
    p.add_argument("--dry-run", action="store_true", help="print the resolved command without running it")
    return p


def check_normattiva_url(url: str) -> str:
    value = validate_url(url)
    host = (urlsplit(value).hostname or "").lower()
    if host != "normattiva.it" and not host.endswith(".normattiva.it"):
        raise WrapperError(f"--url must point to normattiva.it, received host {host!r}")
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
            source = str(require_file(args.input, "XML file").resolve())
        else:
            source = check_normattiva_url(args.url)
        if args.art and not ART_RE.match(args.art):
            raise WrapperError(f"invalid --art: {args.art!r} (examples: 4, 16bis)")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args, source)
        if args.dry_run:
            print_dry_run(cmd)
            return 0
        proc = run_tool(cmd, timeout=args.timeout, env=child_env())
        if proc.returncode != 0:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"normattiva2md exited with code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if args.art and "## Art" not in proc.stdout and "Art." not in proc.stdout:
            return fail(PROG, f"article {args.art} not found in the document", EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(proc.stderr)
            return fail(PROG, f"empty conversion (nonexistent article or unrecognized document)\n{detail}".rstrip(), 1)
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"I/O error: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
