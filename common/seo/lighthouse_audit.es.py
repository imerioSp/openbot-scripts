#!/usr/bin/env python3
"""Auditoría Lighthouse de una página con la herramienta externa `lighthouse`.

Ejecuta `lighthouse <URL> --output=json --output-path=stdout --quiet` con
`--chrome-flags="--headless=new --no-sandbox"` (reemplazable con `--chrome-flags`)
e imprime un resumen compacto: puntuación de cada categoría, métricas principales y
audits no superados.

Código de salida: 0 ok; 1 error de la herramienta, error de ejecución de Lighthouse o
salida ilegible; 2 argumentos, URL o binario no válidos; 124 timeout.

Ejemplos:
  python3 seo/lighthouse_audit.py https://example.com
  python3 seo/lighthouse_audit.py https://example.com --preset desktop --categories seo,accessibility
  python3 seo/lighthouse_audit.py https://example.com --format json --output lh.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.es.py"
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
    as_dict,
    as_list,
    child_env,
    configure_stdio,
    emit,
    fail,
    non_negative_int,
    parse_json_output,
    positive_float,
    print_dry_run,
    render,
    resolve_binary,
    run_tool,
    shorten,
    tail_lines,
    validate_url,
)

PROG = "lighthouse_audit.py"
TOOL = "lighthouse"
DEFAULT_CHROME_FLAGS = "--headless=new --no-sandbox"
CATEGORIES = ("performance", "accessibility", "best-practices", "seo", "agentic-browsing")
METRICS = (
    "first-contentful-paint",
    "largest-contentful-paint",
    "total-blocking-time",
    "cumulative-layout-shift",
    "speed-index",
)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Auditoría Lighthouse de una página, con resumen compacto para bots.",
        epilog="Código de salida: 0 ok, 1 error de la herramienta, 2 entrada/binario no válido, 124 timeout.",
    )
    p.add_argument("url", help="URL de la página (http:// o https://)")
    p.add_argument(
        "--categories",
        default=",".join(CATEGORIES[:4]),
        help="categorías separadas por comas: " + ", ".join(CATEGORIES) + " (predeterminado las cuatro primeras)",
    )
    p.add_argument("--preset", choices=["perf", "experimental", "desktop"], help="preset de Lighthouse")
    p.add_argument("--form-factor", choices=["mobile", "desktop"], help="form factor para la puntuación")
    p.add_argument(
        "--chrome-flags",
        default=DEFAULT_CHROME_FLAGS,
        help=f'flags para Chrome (predeterminado "{DEFAULT_CHROME_FLAGS}"; cadena vacía = ninguno)',
    )
    p.add_argument(
        "--max-failed", type=non_negative_int, default=15, help="audits no superados mostrados (predeterminado 15)"
    )
    p.add_argument(
        "--format", choices=["text", "json", "raw"], default="text", help="formato de salida (predeterminado text)"
    )
    p.add_argument("--output", "-o", help="archivo de salida (predeterminado stdout)")
    p.add_argument("--timeout", type=positive_float, default=180, help="timeout total en segundos (predeterminado 180)")
    p.add_argument("--bin", help="ruta (o nombre) del ejecutable lighthouse")
    p.add_argument("--dry-run", action="store_true", help="imprime el comando resuelto sin ejecutarlo")
    return p


def parse_categories(value: str) -> list[str]:
    cats = [c.strip().lower() for c in value.split(",") if c.strip()]
    if not cats:
        raise WrapperError("--categories vacío")
    unknown = [c for c in cats if c not in CATEGORIES]
    if unknown:
        raise WrapperError(f"categorías desconocidas: {', '.join(unknown)} (válidas: {', '.join(CATEGORIES)})")
    return list(dict.fromkeys(cats))


def build_command(binary: str, args: argparse.Namespace, url: str, categories: list[str]) -> list[str]:
    cmd = [binary, url, "--output=json", "--output-path=stdout", "--quiet", f"--only-categories={','.join(categories)}"]
    if args.chrome_flags.strip():
        cmd.append(f"--chrome-flags={args.chrome_flags}")
    if args.preset:
        cmd.append(f"--preset={args.preset}")
    if args.form_factor:
        cmd.append(f"--form-factor={args.form_factor}")
    return cmd


def summarize(report: dict[str, Any], max_failed: int) -> tuple[dict[str, Any], str]:
    categories = as_dict(report.get("categories"))
    audits = as_dict(report.get("audits"))
    scores = {
        key: (round(cat["score"] * 100) if isinstance(cat.get("score"), int | float) else None)
        for key, cat in categories.items()
        if isinstance(cat, dict)
    }
    relevant: list[str] = []
    for cat in categories.values():
        if isinstance(cat, dict):
            for ref in cat.get("auditRefs") or []:
                if isinstance(ref, dict) and ref.get("id") and ref.get("weight", 0) != 0:
                    relevant.append(str(ref["id"]))
    failed = []
    for audit_id in dict.fromkeys(relevant):
        audit = audits.get(audit_id)
        if not isinstance(audit, dict):
            continue
        score = audit.get("score")
        mode = audit.get("scoreDisplayMode")
        if isinstance(score, int | float) and score < 1 and mode not in ("informative", "notApplicable", "manual"):
            failed.append(
                {
                    "id": audit_id,
                    "title": shorten(audit.get("title"), 140),
                    "score": score,
                    "display": audit.get("displayValue"),
                }
            )
    failed.sort(key=lambda a: float(a["score"] or 0))
    metrics = {}
    for metric in METRICS:
        audit = audits.get(metric)
        if isinstance(audit, dict) and audit.get("displayValue"):
            metrics[metric] = audit["displayValue"]
    data = {
        "tool": TOOL,
        "url": report.get("finalDisplayedUrl") or report.get("finalUrl") or report.get("requestedUrl"),
        "lighthouse_version": report.get("lighthouseVersion"),
        "scores": scores,
        "metrics": metrics,
        "failed_audits": failed[:max_failed],
        "failed_audits_total": len(failed),
        "run_warnings": [shorten(w, 200) for w in report.get("runWarnings") or []],
    }
    lines = [f"lighthouse: {data['url']}"]
    lines.append("puntuaciones: " + (" | ".join(f"{k} {v if v is not None else 'n/d'}" for k, v in scores.items())))
    if metrics:
        lines.append("métricas: " + " | ".join(f"{k} {v}" for k, v in metrics.items()))
    lines.append(f"audits no superados: {len(failed)}")
    for audit in failed[:max_failed]:
        extra = f" ({audit['display']})" if audit.get("display") else ""
        lines.append(f"- {audit['id']}: {audit['title']}{extra}")
    if len(failed) > max_failed:
        lines.append(f"... {len(failed) - max_failed} audits más (usa --max-failed o --format raw)")
    for warning in as_list(data["run_warnings"]):
        lines.append(f"aviso: {warning}")
    return data, "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        url = validate_url(args.url)
        categories = parse_categories(args.categories)
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args, url, categories)
        if args.dry_run:
            print_dry_run(cmd)
            return 0
        proc = run_tool(cmd, timeout=args.timeout, env=child_env())
        try:
            report = parse_json_output(proc.stdout)
        except ValueError:
            report = None
        if isinstance(report, dict) and isinstance(report.get("runtimeError"), dict):
            err = report["runtimeError"]
            if err.get("code") and err.get("code") != "NO_ERROR":
                return fail(PROG, f"Lighthouse: {err.get('code')}: {shorten(err.get('message'), 300)}", EXIT_TOOL_ERROR)
        if proc.returncode != 0:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"lighthouse salió con código {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if not isinstance(report, dict) or "categories" not in report:
            return fail(PROG, "salida de lighthouse no reconocida como informe JSON", EXIT_TOOL_ERROR)
        if args.format == "raw":
            text = json.dumps(report, ensure_ascii=False, indent=2)
        else:
            data, compact = summarize(report, args.max_failed)
            text = render(data, compact, args.format)
        emit(text, args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"error de E/S: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
