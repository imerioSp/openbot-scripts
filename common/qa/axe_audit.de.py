#!/usr/bin/env python3
"""WCAG-Barrierefreiheits-Audit einer oder mehrerer Seiten mit dem externen Tool `axe` (@axe-core/cli).

Führt `axe <URL...> --stdout` aus (JSON auf stdout) mit den gewählten WCAG-Tags und gibt eine kompakte
Zusammenfassung aus: Verstöße nach Impact, Regel, Elementzahl und erstem Selektor.

Exit-Code: 0 ok (auch mit Verstößen, außer bei `--fail-on-violations`); 1 Tool-Fehler,
Seite nicht geladen oder Verstöße bei `--fail-on-violations`; 2 ungültige Argumente, URL oder
Binary; 124 Timeout.

Beispiele:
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
        description="WCAG-Audit mit axe-core, mit kompakter Zusammenfassung für Bots.",
        epilog="Exit-Code: 0 ok, 1 Tool-Fehler oder Verstöße bei --fail-on-violations, "
        "2 ungültige Eingabe/Binary, 124 Timeout.",
    )
    p.add_argument(
        "urls", nargs="+", metavar="URL", help="eine oder mehrere zu analysierende Seiten (http:// oder https://)"
    )
    p.add_argument("--tags", default=DEFAULT_TAGS, help=f"Regel-Tags, kommagetrennt (Standard {DEFAULT_TAGS})")
    p.add_argument("--rules", help="IDs spezifischer Regeln, kommagetrennt (ersetzt --tags)")
    p.add_argument("--disable-rules", help="IDs zu deaktivierender Regeln, kommagetrennt")
    p.add_argument("--include", help="CSS-Selektor der eingeschlossenen Elemente")
    p.add_argument("--exclude", help="CSS-Selektor der ausgeschlossenen Elemente")
    p.add_argument("--load-delay", type=non_negative_int, help="Wartezeit nach dem Laden in ms")
    p.add_argument(
        "--axe-timeout", type=positive_int, default=90, help="maximale axe-Zeit pro Seite in Sekunden (Standard 90)"
    )
    p.add_argument("--chrome-options", help="Optionen für headless Chrome (z. B. --chrome-options=no-sandbox)")
    p.add_argument("--chromedriver-path", help="Pfad des zu verwendenden chromedriver")
    p.add_argument("--chrome-path", help="Pfad des zu verwendenden Chrome/Chromium")
    p.add_argument("--max-violations", type=non_negative_int, default=20, help="pro Seite angezeigte Verstöße")
    p.add_argument("--fail-on-violations", action="store_true", help="Exit 1, wenn Verstöße vorhanden sind")
    p.add_argument("--format", choices=["text", "json", "raw"], default="text", help="Ausgabeformat (Standard text)")
    p.add_argument("--output", "-o", help="Ausgabedatei (Standard stdout)")
    p.add_argument("--timeout", type=positive_float, default=180, help="Gesamt-Timeout in Sekunden (Standard 180)")
    p.add_argument("--bin", help="Pfad (oder Name) der axe-Executable")
    p.add_argument("--dry-run", action="store_true", help="druckt den aufgelösten Befehl, ohne ihn auszuführen")
    return p


def discover_chrome() -> str | None:
    """Ein lokales Chrome/Chromium finden, wenn axe das Systemprogramm nicht findet.

    Reihenfolge: Umgebungsvariable ``AXE_CHROME_PATH``, dann Browser in den Standard-Caches
    ``$OPENBOT_SHARED_DIR/tools/chrome`` und ``~/.cache`` (puppeteer, ms-playwright).
    Gibt den ersten Treffer zurück; ohne Treffer lässt der Wrapper axe das System-Chrome
    benutzen (und es scheitert mit klarer Meldung in Containern ohne Browser).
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
    """True in Linux-Containern ohne System-Chrome/Chromium im PATH (--no-sandbox nötig)."""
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
            lines.append(f"axe: {label}: Seite nicht geladen ({page['url']})")
            continue
        impacts = "  ".join(f"{k} {v}" for k, v in page["violations_by_impact"].items())
        lines.append(f"axe: {label}")
        lines.append(
            f"Verstöße: {page['violations_total']} ({impacts}) | bestandene Regeln: {page['passes']}"
            f" | zu prüfen: {page['incomplete']}"
        )
        for v in page["violations"]:
            wcag = f" [{','.join(v['wcag'])}]" if v["wcag"] else ""
            target = f" z. B. {shorten(v['targets'][0], 100)}" if v["targets"] else ""
            lines.append(f"- {v['impact']} {v['id']}{wcag}: {v['help']} ({v['nodes']} Elemente){target}")
        if page["violations_omitted"]:
            lines.append(
                f"... weitere {page['violations_omitted']} Verstöße (--max-violations oder --format raw verwenden)"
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
        # In Containern ohne System-Chrome findet axe einen Browser in den lokalen Caches
        # (gemeinsames tools/chrome, puppeteer, ms-playwright) und läuft headless
        # ohne Sandbox.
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
            return fail(PROG, f"axe beendete sich mit Code {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        try:
            raw = parse_json_output(proc.stdout)
        except ValueError:
            detail = tail_lines(proc.stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"axe hat kein gültiges JSON erzeugt\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        results = raw if isinstance(raw, list) else [raw]
        results = [r for r in results if isinstance(r, dict)]
        if not results:
            return fail(PROG, "axe hat keine Ergebnisse zurückgegeben", EXIT_TOOL_ERROR)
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
            return fail(PROG, "mindestens eine Seite wurde von Chrome nicht geladen", EXIT_TOOL_ERROR)
        if args.fail_on_violations and any(p["violations_total"] for p in pages):
            return EXIT_TOOL_ERROR
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"E/A-Fehler: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
