#!/usr/bin/env python3
"""Crawl et analyse d'un site avec l'outil externe `siteone-crawler`.

Exécute le crawler dans un dossier temporaire (supprimé à la fin) en demandant uniquement le
rapport JSON (`--output-json-file` ; rapports HTML et TXT désactivés) et affiche un résumé
compact : scores de qualité, statistiques, problèmes CRITICAL/WARNING et URL 404.

Code de sortie : 0 ok ; 1 erreur de l'outil ou rapport illisible ; 2 arguments, URL ou binaire
invalides ; 124 timeout. Le code de l'outil est indiqué dans le message d'erreur.

Exemples :
  python3 seo/siteone_crawler.py https://example.com --max-urls 50
  python3 seo/siteone_crawler.py https://example.com --single-page --format json
  python3 seo/siteone_crawler.py https://example.com --dry-run
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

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
    as_dict,
    as_list,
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

PROG = "siteone_crawler.py"
TOOL = "siteone-crawler"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Crawl d'un site avec siteone-crawler et résumé compact pour les bots.",
        epilog="Code de sortie : 0 ok, 1 erreur d'outil, 2 entrée/binaire invalide, 124 timeout.",
    )
    p.add_argument("url", help="URL initiale (http:// ou https://)")
    p.add_argument("--max-urls", type=positive_int, default=100, help="URL maximales visitées (défaut 100)")
    p.add_argument("--max-depth", type=non_negative_int, help="profondeur maximale (0 = aucune limite)")
    p.add_argument("--single-page", action="store_true", help="n'analyse que la page indiquée")
    p.add_argument("--workers", type=positive_int, default=2, help="requêtes simultanées maximales (défaut 2)")
    p.add_argument(
        "--max-reqs-per-sec", type=positive_float, default=5, help="requêtes maximales par seconde (défaut 5)"
    )
    p.add_argument(
        "--request-timeout", type=positive_int, default=10, help="timeout par requête en secondes (défaut 10)"
    )
    p.add_argument("--device", choices=["desktop", "tablet", "mobile"], help="user agent de l'appareil")
    p.add_argument("--ignore", action="append", default=[], metavar="REGEX", help="ignore les URL (répétable)")
    p.add_argument("--max-findings", type=non_negative_int, default=15, help="problèmes affichés (défaut 15)")
    p.add_argument("--format", choices=["text", "json", "raw"], default="text", help="format de sortie (défaut text)")
    p.add_argument("--output", "-o", help="fichier de sortie (défaut stdout)")
    p.add_argument("--save-report", help="sauvegarde aussi le rapport JSON complet du crawler dans ce fichier")
    p.add_argument("--timeout", type=positive_float, default=600, help="timeout global en secondes (défaut 600)")
    p.add_argument("--bin", help="chemin (ou nom) de l'exécutable siteone-crawler")
    p.add_argument("--dry-run", action="store_true", help="affiche la commande résolue sans l'exécuter")
    return p


def build_command(binary: str, args: argparse.Namespace, url: str, report: Path) -> list[str]:
    cmd = [
        binary,
        f"--url={url}",
        f"--output-json-file={report}",
        "--output-html-report=",
        "--output-text-file=",
        "--hide-progress-bar",
        "--no-color",
        f"--max-visited-urls={args.max_urls}",
        f"--workers={args.workers}",
        f"--max-reqs-per-sec={args.max_reqs_per_sec:g}",
        f"--timeout={args.request_timeout}",
    ]
    if args.max_depth is not None:
        cmd.append(f"--max-depth={args.max_depth}")
    if args.single_page:
        cmd.append("--single-page")
    if args.device:
        cmd.append(f"--device={args.device}")
    for pattern in args.ignore:
        cmd.append(f"--ignore-regex={pattern}")
    return cmd


def _rows_404(report: dict[str, Any]) -> list[str]:
    tables = as_dict(report.get("tables"))
    table = as_dict(tables.get("404"))
    rows = as_list(table.get("rows"))
    urls: list[str] = []
    for row in rows:
        if isinstance(row, dict):
            value = row.get("url") or row.get("URL")
            if value:
                urls.append(str(value))
    return urls


def summarize(report: dict[str, Any], max_findings: int) -> tuple[dict[str, Any], str]:
    quality = as_dict(report.get("qualityScores"))
    categories = [c for c in quality.get("categories") or [] if isinstance(c, dict)]
    scores = {str(c.get("code") or c.get("name")): c.get("score") for c in categories}
    overall_raw = quality.get("overall")
    overall = overall_raw.get("score") if isinstance(overall_raw, dict) else overall_raw
    if overall is None and categories:
        weights = [float(c.get("weight") or 0) for c in categories]
        if sum(weights) > 0:
            overall = round(
                sum(float(c.get("score") or 0) * w for c, w in zip(categories, weights, strict=True)) / sum(weights), 1
            )
    stats = as_dict(report.get("stats"))
    summary = as_dict(report.get("summary"))
    items = [i for i in summary.get("items") or [] if isinstance(i, dict)]
    counts: dict[str, int] = {}
    for item in items:
        status = str(item.get("status", "?"))
        counts[status] = counts.get(status, 0) + 1
    priority = {"CRITICAL": 0, "WARNING": 1, "NOTICE": 2, "INFO": 3, "OK": 4}
    issues = sorted(
        (i for i in items if str(i.get("status")) in ("CRITICAL", "WARNING")),
        key=lambda i: priority.get(str(i.get("status")), 9),
    )
    shown = [
        {"status": i.get("status"), "code": i.get("aplCode"), "text": shorten(i.get("text"), 200)}
        for i in issues[:max_findings]
    ]
    not_found = _rows_404(report)
    data = {
        "tool": TOOL,
        "overall_score": overall,
        "scores": scores,
        "stats": {
            "urls": stats.get("totalUrls"),
            "by_status": stats.get("countByStatus"),
            "seconds": stats.get("totalExecutionTime"),
        },
        "summary_count": counts,
        "issues": shown,
        "issues_omitted": max(0, len(issues) - len(shown)),
        "not_found": not_found[:max_findings],
    }
    score_text = " | ".join(f"{k} {v}" for k, v in scores.items())
    lines = [
        f"siteone-crawler : score global {overall if overall is not None else 'n/d'}/10",
        f"scores : {score_text}" if score_text else "scores : n/d",
        (
            f"URL : {stats.get('totalUrls')} | par statut : {json.dumps(stats.get('countByStatus') or {}, ensure_ascii=False)}"
            f" | durée : {stats.get('totalExecutionTime')} s"
        ),
        "résumé : " + ("  ".join(f"{k} {v}" for k, v in sorted(counts.items())) or "aucun élément"),
    ]
    for item in shown:
        lines.append(f"- {item['status']} [{item['code']}] {item['text']}")
    if data["issues_omitted"]:
        lines.append(f"... {data['issues_omitted']} autres problèmes (utilise --max-findings ou --format raw)")
    if not_found:
        lines.append("404 : " + ", ".join(shorten(u, 120) for u in not_found[:max_findings]))
    return data, "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        url = validate_url(args.url)
        binary = resolve_binary(TOOL, args.bin)
        with temp_dir("siteone-") as tmp:
            report_path = tmp / "report.json"
            cmd = build_command(binary, args, url, report_path)
            if args.dry_run:
                print_dry_run(cmd, cwd="<dossier temporaire>")
                return 0
            proc = run_tool(cmd, timeout=args.timeout, cwd=tmp, env=child_env())
            if proc.returncode != 0:
                detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
                return fail(
                    PROG, f"siteone-crawler a quitté avec le code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR
                )
            if not report_path.is_file():
                detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
                return fail(
                    PROG, f"siteone-crawler n'a pas produit le rapport JSON\n{detail}".rstrip(), EXIT_TOOL_ERROR
                )
            try:
                report = json.loads(report_path.read_text(encoding="utf-8", errors="replace"))
            except (OSError, ValueError) as exc:
                return fail(PROG, f"rapport JSON de siteone-crawler illisible : {exc}", EXIT_TOOL_ERROR)
            if not isinstance(report, dict):
                return fail(PROG, "rapport JSON de siteone-crawler dans un format inattendu", EXIT_TOOL_ERROR)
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
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erreur d'E/S : {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
