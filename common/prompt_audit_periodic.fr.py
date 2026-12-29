#!/usr/bin/env python3
"""Audit périodique des prompts/agents : mesure la taille et signale les prompts trop grands.

Parcourt les fichiers texte (par défaut : *.md, *.txt, *.prompt, AGENTS.md) dans les dossiers
indiqués, calcule des métriques simples (caractères, mots, lignes, estimation de tokens ~
chars/4) et signale les fichiers au-dessus du seuil. Ne modifie pas les fichiers, n'appelle
aucun service externe.

Code de sortie : 0 ok (même avec des avertissements) ; 1 erreur d'E/S ou arguments invalides.

Exemples :
  python3 prompt_audit_periodic.py
  python3 prompt_audit_periodic.py /data/OpenBot/Agents --glob 'AGENTS.md' --max-chars 12000
  python3 prompt_audit_periodic.py . --format json --output report.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, cast

PROG = "prompt_audit_periodic.py"
DEFAULT_GLOBS = ["AGENTS.md", "*.md", "*.txt", "*.prompt"]
DEFAULT_MAX_CHARS = 12000
DEFAULT_MAX_TOKENS = 3000


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Audit périodique des prompts : tailles, estimation de tokens et avertissements.",
        epilog="Code de sortie : 0 ok, 1 erreur.",
    )
    p.add_argument(
        "paths",
        nargs="*",
        default=["."],
        help="fichiers ou dossiers à analyser (par défaut : dossier courant)",
    )
    p.add_argument(
        "--glob",
        action="append",
        dest="globs",
        help=f"motif de nom de fichier à inclure (répétable ; par défaut : {', '.join(DEFAULT_GLOBS)})",
    )
    p.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS, help="seuil de caractères pour un avertissement")
    p.add_argument(
        "--max-tokens", type=int, default=DEFAULT_MAX_TOKENS, help="seuil de tokens estimés pour un avertissement"
    )
    p.add_argument("--format", choices=["text", "json"], default="text", help="format de sortie (par défaut text)")
    p.add_argument("--output", "-o", help="fichier de sortie (par défaut stdout)")
    p.add_argument("--fail-on-warn", action="store_true", help="sortie 1 s'il y a des fichiers au-dessus du seuil")
    return p


def _iter_files(paths: list[str], globs: list[str]) -> list[Path]:
    found: list[Path] = []
    seen: set[Path] = set()
    for raw in paths:
        path = Path(raw)
        if path.is_file():
            candidates = [path]
        elif path.is_dir():
            candidates = []
            for pattern in globs:
                candidates.extend(sorted(path.rglob(pattern)))
        else:
            print(f"{PROG}: avertissement : chemin ignoré : {path}", file=sys.stderr)
            continue
        for item in candidates:
            if not item.is_file():
                continue
            resolved = item.resolve()
            if resolved in seen:
                continue
            # évite les dossiers techniques courants
            if any(part in {".git", "__pycache__", "node_modules", ".venv", "venv"} for part in item.parts):
                continue
            seen.add(resolved)
            found.append(item)
    return sorted(found)


def _metrics(text: str) -> dict[str, int]:
    chars = len(text)
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    words = len(text.split())
    tokens_est = max(1, (chars + 3) // 4) if chars else 0
    return {"chars": chars, "words": words, "lines": lines, "tokens_est": tokens_est}


def analyze(paths: list[str], globs: list[str], max_chars: int, max_tokens: int) -> dict[str, Any]:
    files: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    for path in _iter_files(paths, globs):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            print(f"{PROG}: avertissement : impossible de lire {path} : {exc}", file=sys.stderr)
            continue
        item = {"path": str(path), **_metrics(text)}
        over_chars = cast(int, item["chars"]) > max_chars
        over_tokens = cast(int, item["tokens_est"]) > max_tokens
        item["over_limit"] = over_chars or over_tokens
        if item["over_limit"]:
            reasons = []
            if over_chars:
                reasons.append(f"chars>{max_chars}")
            if over_tokens:
                reasons.append(f"tokens_est>{max_tokens}")
            item["reasons"] = reasons
            warnings.append(item)
        files.append(item)
    totals = {
        "files": len(files),
        "warnings": len(warnings),
        "chars": sum(f["chars"] for f in files),
        "tokens_est": sum(f["tokens_est"] for f in files),
    }
    return {
        "tool": "prompt_audit_periodic",
        "max_chars": max_chars,
        "max_tokens": max_tokens,
        "totals": totals,
        "warnings": warnings,
        "files": files,
    }


def format_text(report: dict[str, Any]) -> str:
    t = report["totals"]
    lines = [
        f"audit des prompts : {t['files']} fichiers, {t['chars']} caractères, ~{t['tokens_est']} tokens estimés",
        f"seuils : {report['max_chars']} caractères, ~{report['max_tokens']} tokens | avertissements : {t['warnings']}",
    ]
    if report["warnings"]:
        lines.append("fichiers au-dessus du seuil :")
        for item in sorted(report["warnings"], key=lambda x: x["chars"], reverse=True):
            reasons = ",".join(item.get("reasons", []))
            lines.append(
                f"- {item['path']} : {item['chars']} caractères, ~{item['tokens_est']} tokens, {item['lines']} lignes ({reasons})"
            )
    else:
        lines.append("aucun fichier au-dessus du seuil.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.max_chars < 0 or args.max_tokens < 0:
        print(f"{PROG} : erreur : les seuils doivent être >= 0", file=sys.stderr)
        return 1
    globs = args.globs or list(DEFAULT_GLOBS)
    try:
        report = analyze(args.paths, globs, args.max_chars, args.max_tokens)
    except OSError as exc:
        print(f"{PROG} : erreur : {exc}", file=sys.stderr)
        return 1
    text = json.dumps(report, ensure_ascii=False, indent=2) if args.format == "json" else format_text(report)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    if args.fail_on_warn and report["totals"]["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
