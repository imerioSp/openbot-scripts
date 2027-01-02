#!/usr/bin/env python3
"""Convertit des documents (surtout des PDF à tableaux complexes) en Markdown ou JSON avec `docling`.

Enveloppe locale de l'outil externe `docling` (conversion hors ligne ; les modèles sont
téléchargés par docling seulement à la première utilisation). L'exécutable est cherché
dans cet ordre : `--docling-bin`, la variable d'environnement `DOCLING_BIN`,
`~/.local/share/docling-venv/bin/docling` (un venv dédié est recommandé), `docling` dans
le PATH ou dans `~/.local/bin`.

Code de sortie : 0 ok ; 1 erreur de conversion ; 2 arguments, entrée ou exécutable non
valides ; 124 timeout.

Exemples :
  python3 docs/docling_convert.py reglement.pdf --output reglement.md
  python3 docs/docling_convert.py tableau.pdf --format json --output tableau.json
  python3 docs/docling_convert.py tableau.pdf --dry-run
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
        description="Conversion locale de documents (PDF à tableaux complexes) en Markdown ou JSON avec docling.",
        epilog="Code de sortie : 0 ok, 1 erreur de conversion, 2 entrée/exécutable non valides, 124 timeout.",
    )
    p.add_argument("input", help="fichier à convertir (ex. PDF)")
    p.add_argument("--format", "-f", choices=["md", "json"], default="md", help="format de sortie (défaut md)")
    p.add_argument("--output", "-o", help="fichier de sortie (défaut stdout)")
    p.add_argument("--ocr", action=argparse.BooleanOptionalAction, default=None, help="activer/désactiver l'OCR")
    p.add_argument(
        "--tables",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="activer/désactiver la reconnaissance des tableaux",
    )
    p.add_argument("--timeout", type=positive_float, default=900, help="timeout en secondes (défaut 900)")
    p.add_argument("--docling-bin", help="chemin (ou nom) de l'exécutable docling")
    p.add_argument("--dry-run", action="store_true", help="afficher la commande résolue sans l'exécuter")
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
            print_dry_run(build_command(binary, source, args.format, Path("<dossier-temporaire>"), args))
            return 0
        with temp_dir("openbot-docling-") as outdir:
            cmd = build_command(binary, source, args.format, outdir, args)
            proc = run_tool(cmd, timeout=args.timeout, env=child_env())
            if proc.returncode != 0:
                detail = tail_lines(proc.stderr, limit=6) or tail_lines(proc.stdout)
                raise WrapperError(
                    f"docling a quitté avec le code {proc.returncode} sur {source.name}\n{detail}".rstrip(), 1
                )
            produced = sorted(outdir.glob(f"*{EXT[args.format]}"))
            if not produced:
                produced = sorted(p for p in outdir.rglob(f"*{EXT[args.format]}"))
            if not produced:
                detail = tail_lines(proc.stderr, limit=6)
                raise WrapperError(f"docling n'a produit aucun fichier {EXT[args.format]}\n{detail}".rstrip(), 1)
            text = produced[0].read_text(encoding="utf-8")
        emit(text, args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erreur d'E/S : {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
