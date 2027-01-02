#!/usr/bin/env python3
"""Periodic audit of prompts/agents: measures size and flags overly large prompts.

Scans text files (default: *.md, *.txt, *.prompt, AGENTS.md) in the given folders,
computes simple metrics (characters, words, lines, token estimate ~ chars/4)
and flags files above the threshold. Does not modify files, does not call external services.

Exit code: 0 ok (even with warnings); 1 I/O error or invalid arguments.

Examples:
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
        description="Periodic prompt audit: sizes, token estimate and warnings.",
        epilog="Exit code: 0 ok, 1 error.",
    )
    p.add_argument(
        "paths",
        nargs="*",
        default=["."],
        help="files or folders to analyze (default: current folder)",
    )
    p.add_argument(
        "--glob",
        action="append",
        dest="globs",
        help=f"file name pattern to include (repeatable; default: {', '.join(DEFAULT_GLOBS)})",
    )
    p.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS, help="character threshold for a warning")
    p.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS, help="estimated token threshold for a warning")
    p.add_argument("--format", choices=["text", "json"], default="text", help="output format (default text)")
    p.add_argument("--output", "-o", help="output file (default stdout)")
    p.add_argument("--fail-on-warn", action="store_true", help="exit 1 if there are files above the threshold")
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
            print(f"{PROG}: warning: ignored path: {path}", file=sys.stderr)
            continue
        for item in candidates:
            if not item.is_file():
                continue
            resolved = item.resolve()
            if resolved in seen:
                continue
            # skip common technical folders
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
            print(f"{PROG}: warning: cannot read {path}: {exc}", file=sys.stderr)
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
        f"prompt audit: {t['files']} files, {t['chars']} characters, ~{t['tokens_est']} estimated tokens",
        f"thresholds: {report['max_chars']} characters, ~{report['max_tokens']} tokens | warnings: {t['warnings']}",
    ]
    if report["warnings"]:
        lines.append("files above threshold:")
        for item in sorted(report["warnings"], key=lambda x: x["chars"], reverse=True):
            reasons = ",".join(item.get("reasons", []))
            lines.append(
                f"- {item['path']}: {item['chars']} chars, ~{item['tokens_est']} tokens, {item['lines']} lines ({reasons})"
            )
    else:
        lines.append("no files above threshold.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.max_chars < 0 or args.max_tokens < 0:
        print(f"{PROG}: error: thresholds must be >= 0", file=sys.stderr)
        return 1
    globs = args.globs or list(DEFAULT_GLOBS)
    try:
        report = analyze(args.paths, globs, args.max_chars, args.max_tokens)
    except OSError as exc:
        print(f"{PROG}: error: {exc}", file=sys.stderr)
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
