#!/usr/bin/env python3
"""Sammelt aktuelle Neuigkeiten aus öffentlichen Quellen: Hacker News, GitHub, Reddit und RSS/Atom-Feeds.

Für periodische Digests gedacht (neue Tools, MCP-Server, Free-Tier, Aktionen). Nutzt nur
öffentliche Endpunkte und die Standardbibliothek. Eine optionale JSON-Statusdatei verhindert,
bereits gemeldete Links erneut vorzuschlagen.

Beispiele:
  python trend/collect_public_feeds.py --days 7 --query "MCP server" --query "free tier LLM"
  python trend/collect_public_feeds.py --sources hn,github --github-query "mcp server" \
      --state-file seen.json --update-state --output nuovi.json
  python trend/collect_public_feeds.py --feed https://example.com/feed.xml --subreddit LocalLLaMA

Umgebungsvariablen (optional): GITHUB_TOKEN oder GH_TOKEN, um das Limit der GitHub Search API
zu erhöhen; COLLECT_USER_AGENT, um den User-Agent anzupassen.
"""

import argparse
import concurrent.futures
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

try:
    from defusedxml import ElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET  # noqa: S405
from pathlib import Path

ALL_SOURCES = ["hn", "github", "reddit", "rss"]
DEFAULT_QUERIES = ["MCP server", "AI agent tool", "free tier API", "free credits AI"]
DEFAULT_GITHUB_QUERIES = ["mcp server", "ai agent cli", "coding agent"]
DEFAULT_SUBREDDITS = ["LocalLLaMA", "mcp", "ClaudeAI"]
DEFAULT_FEEDS = [
    "https://github.blog/changelog/feed/",
    "https://openai.com/news/rss.xml",
    "https://blog.google/technology/ai/rss/",
    "https://huggingface.co/blog/feed.xml",
    "https://www.producthunt.com/feed",
]
UA = os.environ.get("COLLECT_USER_AGENT", "openbot-scripts/1.0 (+https://example.invalid)")
DEFAULT_STATE_MAX = 5000  # maximale Anzahl der in der Statusdatei gespeicherten Links
MAX_RESPONSE_BYTES = 10 * 1024 * 1024  # Leselimit pro HTTP-Antwort (10 MB)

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
from openbot_io import atomic_write_text, csv_safe_row, write_output

TRACKING = re.compile(r"^(utm_|ref$|ref_|fbclid$|gclid$)")


def log(msg):
    print(msg, file=sys.stderr)


class InputError(Exception):
    """Fehler in Parametern oder Eingabedateien (Exit-Code 2)."""


def check_http_url(url):
    """Akzeptiert nur http://- oder https://-URLs (lehnt file://, ftp://, lokale Pfade ab...)."""
    scheme = urllib.parse.urlsplit(str(url).strip()).scheme.lower()
    if scheme not in ("http", "https"):
        raise InputError(f"URL nicht erlaubt (nur http:// oder https://): {url}")
    return url


def fetch(url, timeout, headers=None, retries=1):
    check_http_url(url)
    h = {"User-Agent": UA, "Accept": "*/*"}
    if headers:
        h.update(headers)
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = resp.read(MAX_RESPONSE_BYTES + 1)
            if len(data) > MAX_RESPONSE_BYTES:
                raise InputError(f"Antwort zu groß (über {MAX_RESPONSE_BYTES // (1024 * 1024)} MB)")
            return data
        except InputError as e:
            last = str(e)
            break
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code not in (429, 500, 502, 503, 504):
                break
        except Exception as e:  # timeout, DNS, TLS...  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
            last = type(e).__name__ + ": " + str(e)
        if attempt < retries:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(last or "unbekannter Fehler")


def normalize_url(url):
    if not url:
        return ""
    p = urllib.parse.urlsplit(url.strip())
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query, keep_blank_values=True) if not TRACKING.match(k)]
    path = p.path.rstrip("/") or "/"
    host = p.netloc.lower()
    host = host.removeprefix("www.")
    return urllib.parse.urlunsplit((p.scheme.lower() or "https", host, path, urllib.parse.urlencode(q), ""))


def iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).replace(microsecond=0).isoformat()


def parse_date(text):
    if not text:
        return None
    text = text.strip()
    try:
        d = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d
    except ValueError:
        pass
    from email.utils import parsedate_to_datetime

    try:
        d = parsedate_to_datetime(text)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d
    except Exception:  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
        return None


