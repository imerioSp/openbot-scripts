#!/usr/bin/env python3
"""Audit d'accessibilité WCAG d'une ou plusieurs pages avec l'outil externe `axe` (@axe-core/cli).

Exécute `axe <URL...> --stdout` (JSON sur stdout) avec les tags WCAG choisis et affiche un récapitulatif
compact : violations par impact, règle, nombre d'éléments et premier sélecteur.

Code de sortie : 0 ok (même avec des violations, sauf `--fail-on-violations`) ; 1 erreur de l'outil,
page non chargée ou violations avec `--fail-on-violations` ; 2 arguments, URL ou binaire non
valides ; 124 timeout.

Exemples :
  python3 qa/axe_audit.py https://example.com
  python3 qa/axe_audit.py https://example.com --tags wcag2aa,wcag22aa --format json
  python3 qa/axe_audit.py https://example.com --fail-on-violations
"""

from __future__ import annotations

import argparse
import json
import os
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
    child_env,
    configure_stdio,
    emit,
    fail,
    non_negative_int,
    parse_json_output,
    positive_float,
    positive_int,
    print_dry_run,
    render,
    resolve_binary,
    run_tool,
    shorten,
    tail_lines,
    validate_url,
)

PROG = "axe_audit.py"
TOOL = "axe"
DEFAULT_TAGS = "wcag2a,wcag2aa,wcag21a,wcag21aa,wcag22aa"
IMPACTS = ("critical", "serious", "moderate", "minor")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Audit WCAG avec axe-core, avec un récapitulatif compact pour les bots.",
        epilog="Code de sortie : 0 ok, 1 erreur d'outil ou violations avec --fail-on-violations, "
        "2 entrées/binaire non valides, 124 timeout.",
    )
    p.add_argument("urls", nargs="+", metavar="URL", help="une ou plusieurs pages à analyser (http:// ou https://)")
    p.add_argument(
        "--tags", default=DEFAULT_TAGS, help=f"tags des règles, séparés par des virgules (défaut {DEFAULT_TAGS})"
    )
    p.add_argument("--rules", help="ID de règles spécifiques, séparés par des virgules (remplace --tags)")
    p.add_argument("--disable-rules", help="ID de règles à désactiver, séparés par des virgules")
    p.add_argument("--include", help="sélecteur CSS des éléments inclus")
    p.add_argument("--exclude", help="sélecteur CSS des éléments exclus")
    p.add_argument("--load-delay", type=non_negative_int, help="attente après le chargement en ms")
    p.add_argument(
        "--axe-timeout", type=positive_int, default=90, help="temps maximal d'axe par page en secondes (défaut 90)"
    )
    p.add_argument("--chrome-options", help="options pour Chrome headless (ex. --chrome-options=no-sandbox)")
    p.add_argument("--chromedriver-path", help="chemin du chromedriver à utiliser")
    p.add_argument("--chrome-path", help="chemin de Chrome/Chromium à utiliser")
    p.add_argument("--max-violations", type=non_negative_int, default=20, help="violations affichées par page")
    p.add_argument("--fail-on-violations", action="store_true", help="exit 1 s'il y a des violations")
    p.add_argument("--format", choices=["text", "json", "raw"], default="text", help="format de sortie (défaut text)")
    p.add_argument("--output", "-o", help="fichier de sortie (défaut stdout)")
    p.add_argument("--timeout", type=positive_float, default=180, help="timeout global en secondes (défaut 180)")
    p.add_argument("--bin", help="chemin (ou nom) de l'exécutable axe")
    p.add_argument("--dry-run", action="store_true", help="affiche la commande résolue sans l'exécuter")
    return p


def discover_chrome() -> str | None:
    """Trouver un Chrome/Chromium local quand axe ne trouve pas celui du système.

    Ordre : variable d'environnement ``AXE_CHROME_PATH``, puis les navigateurs dans les
    caches standard ``$OPENBOT_SHARED_DIR/tools/chrome`` et ``~/.cache`` (puppeteer,
    ms-playwright). Retourne le premier trouvé ; sinon le wrapper laisse axe utiliser le
    Chrome du système (et il échouera avec un message clair dans les conteneurs sans
    navigateur).
    """
    override = os.environ.get("AXE_CHROME_PATH")
    if override:
        path = Path(override).expanduser()
        if path.is_file():
            return str(path)
    shared = os.environ.get("OPENBOT_SHARED_DIR") or str(Path("/data/OpenBot/Shared"))
    roots = [
        Path(shared) / "tools" / "chrome",
        Path.home() / ".cache",
    ]
    for root in roots:
        if not root.is_dir():
            continue
        patterns = [
            "chrome/linux-*/chrome-linux*/chrome",
            "puppeteer/chrome/linux-*/chrome-linux*/chrome",
            "ms-playwright/chromium-*/chrome-linux*/chrome",
        ]
        for pattern in patterns:
            for chrome in sorted(root.glob(pattern)):
                if chrome.is_file():
                    return str(chrome)
    return None


def _chrome_is_container_safe() -> bool:
    """True dans les conteneurs Linux sans Chrome/Chromium système dans le PATH (--no-sandbox requis)."""
    return os.name == "posix" and shutil.which("google-chrome") is None and shutil.which("chromium") is None


