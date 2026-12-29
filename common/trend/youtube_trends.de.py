#!/usr/bin/env python3
"""Trend-Suche auf YouTube mit der offiziellen YouTube Data API v3.

Nutzt die offizielle API, ohne Scraping der Suchseiten:
- search: sucht Videos für eine oder mehrere Abfragen, mit Sortierung, Zeitraum, Region und Sprache;
- suggest: YouTube-Autovervollständigungs-Vorschläge (öffentlicher suggestqueries-Endpoint,
  inoffiziell: nützlich zum Finden von Keywords, kann sich ohne Vorwarnung ändern).

Der API-Schlüssel wird nur aus der Umgebungsvariablen YOUTUBE_API_KEY gelesen (nie aus Argumenten
oder Dateien im Repo). Quota: search.list kostet 100 Einheiten pro Aufruf.

Beispiele:
  python3 trend/youtube_trends.py search "phonk mix" --order viewCount --days 7 --limit 10
  python3 trend/youtube_trends.py search --queries-file query.txt --order date --format csv --output risultati.csv
  python3 trend/youtube_trends.py suggest "traduzione" --language it
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import importlib.util

_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.de.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import csv_safe_mapping, write_output

API_URL = "https://www.googleapis.com/youtube/v3/search"
SUGGEST_URL = "https://suggestqueries.google.com/complete/search"
ORDERS = ["relevance", "date", "viewCount", "rating", "title"]


class TrendError(Exception):
    pass


def api_key() -> str:
    key = os.environ.get("YOUTUBE_API_KEY") or os.environ.get("YT_API_KEY")
    if not key:
        raise TrendError("Umgebungsvariable YOUTUBE_API_KEY ist nicht gesetzt")
    return key


def _get(url: str, params: dict, retries: int = 3) -> requests.Response:
    last = None
    for attempt in range(retries):
        try:
            r = requests.get(url, params=params, timeout=20)
            if r.status_code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
            return r
        except requests.RequestException as exc:
            last = exc
            time.sleep(2 * (attempt + 1))
    raise TrendError(f"Anfrage fehlgeschlagen: {type(last).__name__}")


def search(
    query: str,
    key: str,
    limit: int,
    order: str,
    days: int | None,
    region: str | None,
    language: str | None,
    duration: str | None,
) -> list[dict]:
    params = {
        "part": "snippet",
        "type": "video",
        "q": query,
        "maxResults": min(max(limit, 1), 50),
        "order": order,
        "key": key,
    }
    if days:
        after = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)
        params["publishedAfter"] = after.replace(microsecond=0).isoformat().replace("+00:00", "Z")
    if region:
        params["regionCode"] = region
    if language:
        params["relevanceLanguage"] = language
    if duration:
        params["videoDuration"] = duration
    out: list[dict] = []
    while len(out) < limit:
        r = _get(API_URL, params)
        if r.status_code != 200:
            try:
                msg = r.json().get("error", {}).get("message", "")
            except ValueError:
                msg = ""
            raise TrendError(f"YouTube API HTTP {r.status_code}: {msg}".replace(key, "***"))
        data = r.json()
        for item in data.get("items", []):
            sn = item.get("snippet", {})
            vid = item.get("id", {}).get("videoId")
            out.append(
                {
                    "query": query,
                    "video_id": vid,
                    "title": sn.get("title"),
                    "channel": sn.get("channelTitle"),
                    "channel_id": sn.get("channelId"),
                    "published_at": sn.get("publishedAt"),
                    "url": f"https://www.youtube.com/watch?v={vid}" if vid else None,
                }
            )
        token = data.get("nextPageToken")
        if not token or len(out) >= limit:
            break
        params["pageToken"] = token
        params["maxResults"] = min(limit - len(out), 50)
    return out[:limit]


def suggest(query: str, language: str | None) -> list[str]:
    params = {"client": "firefox", "ds": "yt", "q": query}
    if language:
        params["hl"] = language
    r = _get(SUGGEST_URL, params)
    if r.status_code != 200:
        raise TrendError(f"suggest HTTP {r.status_code}")
    try:
        return list(r.json()[1])
    except (ValueError, IndexError, TypeError):
        return []


def collect_queries(args) -> list[str]:
    queries = list(args.queries)
    if args.queries_file:
        if not os.path.isfile(args.queries_file):
            raise TrendError(f"Abfragedatei nicht gefunden: {args.queries_file}")
        with open(args.queries_file, encoding="utf-8") as f:
            queries += [ln.strip() for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    if not queries:
        raise TrendError("keine Abfrage: gib mindestens eine Abfrage oder --queries-file an")
    return queries


def emit(rows: list[dict], fmt: str, output: str | None) -> None:
    if fmt == "json":
        text = json.dumps(rows, indent=2, ensure_ascii=False)
    elif fmt == "csv":
        buf = io.StringIO()
        fields = list(rows[0].keys()) if rows else ["query"]
        w = csv.DictWriter(buf, fieldnames=fields)
        w.writeheader()
        for row in rows:
            w.writerow(
                csv_safe_mapping(
                    {k: (json.dumps(v, ensure_ascii=False) if isinstance(v, list) else v) for k, v in row.items()}
                )
            )
        text = buf.getvalue()
    else:
        lines = []
        for row in rows:
            if "suggestions" in row:
                lines.append(f"## {row['query']}\n  " + ", ".join(row["suggestions"]))
            else:
                lines.append(
                    f"{row.get('published_at', '')[:10]} | {row.get('title')} | {row.get('channel')} | {row.get('url')}"
                )
        text = "\n".join(lines)
    if output:
        try:
            write_output(text, output)
        except OSError as exc:
            raise TrendError(f"kann {output} nicht schreiben: {exc.strerror or exc}") from exc
        print(f"OK {output}: {len(rows)} Zeilen")
    else:
        print(text)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="YouTube-Trend-Suche: search (offizielle API) und suggest (Keywords).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("search", help="Videos mit YouTube Data API v3 suchen (erfordert YOUTUBE_API_KEY)")
    s.add_argument("queries", nargs="*", help="eine oder mehrere Abfragen")
    s.add_argument("--queries-file", help="Datei mit einer Abfrage pro Zeile")
    s.add_argument("--limit", type=int, default=10, help="Ergebnisse pro Abfrage")
    s.add_argument("--order", choices=ORDERS, default="relevance", help="Sortierung")
    s.add_argument("--days", type=int, help="nur Videos aus den letzten N Tagen")
    s.add_argument("--region", help="ISO-Ländercode (z. B. IT, US, DE)")
    s.add_argument("--language", help="bevorzugte Sprache ISO 639-1 (z. B. it)")
    s.add_argument("--duration", choices=["short", "medium", "long"], help="Dauer: short <4 Min, medium 4-20, long >20")
    g = sub.add_parser("suggest", help="YouTube-Suchvorschläge zum Finden von Keywords")
    g.add_argument("queries", nargs="*", help="eine oder mehrere Abfragen")
    g.add_argument("--queries-file", help="Datei mit einer Abfrage pro Zeile")
    g.add_argument("--language", default=None, help="Sprache der Vorschläge (z. B. it, en)")
    for sp in (s, g):
        sp.add_argument("--format", choices=["table", "json", "csv"], default="table", help="Ausgabeformat")
        sp.add_argument("--output", help="Ausgabe in diese Datei schreiben statt auf den Bildschirm")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        queries = collect_queries(args)
        rows: list[dict] = []
        if args.command == "search":
            key = api_key()
            for q in queries:
                rows += search(q, key, args.limit, args.order, args.days, args.region, args.language, args.duration)
        else:
            for q in queries:
                rows.append({"query": q, "suggestions": suggest(q, args.language)})
        emit(rows, args.format, args.output)
        return 0
    except TrendError as exc:
        print(f"Fehler: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