def item(source, title, url, published, score=None, discussion=None, query=None, extra=None):
    return {
        "source": source,
        "title": html.unescape((title or "").strip()),
        "url": url,
        "published_at": published.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat() if published else None,
        "score": score,
        "discussion_url": discussion,
        "query": query,
        **({"extra": extra} if extra else {}),
    }


# ---------------- Quellen ----------------


def collect_hn(queries, since, limit, timeout, errors):
    out = []
    for q in queries:
        params = urllib.parse.urlencode(
            {
                "query": q,
                "tags": "story",
                "numericFilters": f"created_at_i>{int(since.timestamp())}",
                "hitsPerPage": limit,
            }
        )
        try:
            data = json.loads(fetch("https://hn.algolia.com/api/v1/search_by_date?" + params, timeout))
        except Exception as e:  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
            errors.append({"source": "hn", "query": q, "error": str(e)})
            log(f"[hn] '{q}' übersprungen: {e}")
            continue
        for h in data.get("hits", []):
            disc = f"https://news.ycombinator.com/item?id={h.get('objectID')}"
            out.append(
                item(
                    "hn",
                    h.get("title"),
                    h.get("url") or disc,
                    parse_date(h.get("created_at")),
                    h.get("points"),
                    disc,
                    q,
                )
            )
    return out


def collect_github(queries, since, limit, timeout, errors):
    out = []
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    for q in queries:
        params = urllib.parse.urlencode(
            {
                "q": f"{q} created:>={since.date().isoformat()}",
                "sort": "stars",
                "order": "desc",
                "per_page": min(limit, 100),
            }
        )
        try:
            data = json.loads(fetch("https://api.github.com/search/repositories?" + params, timeout, headers))
        except Exception as e:  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
            errors.append({"source": "github", "query": q, "error": str(e)})
            log(f"[github] '{q}' übersprungen: {e}")
            continue
        for r in data.get("items", []):
            out.append(
                item(
                    "github",
                    r.get("full_name") + (": " + r["description"] if r.get("description") else ""),
                    r.get("html_url"),
                    parse_date(r.get("created_at")),
                    r.get("stargazers_count"),
                    None,
                    q,
                    {"language": r.get("language"), "pushed_at": r.get("pushed_at"), "topics": r.get("topics", [])},
                )
            )
    return out


def collect_reddit(subreddits, queries, since, limit, timeout, errors):
    out = []
    blocked = False
    for sub in subreddits:
        if blocked:
            errors.append(
                {
                    "source": "reddit",
                    "query": f"r/{sub}",
                    "error": "übersprungen: Reddit hat die vorherigen Anfragen abgelehnt",
                }
            )
            continue
        targets = queries or [None]
        for q in targets:
            if blocked:
                break
            if q:
                params = urllib.parse.urlencode({"q": q, "restrict_sr": 1, "sort": "new", "t": "month", "limit": limit})
                url = f"https://www.reddit.com/r/{urllib.parse.quote(sub)}/search.json?" + params
            else:
                url = f"https://www.reddit.com/r/{urllib.parse.quote(sub)}/new.json?" + urllib.parse.urlencode(
                    {"limit": limit}
                )
            posts = None
            try:
                data = json.loads(fetch(url, timeout))
                posts = []
                for c in data.get("data", {}).get("children", []):
                    d = c.get("data", {})
                    posts.append(
                        (
                            d.get("title"),
                            d.get("url"),
                            d.get("created_utc"),
                            d.get("score"),
                            "https://www.reddit.com" + d.get("permalink", ""),
                        )
                    )
            except Exception as e:  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
                # RSS-Fallback
                try:
                    if q:
                        # konsistenter Fallback zur Abfrage: RSS der Suche im Subreddit
                        rss = (
                            f"https://www.reddit.com/r/{urllib.parse.quote(sub)}/search.rss?"
                            + urllib.parse.urlencode(
                                {"q": q, "restrict_sr": 1, "sort": "new", "t": "month", "limit": limit}
                            )
                        )
                    else:
                        rss = f"https://www.reddit.com/r/{urllib.parse.quote(sub)}/new/.rss?limit={limit}"
                    entries = parse_feed(fetch(rss, timeout))
                    if q:
                        # zusätzlicher lokaler Filter, wenn der Such-Feed die Abfrage nicht erfüllt
                        terms = [w for w in q.lower().replace('"', " ").split() if w not in ("or", "and", "not")]
                        entries = [
                            e
                            for e in entries
                            if not terms or any(w in f"{e[0] or ''} {e[3] or ''}".lower() for w in terms)
                        ]
                    posts = [(t, u, p, None, u) for t, u, p, _ in entries]
                    posts = [(t, u, p.timestamp() if p else None, s, d) for t, u, p, s, d in posts]
                except Exception as e2:  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
                    errors.append(
                        {"source": "reddit", "query": f"r/{sub} {q or ''}".strip(), "error": f"{e}; rss: {e2}"}
                    )
                    if any(c in f"{e} {e2}" for c in ("403", "429", "404")):
                        blocked = True
                    log(f"[reddit] r/{sub} übersprungen: {e}; rss: {e2}")
                    continue
            for title, link, created, score, disc in posts:
                published = dt.datetime.fromtimestamp(created, dt.timezone.utc) if created else None
                if published and published < since:
                    continue
                out.append(item("reddit", title, link or disc, published, score, disc, q or f"r/{sub}"))
    return out