def build_command(binary: str, args: argparse.Namespace, urls: list[str]) -> list[str]:
    cmd = [binary, *urls, "--stdout", f"--timeout={args.axe_timeout}"]
    if args.rules:
        cmd += ["--rules", args.rules]
    elif args.tags.strip():
        cmd += ["--tags", args.tags]
    if args.disable_rules:
        cmd += ["--disable", args.disable_rules]
    if args.include:
        cmd += ["--include", args.include]
    if args.exclude:
        cmd += ["--exclude", args.exclude]
    if args.load_delay is not None:
        cmd += ["--load-delay", str(args.load_delay)]
    if args.chrome_options:
        cmd += ["--chrome-options", args.chrome_options]
    if args.chromedriver_path:
        cmd += ["--chromedriver-path", args.chromedriver_path]
    if args.chrome_path:
        cmd += ["--chrome-path", args.chrome_path]
    return cmd


def summarize_page(result: dict[str, Any], requested: str | None, max_violations: int) -> dict[str, Any]:
    violations = [v for v in result.get("violations") or [] if isinstance(v, dict)]
    order = {name: i for i, name in enumerate(IMPACTS)}
    violations.sort(key=lambda v: order.get(str(v.get("impact")), 9))
    by_impact = {name: 0 for name in IMPACTS}
    for v in violations:
        impact = str(v.get("impact"))
        by_impact[impact] = by_impact.get(impact, 0) + 1
    shown = []
    for v in violations[:max_violations]:
        nodes = [n for n in v.get("nodes") or [] if isinstance(n, dict)]
        targets = []
        for node in nodes[:3]:
            target = node.get("target")
            if isinstance(target, list):
                targets.append(" ".join(str(t) for t in target))
            elif target:
                targets.append(str(target))
        shown.append(
            {
                "id": v.get("id"),
                "impact": v.get("impact"),
                "help": shorten(v.get("help"), 140),
                "wcag": [t for t in v.get("tags") or [] if str(t).startswith("wcag")],
                "nodes": len(nodes),
                "targets": targets,
                "help_url": v.get("helpUrl"),
            }
        )
    url = result.get("url")
    return {
        "url": url,
        "requested_url": requested,
        "load_error": isinstance(url, str) and url.startswith("chrome-error://"),
        "engine": (result.get("testEngine") or {}).get("version")
        if isinstance(result.get("testEngine"), dict)
        else None,
        "violations_total": len(violations),
        "violations_by_impact": by_impact,
        "passes": len(result.get("passes") or []),
        "incomplete": len(result.get("incomplete") or []),
        "violations": shown,
        "violations_omitted": max(0, len(violations) - len(shown)),
    }


def format_text(pages: list[dict[str, Any]]) -> str:
    lines: list[str] = []
    for page in pages:
        label = page["requested_url"] or page["url"]
        if page["load_error"]:
            lines.append(f"axe: {label} : page non chargée ({page['url']})")
            continue
        impacts = "  ".join(f"{k} {v}" for k, v in page["violations_by_impact"].items())
        lines.append(f"axe: {label}")
        lines.append(
            f"violations : {page['violations_total']} ({impacts}) | règles réussies : {page['passes']}"
            f" | à vérifier : {page['incomplete']}"
        )
        for v in page["violations"]:
            wcag = f" [{','.join(v['wcag'])}]" if v["wcag"] else ""
            target = f" ex. {shorten(v['targets'][0], 100)}" if v["targets"] else ""
            lines.append(f"- {v['impact']} {v['id']}{wcag} : {v['help']} ({v['nodes']} éléments){target}")
        if page["violations_omitted"]:
            lines.append(
                f"... {page['violations_omitted']} autres violations (utilisez --max-violations ou --format raw)"
            )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        urls = [validate_url(u) for u in args.urls]
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args, urls)
        env = child_env()
        # Dans les conteneurs sans Chrome système, axe trouve un navigateur dans les caches
        # locales (tools/chrome partagé, puppeteer, ms-playwright) et tourne en headless
        # sans sandbox.
        if not args.chrome_path:
            chrome = discover_chrome()
            if chrome:
                cmd += ["--chrome-path", chrome]
                env.setdefault("CHROME_TEST_PATH", chrome)
        if not args.chrome_options and _chrome_is_container_safe():
            cmd.append("--chrome-options=--headless=new,--no-sandbox,--disable-dev-shm-usage,--disable-gpu")
        if args.dry_run:
            print_dry_run(cmd)
            return 0
        proc = run_tool(cmd, timeout=args.timeout, env=env)
        if proc.returncode != 0:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"axe a rendu le code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        try:
            raw = parse_json_output(proc.stdout)
        except ValueError:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"axe n'a pas produit un JSON valide\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        results = raw if isinstance(raw, list) else [raw]
        results = [r for r in results if isinstance(r, dict)]
        if not results:
            return fail(PROG, "axe n'a retourné aucun résultat", EXIT_TOOL_ERROR)
        pages = [
            summarize_page(r, urls[i] if i < len(urls) else None, args.max_violations) for i, r in enumerate(results)
        ]
        if args.format == "raw":
            text = json.dumps(raw, ensure_ascii=False, indent=2)
        else:
            data: Any = {"tool": TOOL, "tags": args.rules or args.tags, "pages": pages}
            text = render(data, format_text(pages), args.format)
        emit(text, args.output)
        if any(p["load_error"] for p in pages):
            return fail(PROG, "au moins une page n'a pas été chargée par Chrome", EXIT_TOOL_ERROR)
        if args.fail_on_violations and any(p["violations_total"] for p in pages):
            return EXIT_TOOL_ERROR
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erreur d'E/S : {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
