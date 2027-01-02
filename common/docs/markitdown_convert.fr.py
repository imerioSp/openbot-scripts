#!/usr/bin/env python3
"""Convertit des documents (PDF, DOCX, PPTX, XLSX, HTML, CSV, ...) en Markdown avec `markitdown`.

Sources : un ou plusieurs fichiers locaux, ou stdin (`-` ou aucun fichier). Avec plusieurs
fichiers, chaque section est précédée d'un titre avec le nom du fichier. La conversion est
locale : les options cloud de markitdown (Document Intelligence, Content Understanding)
ne sont pas utilisées.

Code de sortie : 0 ok ; 1 erreur de conversion ; 2 arguments, entrée ou exécutable non
valides ; 124 timeout.

Exemples :
  python3 docs/markitdown_convert.py document.pdf --output document.md
  python3 docs/markitdown_convert.py tableau.csv donnees.xlsx
  cat page.html | python3 docs/markitdown_convert.py - --extension .html
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.fr.py"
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
    read_stdin_text,
    require_file,
    resolve_binary,
    run_tool,
    stdin_has_data,
    tail_lines,
)

PROG = "markitdown_convert.py"
TOOL = "markitdown"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Conversion locale de documents en Markdown avec markitdown.",
        epilog="Code de sortie : 0 ok, 1 erreur de conversion, 2 entrée/exécutable non valides, 124 timeout.",
    )
    p.add_argument("inputs", nargs="*", metavar="FILE", help="fichiers à convertir ; '-' ou aucun = stdin")
    p.add_argument("--extension", "-x", help="extension suggérée pour stdin (ex. .pdf, .html)")
    p.add_argument("--mime-type", "-m", help="type MIME suggéré pour stdin")
    p.add_argument("--charset", "-c", help="charset suggéré (ex. utf-8)")
    p.add_argument("--keep-data-uris", action="store_true", help="conserver les data URI (images base64)")
    p.add_argument("--plugins", action="store_true", help="activer les plugins tiers installés")
    p.add_argument("--format", choices=["markdown"], default="markdown", help="format de sortie (markdown uniquement)")
    p.add_argument("--output", "-o", help="fichier Markdown de sortie (défaut stdout)")
    p.add_argument("--timeout", type=positive_float, default=120, help="timeout par fichier en secondes (défaut 120)")
    p.add_argument("--bin", help="chemin (ou nom) de l'exécutable markitdown")
    p.add_argument("--dry-run", action="store_true", help="afficher la commande résolue sans l'exécuter")
    return p


def build_command(binary: str, args: argparse.Namespace, source: str | None) -> list[str]:
    cmd = [binary]
    if source is not None:
        cmd.append(source)
    else:
        if args.extension:
            ext = args.extension if args.extension.startswith(".") else f".{args.extension}"
            cmd += ["--extension", ext]
        if args.mime_type:
            cmd += ["--mime-type", args.mime_type]
    if args.charset:
        cmd += ["--charset", args.charset]
    if args.keep_data_uris:
        cmd.append("--keep-data-uris")
    if args.plugins:
        cmd.append("--use-plugins")
    return cmd


def convert(binary: str, cmd: list[str], stdin_text: str | None, timeout: float, label: str) -> str:
    proc = run_tool(cmd, timeout=timeout, input_text=stdin_text, env=child_env())
    if proc.returncode != 0:
        detail = tail_lines(proc.stderr, limit=4) or tail_lines(proc.stdout)
        raise WrapperError(f"markitdown a quitté avec le code {proc.returncode} sur {label}\n{detail}".rstrip(), 1)
    return proc.stdout


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        inputs = list(args.inputs)
        if inputs.count("-") > 1:
            raise WrapperError("stdin ('-') ne peut apparaître qu'une seule fois")
        use_stdin = not inputs or inputs == ["-"] or "-" in inputs
        files = [i for i in inputs if i != "-"]
        if use_stdin and not inputs and not args.dry_run and not stdin_has_data():
            raise WrapperError("aucune entrée : indiquez un ou plusieurs fichiers ou passez le document par stdin")
        paths = [require_file(f).resolve() for f in files]
        binary = resolve_binary(TOOL, args.bin, extra_dirs=[Path(sys.executable).resolve().parent])
        if args.dry_run:
            sources: list[str | None] = [str(p) for p in paths] or [None]
            if "-" in inputs and paths:
                sources.append(None)
            for source in sources:
                print_dry_run(build_command(binary, args, source))
            return 0
        stdin_text = read_stdin_text() if use_stdin else None
        parts: list[str] = []
        multi = len(paths) + (1 if use_stdin else 0) > 1
        for path in paths:
            text = convert(binary, build_command(binary, args, str(path)), None, args.timeout, path.name)
            parts.append(f"# {path.name}\n\n{text.strip()}\n" if multi else text.strip() + "\n")
        if use_stdin:
            text = convert(binary, build_command(binary, args, None), stdin_text or "", args.timeout, "stdin")
            parts.append(f"# stdin\n\n{text.strip()}\n" if multi else text.strip() + "\n")
        emit("\n".join(parts).rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erreur d'E/S : {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