def _text(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def parse_feed(raw):
    """Gibt eine Liste (Titel, URL, Datum, Beschreibung) aus RSS 2.0 oder Atom zurück."""
    root = ET.fromstring(raw)  # noqa: S314
    res = []
    tag = lambda e: e.tag.split("}")[-1]
    for node in root.iter():
        if tag(node) not in ("item", "entry"):
            continue
        title = link = date = desc = None
        for ch in node:
            t = tag(ch)
            if t == "title":
                title = _text(ch)
            elif t == "link":
                href = ch.get("href")
                if href and ch.get("rel", "alternate") == "alternate":
                    link = href
                elif not href:
                    link = _text(ch)
            elif t in ("pubDate", "published", "updated", "date") and not date:
                date = parse_date(_text(ch))
            elif t in ("description", "summary") and not desc:
                desc = re.sub(r"<[^>]+>", " ", html.unescape(_text(ch)))
                desc = re.sub(r"\s+", " ", desc).strip()[:300]
        res.append((title, link, date, desc))
    return res


def collect_rss(feeds, since, timeout, errors):
    out = []
    for f in feeds:
        try:
            entries = parse_feed(fetch(f, timeout))
        except Exception as e:  # noqa: BLE001 - Fehler einer externen Quelle: überspringen und melden
            errors.append({"source": "rss", "query": f, "error": str(e)})
            log(f"[rss] {f} übersprungen: {e}")
            continue
        for title, link, date, desc in entries:
            if date and date < since:
                continue
            out.append(item("rss", title, link, date, None, None, f, {"summary": desc} if desc else None))
    return out


# ---------------- Deduplizierungs-Status ----------------


def load_state(path):
    if not path or not os.path.exists(path):
        return {"seen": []}
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except json.JSONDecodeError as exc:
        raise InputError(f"ungültige JSON-Statusdatei ({path}): {exc}") from exc
    except OSError as exc:
        raise InputError(f"nicht lesbare Statusdatei ({path}): {exc.strerror or exc}") from exc
    except UnicodeDecodeError as exc:
        raise InputError(f"Statusdatei ist kein UTF-8-Text ({path})") from exc
    if isinstance(data, list):
        data = {"seen": data}
    if not isinstance(data, dict):
        raise InputError(f"ungültige Statusdatei ({path}): ein JSON-Objekt oder eine Liste wurde erwartet")
    data.setdefault("seen", [])
    if not isinstance(data["seen"], list):
        raise InputError(f"ungültige Statusdatei ({path}): 'seen' muss eine Liste sein")
    return data


def prune_state(state, max_seen):
    """Begrenzt das Statuswachstum und behält nur die letzten ``max_seen`` Links (0 = kein Limit)."""
    if max_seen and max_seen > 0 and len(state["seen"]) > max_seen:
        state["seen"] = state["seen"][-max_seen:]
    return state


def seen_keys(state):
    keys = set()
    for s in state["seen"]:
        u = s.get("url") if isinstance(s, dict) else s
        if u:
            keys.add(normalize_url(u))
    return keys


def save_state(path, state):
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    atomic_write_text(path, json.dumps(state, ensure_ascii=False, indent=2))


# ---------------- main ----------------


def build_parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--sources",
        default=",".join(ALL_SOURCES),
        help="kommagetrennte Quellen: hn,github,reddit,rss (Standard: alle)",
    )
    p.add_argument("--days", type=float, default=7, help="Zeitfenster in Tagen (Standard 7)")
    p.add_argument("--query", action="append", default=[], help="Schlüsselwort (wiederholbar) für HN und Reddit")
    p.add_argument("--queries-file", help="Datei mit einem Schlüsselwort pro Zeile")
    p.add_argument(
        "--github-query", action="append", default=[], help="GitHub-Abfrage für neue Repositories (wiederholbar)"
    )
    p.add_argument("--subreddit", action="append", default=[], help="zu lesendes Subreddit (wiederholbar)")
    p.add_argument(
        "--feed", action="append", default=[], help="RSS/Atom-Feed-URL (wiederholbar); ersetzt die Standard-Feeds"
    )
    p.add_argument("--limit", type=int, default=25, help="max. Ergebnisse pro Anfrage an jede Quelle (Standard 25)")
    p.add_argument(
        "--max-items", type=int, default=200, help="maximale Anzahl an Elementen in der Ausgabe (Standard 200)"
    )
    p.add_argument("--min-score", type=int, default=0, help="Minimal-Score für HN/Reddit/GitHub (Standard 0)")
    p.add_argument("--state-file", help="JSON-Datei mit bereits gemeldeten Links (Deduplizierung)")
    p.add_argument("--update-state", action="store_true", help="fügt die zurückgegebenen Links dem Status hinzu")
    p.add_argument("--include-seen", action="store_true", help="schließt Links, die bereits im Status sind, nicht aus")
    p.add_argument("--output", "-o", help="Ausgabedatei (Standard: stdout)")
    p.add_argument("--format", choices=["json", "md", "csv"], default="json")
    p.add_argument("--timeout", type=float, default=15, help="HTTP-Timeout in Sekunden (Standard 15)")
    p.add_argument(
        "--dry-run", action="store_true", help="schreibt die Statusdatei nicht (zeigt nur, was es tun würde)"
    )
    p.add_argument("--workers", type=int, default=4, help="parallel abgefragte Quellen (Standard 4; 1 = sequenziell)")
    p.add_argument(
        "--state-max",
        type=int,
        default=DEFAULT_STATE_MAX,
        help=f"max. Links in der Statusdatei, die ältesten werden entfernt "
        f"(Standard {DEFAULT_STATE_MAX}; 0 = kein Limit)",
    )
    return p


