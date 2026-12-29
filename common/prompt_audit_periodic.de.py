#!/usr/bin/env python3
"""Periodisches Audit der Prompts/Agenten: misst die Größe und meldt zu große Prompts.

Durchsucht Textdateien (Standard: *.md, *.txt, *.prompt, AGENTS.md) in den angegebenen
Ordnern, berechnet einfache Metriken (Zeichen, Wörter, Zeilen, Token-Schätzung ~ chars/4)
und meldet Dateien über der Schwelle. Ändert keine Dateien, ruft keine externen Dienste auf.

Exit-Code: 0 ok (auch mit Warnungen); 1 E/A-Fehler oder ungültige Argumente.

Beispiele:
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
        description="Periodisches Prompt-Audit: Größen, Token-Schätzung und Warnungen.",
        epilog="Exit-Code: 0 ok, 1 Fehler.",
    )
    p.add_argument(
        "paths",
        nargs="*",
        default=["."],
        help="zu analysierende Dateien oder Ordner (Standard: aktueller Ordner)",
    )
    p.add_argument(
        "--glob",
        action="append",
        dest="globs",
        help=f"Dateinamensmuster zum Einschließen (wiederholbar; Standard: {', '.join(DEFAULT_GLOBS)})",
    )
    p.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS, help="Zeichenschwelle für eine Warnung")
    p.add_argument(
        "--max-tokens", type=int, default=DEFAULT_MAX_TOKENS, help="geschätzte Token-Schwelle für eine Warnung"
    )
    p.add_argument("--format", choices=["text", "json"], default="text", help="Ausgabeformat (Standard text)")
    p.add_argument("--output", "-o", help="Ausgabedatei (Standard stdout)")
    p.add_argument("--fail-on-warn", action="store_true", help="Exit 1, wenn Dateien über der Schwelle liegen")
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
            print(f"{PROG}: Warnung: ignoriertes Pfad: {path}", file=sys.stderr)
            continue
        for item in candidates:
            if not item.is_file():
                continue
            resolved = item.resolve()
            if resolved in seen:
                continue
            # vermeidet übliche technische Ordner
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
            print(f"{PROG}: Warnung: {path} kann nicht gelesen werden: {exc}", file=sys.stderr)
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
        f"Prompt-Audit: {t['files']} Dateien, {t['chars']} Zeichen, ~{t['tokens_est']} geschätzte Token",
        f"Schwellen: {report['max_chars']} Zeichen, ~{report['max_tokens']} Token | Warnungen: {t['warnings']}",
    ]
    if report["warnings"]:
        lines.append("Dateien über der Schwelle:")
        for item in sorted(report["warnings"], key=lambda x: x["chars"], reverse=True):
            reasons = ",".join(item.get("reasons", []))
            lines.append(
                f"- {item['path']}: {item['chars']} Zeichen, ~{item['tokens_est']} Token, {item['lines']} Zeilen ({reasons})"
            )
    else:
        lines.append("keine Dateien über der Schwelle.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.max_chars < 0 or args.max_tokens < 0:
        print(f"{PROG}: Fehler: die Schwellen müssen >= 0 sein", file=sys.stderr)
        return 1
    globs = args.globs or list(DEFAULT_GLOBS)
    try:
        report = analyze(args.paths, globs, args.max_chars, args.max_tokens)
    except OSError as exc:
        print(f"{PROG}: Fehler: {exc}", file=sys.stderr)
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
