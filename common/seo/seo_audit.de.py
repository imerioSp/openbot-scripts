#!/usr/bin/env python3
"""Technischer SEO- + GEO-Audit einer Website mit dem externen Tool `seo-audit` (seo-audit.mjs).

Führt `seo-audit --url <URL> --json <temporäre Datei>` aus und gibt eine kompakte Zusammenfassung
aus (SEO/GEO-Scores, Findings pro Schweregrad, wichtigste Findings). Der vollständige JSON-Report
kann mit `--save-report` gespeichert werden.

Exit-Code: 0 ok; 1 Tool-Fehler, Report fehlt/nicht lesbar, oder (nur mit
`--strict`) Findings auf dem `--fail-on`-Level; 2 ungültige Argumente, URL oder Binary;
124 Timeout. Ohne `--strict` lassen P1-Findings das Wrapper-Script nicht fehlschlagen.

Beispiele:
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
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.de.py"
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
        description="SEO/GEO-Audit einer Website mit seo-audit, mit kompakter Zusammenfassung für Bots.",
        epilog="Exit-Code: 0 ok, 1 Tool-Fehler (oder Findings mit --strict), 2 ungültige Eingabe/Binary, 124 Timeout.",
    )
    p.add_argument("url", help="URL der zu analysierenden Website (http:// oder https://)")
    p.add_argument(
        "--max-pages", type=positive_int, default=20, help="maximale Anzahl herunterzuladender Seiten (Standard 20)"
    )
    p.add_argument("--concurrency", type=positive_int, default=2, help="parallele Anfragen (Standard 2)")
    p.add_argument(
        "--delay-ms", type=non_negative_int, default=250, help="minimale Pause zwischen Anfragen in ms (Standard 250)"
    )
    p.add_argument(
        "--request-timeout", type=positive_float, default=20, help="Timeout pro Anfrage in Sekunden (Standard 20)"
    )
    p.add_argument("--links", type=non_negative_int, help="zu prüfende interne Links (0 = keine; Tool-Standard 50)")
    p.add_argument("--no-field-data", action="store_true", help="echte Core Web Vitals überspringen (CrUX/PageSpeed)")
    p.add_argument("--no-live-bots", action="store_true", help="Startseite nicht mit Crawler-User-Agents anfragen")
    p.add_argument(
        "--fail-on",
        choices=["P1", "P2", "never"],
        default="never",
        help="an seo-audit --fail-on übergebener Level (Standard never)",
    )
    p.add_argument("--strict", action="store_true", help="gibt 1 zurück, wenn seo-audit wegen --fail-on mit 1 endet")
    p.add_argument("--max-findings", type=non_negative_int, default=15, help="angezeigte Findings (Standard 15)")
    p.add_argument("--format", choices=["text", "json", "raw"], default="text", help="Ausgabeformat (Standard text)")
    p.add_argument("--output", "-o", help="Ausgabedatei (Standard stdout)")
    p.add_argument("--save-report", help="zusätzlich den vollständigen seo-audit-JSON-Report in dieser Datei speichern")
    p.add_argument("--timeout", type=positive_float, default=300, help="Gesamt-Timeout in Sekunden (Standard 300)")
    p.add_argument("--bin", help="Pfad (oder Name) der seo-audit-Executable")
    p.add_argument("--dry-run", action="store_true", help="den aufgelösten Befehl ohne Ausführung ausgeben")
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
            f"SEO {data['seo_score']}/100 | GEO {data['geo_score']}/100 | Seiten {data['pages_fetched']}"
            f" | sitemap {data['sitemap_urls']}"
        ),
        "findings: " + "  ".join(f"{s} {counts.get(s, 0)}" for s in SEVERITIES),
    ]
    for f in shown:
        lines.append(f"- {f['severity']} [{f['category']}] {f['where']}: {f['message']}")
    if data["findings_omitted"]:
        lines.append(f"... weitere {data['findings_omitted']} Findings (--max-findings oder --format raw verwenden)")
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
                return fail(PROG, f"seo-audit beendete mit Code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
            if not report_path.is_file():
                detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
                return fail(PROG, f"seo-audit hat keinen JSON-Report erzeugt\n{detail}".rstrip(), EXIT_TOOL_ERROR)
            try:
                report = json.loads(report_path.read_text(encoding="utf-8", errors="replace"))
            except (OSError, ValueError) as exc:
                return fail(PROG, f"unlesbarer seo-audit-JSON-Report: {exc}", EXIT_TOOL_ERROR)
            if not isinstance(report, dict):
                return fail(PROG, "seo-audit-JSON-Report in unerwartetem Format", EXIT_TOOL_ERROR)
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
        return fail(PROG, f"E/A-Fehler: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
