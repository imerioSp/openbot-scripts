#!/usr/bin/env python3
"""Sucht eine öffentliche Bibliothek auf Context7 und lädt deren aktuelle Dokumentation.

Nutzt die öffentliche Context7-API (https://context7.com) ohne Schlüssel; wenn die
Umgebungsvariable CONTEXT7_API_KEY gesetzt ist, wird sie als Bearer gesendet (höhere
Limits). Der Schlüssel wird niemals ausgegeben.

NUR für ÖFFENTLICHE Bibliotheken, Frameworks und Dokumentation verwenden: Die Anfrage
(Bibliotheksname und Thema) wird an einen externen Dienst gesendet.

Ablauf: `--library` wird über /api/v2/libs/search gesucht und das erste Ergebnis
ausgewählt (oder es wird direkt eine Context7-ID wie `/colinhacks/zod` über
`--library-id` übergeben); danach wird der Kontext von /api/v2/context mit `--topic`
und `--tokens` geladen.

Nur Python-Standardbibliothek.

Exit-Code: 0 ok; 1 Netzwerk-/API-Fehler oder Bibliothek nicht gefunden; 2 ungültige
Argumente.

Beispiele:
  python3 docs/context7_docs.py --library zod --topic schema
  python3 docs/context7_docs.py --library-id /vercel/next.js --topic generateMetadata --tokens 3000
  python3 docs/context7_docs.py --library pydantic --json
  python3 docs/context7_docs.py --library react --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "https://context7.com/api/v2"
PROG = "context7_docs.py"
USER_AGENT = "openbot-scripts/context7_docs"


class Context7Error(Exception):
    def __init__(self, message: str, code: int = 1) -> None:
        super().__init__(message)
        self.code = code


def positive_int(value: str) -> int:
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Ganzzahl erwartet: {value}") from None
    if n <= 0:
        raise argparse.ArgumentTypeError("muss größer als null sein")
    return n


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Sucht eine öffentliche Bibliothek auf Context7 und lädt deren aktuelle Dokumentation.",
        epilog="Nur öffentliche Bibliotheken: Name und Thema werden an Context7 gesendet. Exit-Code: 0 ok, 1 API-Fehler, 2 Argumente.",
    )
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--library", "-l", help="Name der zu suchenden Bibliothek (z. B. zod, next.js)")
    src.add_argument("--library-id", help="bereits bekannte Context7-ID (z. B. /colinhacks/zod)")
    p.add_argument("--topic", "-t", default="", help="Thema, auf das die Dokumentation fokussiert werden soll")
    p.add_argument("--tokens", type=positive_int, help="angegebene Anzahl an Dokumentations-Tokens")
    p.add_argument("--search-only", action="store_true", help="nur die Bibliothek-Suchergebnisse anzeigen")
    p.add_argument("--json", action="store_true", help="JSON-Ausgabe (gewählte ID, Suchergebnisse, Dokumentation)")
    p.add_argument("--output", "-o", help="Ausgabedatei (Standard: stdout)")
    p.add_argument("--timeout", type=float, default=30, help="HTTP-Timeout in Sekunden (Standard 30)")
    p.add_argument("--base-url", default=BASE_URL, help=argparse.SUPPRESS)
    p.add_argument(
        "--dry-run", action="store_true", help="die URLs anzeigen, die aufgerufen würden, ohne sie aufzurufen"
    )
    return p


def build_url(base: str, path: str, params: dict[str, str | int | None]) -> str:
    clean = {k: str(v) for k, v in params.items() if v not in (None, "")}
    return f"{base.rstrip('/')}{path}?{urllib.parse.urlencode(clean)}"


def search_url(base: str, library: str, topic: str) -> str:
    return build_url(base, "/libs/search", {"libraryName": library, "query": topic or library})


def context_url(base: str, library_id: str, topic: str, tokens: int | None) -> str:
    return build_url(base, "/context", {"libraryId": library_id, "query": topic or "overview", "tokens": tokens})


def http_get(url: str, timeout: float) -> str:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json, text/plain"}
    key = os.environ.get("CONTEXT7_API_KEY", "").strip()
    if key:
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        hint = (
            " (Anfragelimit erreicht: später erneut versuchen oder CONTEXT7_API_KEY setzen)" if exc.code == 429 else ""
        )
        raise Context7Error(f"HTTP {exc.code}{hint} von Context7") from None
    except urllib.error.URLError as exc:
        raise Context7Error(f"Netzwerkfehler: {exc.reason}") from None
    except TimeoutError:
        raise Context7Error(f"Timeout nach {timeout:g} s") from None


def parse_results(raw: str) -> list[dict]:
    try:
        data = json.loads(raw)
    except ValueError:
        raise Context7Error("keine JSON-Antwort der Suche von Context7") from None
    results = data.get("results") if isinstance(data, dict) else data
    if not isinstance(results, list):
        raise Context7Error("unerwartetes Suchformat von Context7")
    return [r for r in results if isinstance(r, dict) and r.get("id")]


def write_output(text: str, output: str | None) -> None:
    if not text.endswith("\n"):
        text += "\n"
    if output:
        Path(output).expanduser().write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.library is not None and not args.library.strip():
            raise Context7Error("--library ist leer", 2)
        if args.search_only and args.library_id:
            raise Context7Error("--search-only erfordert --library", 2)
        if args.dry_run:
            plan: dict = {"library_id": args.library_id}
            if args.library:
                plan["search_url"] = search_url(args.base_url, args.library, args.topic)
            if args.library_id and not args.search_only:
                plan["context_url"] = context_url(args.base_url, args.library_id, args.topic, args.tokens)
            elif args.library and not args.search_only:
                plan["context_url"] = "(nach der Suche, mit der ID des ersten Ergebnisses)"
            plan["api_key_present"] = bool(os.environ.get("CONTEXT7_API_KEY", "").strip())
            write_output(json.dumps(plan, ensure_ascii=False, indent=2), None)
            return 0

        results: list[dict] = []
        library_id = args.library_id
        if args.library:
            results = parse_results(http_get(search_url(args.base_url, args.library.strip(), args.topic), args.timeout))
            if not results:
                raise Context7Error(f"keine Bibliothek gefunden für {args.library!r}")
            library_id = library_id or str(results[0]["id"])
        assert library_id is not None

        if args.search_only:
            if args.json:
                text = json.dumps(results, ensure_ascii=False, indent=2)
            else:
                text = "\n".join(f"{r['id']}\t{r.get('title', '')}\t{r.get('description', '')[:120]}" for r in results)
            write_output(text, args.output)
            return 0

        docs = http_get(context_url(args.base_url, library_id, args.topic, args.tokens), args.timeout)
        if not docs.strip():
            raise Context7Error(f"leere Dokumentation für {library_id}")
        if args.json:
            summary = [{k: r.get(k) for k in ("id", "title", "stars", "trustScore")} for r in results]
            text = json.dumps(
                {"library_id": library_id, "topic": args.topic or None, "search_results": summary, "docs": docs},
                ensure_ascii=False,
                indent=2,
            )
        else:
            text = docs
        write_output(text, args.output)
        return 0
    except Context7Error as exc:
        print(f"{PROG}: Fehler: {exc}", file=sys.stderr)
        return exc.code
    except OSError as exc:
        print(f"{PROG}: Fehler: {exc.strerror or exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