def render(result, fmt):
    items = result["items"]
    if fmt == "json":
        return json.dumps(result, ensure_ascii=False, indent=2)
    if fmt == "csv":
        import csv
        import io

        buf = io.StringIO()
        w = csv.writer(buf, delimiter=";")
        w.writerow(["source", "published_at", "score", "title", "url", "discussion_url"])
        for i in items:
            w.writerow(
                csv_safe_row(
                    [
                        i["source"],
                        i["published_at"] or "",
                        i["score"] if i["score"] is not None else "",
                        i["title"],
                        i["url"],
                        i["discussion_url"] or "",
                    ]
                )
            )
        return buf.getvalue()
    lines = [f"# Sammlung ({result['generated_at']}, letzten {result['days']} Tage)", ""]
    for i in items:
        sc = f" [{i['score']}]" if i["score"] is not None else ""
        lines.append(f"- **{i['source']}** {(i['published_at'] or '')[:10]}{sc} [{i['title']}]({i['url']})")
    if result["errors"]:
        lines += [
            "",
            "Übersprungene Quellen: "
            + "; ".join(f"{e['source']} ({e['query']}): {e['error']}" for e in result["errors"]),
        ]
    return "\n".join(lines) + "\n"


def main(argv=None):
    args = build_parser().parse_args(argv)
    sources = [s.strip().lower() for s in args.sources.split(",") if s.strip()]
    bad = [s for s in sources if s not in ALL_SOURCES]
    if bad:
        log(f"Unbekannte Quellen: {', '.join(bad)}. Gültig: {', '.join(ALL_SOURCES)}")
        return 2
    try:
        return _main(args, sources)
    except InputError as exc:
        log(f"Fehler: {exc}")
        return 2


