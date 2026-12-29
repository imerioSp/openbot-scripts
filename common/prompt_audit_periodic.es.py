#!/usr/bin/env python3
"""Auditoría periódica de prompts/agentes: mide el tamaño y avisa de prompts demasiado grandes.

Escanea archivos de texto (por defecto: *.md, *.txt, *.prompt, AGENTS.md) en las carpetas
indicadas, calcula métricas sencillas (caracteres, palabras, líneas, estimación de tokens ~
chars/4) y avisa de los archivos por encima del umbral. No modifica los archivos, no llama a
servicios externos.

Código de salida: 0 ok (aunque haya avisos); 1 error de E/S o argumentos no válidos.

Ejemplos:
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
        description="Auditoría periódica de prompts: tamaños, estimación de tokens y avisos.",
        epilog="Código de salida: 0 ok, 1 error.",
    )
    p.add_argument(
        "paths",
        nargs="*",
        default=["."],
        help="archivos o carpetas a analizar (por defecto: carpeta actual)",
    )
    p.add_argument(
        "--glob",
        action="append",
        dest="globs",
        help=f"patrón de nombre de archivo a incluir (repetible; por defecto: {', '.join(DEFAULT_GLOBS)})",
    )
    p.add_argument("--max-chars", type=int, default=DEFAULT_MAX_CHARS, help="umbral de caracteres para un aviso")
    p.add_argument(
        "--max-tokens", type=int, default=DEFAULT_MAX_TOKENS, help="umbral de tokens estimados para un aviso"
    )
    p.add_argument("--format", choices=["text", "json"], default="text", help="formato de salida (por defecto text)")
    p.add_argument("--output", "-o", help="archivo de salida (por defecto stdout)")
    p.add_argument("--fail-on-warn", action="store_true", help="salir con 1 si hay archivos por encima del umbral")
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
            print(f"{PROG}: aviso: ruta ignorada: {path}", file=sys.stderr)
            continue
        for item in candidates:
            if not item.is_file():
                continue
            resolved = item.resolve()
            if resolved in seen:
                continue
            # evita carpetas técnicas comunes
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
            print(f"{PROG}: aviso: no se puede leer {path}: {exc}", file=sys.stderr)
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
        f"auditoría de prompts: {t['files']} archivos, {t['chars']} caracteres, ~{t['tokens_est']} tokens estimados",
        f"umbrales: {report['max_chars']} caracteres, ~{report['max_tokens']} tokens | avisos: {t['warnings']}",
    ]
    if report["warnings"]:
        lines.append("archivos por encima del umbral:")
        for item in sorted(report["warnings"], key=lambda x: x["chars"], reverse=True):
            reasons = ",".join(item.get("reasons", []))
            lines.append(
                f"- {item['path']}: {item['chars']} caracteres, ~{item['tokens_est']} tokens, {item['lines']} líneas ({reasons})"
            )
    else:
        lines.append("ningún archivo por encima del umbral.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.max_chars < 0 or args.max_tokens < 0:
        print(f"{PROG}: error: los umbrales deben ser >= 0", file=sys.stderr)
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
