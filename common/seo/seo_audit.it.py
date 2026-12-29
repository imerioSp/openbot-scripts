#!/usr/bin/env python3
"""Audit SEO tecnico + GEO di un sito con il tool esterno `seo-audit` (seo-audit.mjs).

Esegue `seo-audit --url <URL> --json <file temporaneo>` e stampa un riepilogo compatto
(punteggi SEO/GEO, conteggio findings per gravita', findings principali). Il report JSON
completo si puo' conservare con `--save-report`.

Exit code: 0 ok; 1 errore del tool, report mancante/illeggibile, oppure (solo con
`--strict`) findings al livello `--fail-on`; 2 argomenti, URL o binario non validi;
124 timeout. Senza `--strict` i findings P1 non fanno fallire il wrapper.

Esempi:
  python3 seo/seo_audit.py https://example.com
  python3 seo/seo_audit.py https://example.com --max-pages 10 --format json --output audit.json
  python3 seo/seo_audit.py https://example.com --dry-run
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from collections import Counter
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.it.py"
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
    child_env,
    configure_stdio,
    emit,
    fail,
    non_negative_int,
    positive_float,
    positive_int,
    print_dry_run,
    render,
    resolve_binary,
    run_tool,
    shorten,
    tail_lines,
    temp_dir,
    validate_url,
)

PROG = "seo_audit.py"
TOOL = "seo-audit"
SEVERITIES = ("P1", "P2", "P3")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Audit SEO/GEO di un sito con seo-audit, con riepilogo compatto per i bot.",
        epilog="Exit code: 0 ok, 1 errore tool (o findings con --strict), 2 input/binario non validi, 124 timeout.",
    )
    p.add_argument("url", help="URL del sito da analizzare (http:// o https://)")
    p.add_argument("--max-pages", type=positive_int, default=20, help="pagine massime da scaricare (default 20)")
    p.add_argument("--concurrency", type=positive_int, default=2, help="richieste parallele (default 2)")
    p.add_argument(
        "--delay-ms", type=non_negative_int, default=250, help="pausa minima tra richieste in ms (default 250)"
    )
    p.add_argument(
        "--request-timeout", type=positive_float, default=20, help="timeout per richiesta in secondi (default 20)"
    )
    p.add_argument(
        "--links", type=non_negative_int, help="link interni da verificare (0 = nessuno; default del tool 50)"
    )
    p.add_argument("--no-field-data", action="store_true", help="salta i Core Web Vitals reali (CrUX/PageSpeed)")
    p.add_argument("--no-live-bots", action="store_true", help="non richiede la home con gli user agent dei crawler")
    p.add_argument(
        "--fail-on",
        choices=["P1", "P2", "never"],
        default="never",
        help="livello passato a seo-audit --fail-on (default never)",
    )
    p.add_argument("--strict", action="store_true", help="restituisce 1 se seo-audit esce con 1 per --fail-on")
    p.add_argument("--max-findings", type=non_negative_int, default=15, help="findings mostrati (default 15)")
    p.add_argument("--format", choices=["text", "json", "raw"], default="text", help="formato output (default text)")
    p.add_argument("--output", "-o", help="file di output (default stdout)")
    p.add_argument("--save-report", help="salva anche il report JSON completo di seo-audit in questo file")
    p.add_argument("--timeout", type=positive_float, default=300, help="timeout complessivo in secondi (default 300)")
    p.add_argument("--bin", help="percorso (o nome) dell'eseguibile seo-audit")
    p.add_argument("--dry-run", action="store_true", help="stampa il comando risolto senza eseguirlo")
    return p


def build_command(binary: str, args: argparse.Namespace, url: str, report: Path) -> list[str]:
    cmd = [
        binary,
        "--url",
        url,
        "--max",
        str(args.max_pages),
        "--concurrency",
        str(args.concurrency),
        "--delay",
        str(args.delay_ms),
        "--timeout",
        str(int(args.request_timeout * 1000)),
        "--fail-on",
        args.fail_on,
        "--json",
        str(report),
        "--quiet",
    ]
    if args.links is not None:
        cmd += ["--links", str(args.links)]
    if args.no_field_data:
        cmd.append("--no-field-data")
    if args.no_live_bots:
        cmd.append("--no-live-bots")
    return cmd


def summarize(report: dict[str, Any], max_findings: int) -> tuple[dict[str, Any], str]:
    findings = [f for f in report.get("findings") or [] if isinstance(f, dict)]
    counts = Counter(str(f.get("severity", "?")) for f in findings)
    order = {s: i for i, s in enumerate(SEVERITIES)}
    findings = sorted(findings, key=lambda f: order.get(str(f.get("severity")), 9))
    score = as_dict(report.get("score"))
    geo = as_dict(report.get("geo"))
    shown = [
        {
            "severity": f.get("severity"),
            "category": f.get("category"),
            "where": f.get("where"),
            "message": shorten(f.get("message"), 220),
        }
        for f in findings[:max_findings]
    ]
    data = {
        "tool": TOOL,
        "origin": report.get("origin"),
        "seo_score": score.get("total"),
        "geo_score": geo.get("total"),
        "pages_fetched": report.get("pagesFetched"),
        "sitemap_urls": report.get("sitemapUrlCount"),
        "findings_count": {s: counts.get(s, 0) for s in SEVERITIES},
        "findings": shown,
        "findings_omitted": max(0, len(findings) - len(shown)),
    }
    lines = [
        f"seo-audit: {data['origin']}",
        (
            f"SEO {data['seo_score']}/100 | GEO {data['geo_score']}/100 | pagine {data['pages_fetched']}"
            f" | sitemap {data['sitemap_urls']}"
        ),
        "findings: " + "  ".join(f"{s} {counts.get(s, 0)}" for s in SEVERITIES),
    ]
    for f in shown:
        lines.append(f"- {f['severity']} [{f['category']}] {f['where']}: {f['message']}")
    if data["findings_omitted"]:
        lines.append(f"... altri {data['findings_omitted']} findings (usa --max-findings o --format raw)")
    return data, "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        url = validate_url(args.url)
        binary = resolve_binary(TOOL, args.bin)
        with temp_dir("seo-audit-") as tmp:
            report_path = tmp / "report.json"
            cmd = build_command(binary, args, url, report_path)
            if args.dry_run:
                print_dry_run(cmd)
                return 0
            proc = run_tool(cmd, timeout=args.timeout, env=child_env())
            gate_failed = proc.returncode == 1 and args.fail_on != "never"
            if proc.returncode != 0 and not gate_failed:
                detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
                return fail(PROG, f"seo-audit uscito con codice {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
            if not report_path.is_file():
                detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
                return fail(PROG, f"seo-audit non ha prodotto il report JSON\n{detail}".rstrip(), EXIT_TOOL_ERROR)
            try:
                report = json.loads(report_path.read_text(encoding="utf-8", errors="replace"))
            except (OSError, ValueError) as exc:
                return fail(PROG, f"report JSON di seo-audit illeggibile: {exc}", EXIT_TOOL_ERROR)
            if not isinstance(report, dict):
                return fail(PROG, "report JSON di seo-audit in formato inatteso", EXIT_TOOL_ERROR)
            if args.save_report:
                dest = Path(args.save_report).expanduser()
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(report_path, dest)
        if args.format == "raw":
            text = json.dumps(report, ensure_ascii=False, indent=2)
        else:
            data, compact = summarize(report, args.max_findings)
            text = render(data, compact, args.format)
        emit(text, args.output)
        return 1 if (gate_failed and args.strict) else 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"errore di I/O: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