def _main(args, sources):
    queries = list(args.query)
    if args.queries_file:
        if not os.path.isfile(args.queries_file):
            raise InputError(f"Abfragedatei nicht gefunden: {args.queries_file}")
        try:
            with open(args.queries_file, encoding="utf-8") as fh:
                queries += [l.strip() for l in fh if l.strip() and not l.startswith("#")]
        except (OSError, UnicodeDecodeError) as exc:
            raise InputError(f"nicht lesbare Abfragedatei ({args.queries_file}): {exc}") from exc
    for feed in args.feed:
        check_http_url(feed)
    if args.update_state and not args.state_file:
        log("Warnung: --update-state ignoriert, weil --state-file fehlt")
    if args.workers < 1:
        raise InputError("--workers muss >= 1 sein")
    if args.state_max < 0:
        raise InputError("--state-max muss >= 0 sein")
    now = dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(days=args.days)
    errors = []
    jobs = []
    if "hn" in sources:
        jobs.append(("hn", collect_hn, (queries or DEFAULT_QUERIES, since, args.limit, args.timeout)))
    if "github" in sources:
        jobs.append(
            (
                "github",
                collect_github,
                (args.github_query or queries or DEFAULT_GITHUB_QUERIES, since, args.limit, args.timeout),
            )
        )
    if "reddit" in sources:
        jobs.append(
            ("reddit", collect_reddit, (args.subreddit or DEFAULT_SUBREDDITS, queries, since, args.limit, args.timeout))
        )
    if "rss" in sources:
        jobs.append(("rss", collect_rss, (args.feed or DEFAULT_FEEDS, since, args.timeout)))
    items = []
    # jede Quelle schreibt in ihre eigene Fehlerliste: kein gemeinsamer Zugriff zwischen Threads
    per_source_errors = {name: [] for name, _, _ in jobs}
    if len(jobs) > 1 and args.workers > 1:
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(args.workers, len(jobs))) as pool:
            futures = {name: pool.submit(fn, *a, per_source_errors[name]) for name, fn, a in jobs}
            results = {name: futures[name].result() for name, _, _ in jobs}
    else:
        results = {name: fn(*a, per_source_errors[name]) for name, fn, a in jobs}
    for name, _, _ in jobs:  # stabile Reihenfolge, unabhängig vom Abschluss der Threads
        items += results[name]
        errors += per_source_errors[name]

    state = load_state(args.state_file)
    seen = seen_keys(state)
    uniq, batch = [], set()
    skipped_seen = 0
    for i in items:
        key = normalize_url(i["url"])
        if not key or key in batch:
            continue
        if key in seen and not args.include_seen:
            skipped_seen += 1
            continue
        if i["score"] is not None and i["source"] != "github" and i["score"] < args.min_score:
            continue
        if i["source"] == "github" and (i["score"] or 0) < args.min_score:
            continue
        batch.add(key)
        uniq.append(i)
    uniq.sort(key=lambda i: i["published_at"] or "", reverse=True)
    uniq = uniq[: args.max_items]

    result = {
        "generated_at": now.replace(microsecond=0).isoformat(),
        "days": args.days,
        "since": since.replace(microsecond=0).isoformat(),
        "sources": sources,
        "count": len(uniq),
        "skipped_already_seen": skipped_seen,
        "errors": errors,
        "items": uniq,
    }
    text = render(result, args.format)
    if args.output:
        try:
            write_output(text, args.output, encoding="utf-8-sig" if args.format == "csv" else "utf-8", newline=False)
        except OSError as exc:
            raise InputError(f"{args.output} kann nicht geschrieben werden: {exc.strerror or exc}") from exc
        log(f"{args.output} geschrieben: {len(uniq)} Elemente")
    else:
        sys.stdout.write(text)

    if args.update_state and args.state_file:
        if args.dry_run:
            log(f"[dry-run] Status {args.state_file} nicht aktualisiert ({len(uniq)} Links)")
        else:
            today = now.date().isoformat()
            state["seen"] += [{"url": i["url"], "title": i["title"], "date": today} for i in uniq]
            prune_state(state, args.state_max)
            save_state(args.state_file, state)
            log(f"Status aktualisiert: {args.state_file} ({len(state['seen'])} Links insgesamt)")
    log(f"Elemente: {len(uniq)}; bereits gesehene ausgeschlossen: {skipped_seen}; übersprungene Quellen: {len(errors)}")
    return 0 if uniq or len(errors) < max(1, len(sources)) else 1


if __name__ == "__main__":
    sys.exit(main())
