#!/usr/bin/env python3
"""Extrait le texte principal d'une page avec l'outil externe `trafilatura`.

Sources : `--url` (téléchargé par trafilatura), `--input FILE` (HTML local) ou HTML depuis
stdin. Trafilatura n'a pas d'option pour un fichier HTML : le fichier est passé sur stdin.
Sortie : texte (défaut), markdown, json (avec métadonnées) ou html/xml.

Code de sortie : 0 ok ; 1 erreur de l'outil, téléchargement échoué ou aucun contenu extrait ;
2 arguments, entrée ou binaire invalides ; 124 timeout.

Exemples :
  python3 docs/trafilatura_extract.py --url https://example.com/article --format markdown
  cat page.html | python3 docs/trafilatura_extract.py
  python3 docs/trafilatura_extract.py --input page.html --format json --output texte.json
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
        description="Extraction du texte principal (depuis URL, fichier HTML ou stdin) avec trafilatura.",
        epilog="Code de sortie : 0 ok, 1 erreur d'outil ou aucun contenu, 2 entrée/binaire invalides, 124 timeout.",
    )
    source = p.add_mutually_exclusive_group()
    source.add_argument("--url", "-u", help="URL de la page à télécharger et extraire")
    source.add_argument("--input", "-i", help="fichier HTML local (ou HTML depuis stdin s'il est omis)")
    p.add_argument("--format", choices=list(FORMATS), default="text", help="format de sortie (défaut text)")
    p.add_argument("--metadata", action="store_true", help="inclure les métadonnées (titre, auteur, date...)")
    p.add_argument("--precision", action="store_true", help="privilégier la précision (moins de bruit)")
    p.add_argument("--recall", action="store_true", help="privilégier le rappel (plus de texte)")
    p.add_argument("--links", action="store_true", help="conserver les liens")
    p.add_argument("--no-tables", action="store_true", help="exclure les tableaux")
    p.add_argument("--no-comments", action="store_true", help="exclure les commentaires")
    p.add_argument("--target-language", help="langue cible (code ISO 639-1, ex. fr)")
    p.add_argument("--output", "-o", help="fichier de sortie (défaut stdout)")
    p.add_argument("--timeout", type=positive_float, default=60, help="timeout en secondes (défaut 60)")
    p.add_argument("--bin", help="chemin (ou nom) de l'exécutable trafilatura")
    p.add_argument("--dry-run", action="store_true", help="affiche la commande résolue sans l'exécuter")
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
            raise WrapperError("--precision et --recall sont mutuellement exclusifs")
        html: str | None = None
        if args.url:
            args.url = validate_url(args.url)
        elif args.input:
            path = require_file(args.input, "fichier HTML")
            html = path.read_bytes().decode("utf-8", errors="replace")
        elif stdin_has_data():
            if not args.dry_run:
                from cli_wrap import read_stdin_text

                html = read_stdin_text()
        else:
            raise WrapperError("aucune entrée : utilise --url, --input FILE ou du HTML depuis stdin")
        if html is not None and not html.strip():
            raise WrapperError("entrée HTML vide")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args)
        if args.dry_run:
            source = "--url" if args.url else ("fichier sur stdin" if args.input else "stdin")
            print_dry_run(cmd, notes=[f"entrée : {source}"])
            return 0
        proc = run_tool(cmd, timeout=args.timeout, input_text=None if args.url else (html or ""), env=child_env())
        stderr = clean_stderr(proc.stderr)
        if proc.returncode != 0:
            detail = tail_lines(stderr) or tail_lines(proc.stdout)
            return fail(
                PROG, f"trafilatura a quitté avec le code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR
            )
        if not proc.stdout.strip():
            detail = tail_lines(stderr)
            return fail(PROG, f"aucun contenu extrait\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erreur d'E/S : {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
