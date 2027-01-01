#!/usr/bin/env python3
"""Collecte des nouveautés récentes auprès de sources publiques : Hacker News, GitHub, Reddit et flux RSS/Atom.

Conçu pour des digest périodiques (nouveaux outils, serveurs MCP, free tier, promos). N'utilise que
des points d'accès publics et la bibliothèque standard. Un fichier d'état JSON optionnel évite de
représenter des liens déjà signalés.

Exemples :
  python trend/collect_public_feeds.py --days 7 --query "MCP server" --query "free tier LLM"
  python trend/collect_public_feeds.py --sources hn,github --github-query "mcp server" \
      --state-file seen.json --update-state --output nuovi.json
  python trend/collect_public_feeds.py --feed https://example.com/feed.xml --subreddit LocalLLaMA

Variables d'environnement (facultatives) : GITHUB_TOKEN ou GH_TOKEN pour augmenter la limite de
l'API GitHub Search ; COLLECT_USER_AGENT pour personnaliser le User-Agent.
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
DEFAULT_STATE_MAX = 5000  # nombre maximal de liens conservés dans le fichier d'état
MAX_RESPONSE_BYTES = 10 * 1024 * 1024  # limite de lecture par réponse HTTP (10 Mo)

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import importlib.util

_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.fr.py"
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
    """Erreur dans les paramètres ou les fichiers d'entrée (exit code 2)."""


def check_http_url(url):
    """N'accepte que les URL http:// ou https:// (refuse file://, ftp://, chemins locaux...)."""
    scheme = urllib.parse.urlsplit(str(url).strip()).scheme.lower()
    if scheme not in ("http", "https"):
        raise InputError(f"URL non autorisée (http:// ou https:// uniquement) : {url}")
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
                raise InputError(f"réponse trop volumineuse (plus de {MAX_RESPONSE_BYTES // (1024 * 1024)} Mo)")
            return data
        except InputError as e:
            last = str(e)
            break
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code not in (429, 500, 502, 503, 504):
                break
        except Exception as e:  # timeout, DNS, TLS...  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
            last = type(e).__name__ + ": " + str(e)
        if attempt < retries:
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(last or "erreur inconnue")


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
    except Exception:  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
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


# ---------------- sources ----------------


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
        except Exception as e:  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
            errors.append({"source": "hn", "query": q, "error": str(e)})
            log(f"[hn] '{q}' ignoré : {e}")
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
        except Exception as e:  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
            errors.append({"source": "github", "query": q, "error": str(e)})
            log(f"[github] '{q}' ignoré : {e}")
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
                    "error": "ignoré : Reddit a refusé les requêtes précédentes",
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
            except Exception as e:  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
                # repli RSS
                try:
                    if q:
                        # repli cohérent avec la requête : RSS de la recherche dans le subreddit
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
                        # filtre local supplémentaire si le flux de recherche ne respecte pas la requête
                        terms = [w for w in q.lower().replace('"', " ").split() if w not in ("or", "and", "not")]
                        entries = [
                            e
                            for e in entries
                            if not terms or any(w in f"{e[0] or ''} {e[3] or ''}".lower() for w in terms)
                        ]
                    posts = [(t, u, p, None, u) for t, u, p, _ in entries]
                    posts = [(t, u, p.timestamp() if p else None, s, d) for t, u, p, s, d in posts]
                except Exception as e2:  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
                    errors.append(
                        {"source": "reddit", "query": f"r/{sub} {q or ''}".strip(), "error": f"{e}; rss: {e2}"}
                    )
                    if any(c in f"{e} {e2}" for c in ("403", "429", "404")):
                        blocked = True
                    log(f"[reddit] r/{sub} ignoré : {e}; rss: {e2}")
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
    """Renvoie une liste (titre, url, date, description) depuis RSS 2.0 ou Atom."""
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
        except Exception as e:  # noqa: BLE001 - erreur d'une source externe : on saute et on le signale
            errors.append({"source": "rss", "query": f, "error": str(e)})
            log(f"[rss] {f} ignoré : {e}")
            continue
        for title, link, date, desc in entries:
            if date and date < since:
                continue
            out.append(item("rss", title, link, date, None, None, f, {"summary": desc} if desc else None))
    return out


# ---------------- état anti-doublons ----------------


def load_state(path):
    if not path or not os.path.exists(path):
        return {"seen": []}
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except json.JSONDecodeError as exc:
        raise InputError(f"fichier d'état JSON non valide ({path}) : {exc}") from exc
    except OSError as exc:
        raise InputError(f"fichier d'état illisible ({path}) : {exc.strerror or exc}") from exc
    except UnicodeDecodeError as exc:
        raise InputError(f"le fichier d'état n'est pas du texte UTF-8 ({path})") from exc
    if isinstance(data, list):
        data = {"seen": data}
    if not isinstance(data, dict):
        raise InputError(f"fichier d'état non valide ({path}) : un objet JSON ou une liste est attendu")
    data.setdefault("seen", [])
    if not isinstance(data["seen"], list):
        raise InputError(f"fichier d'état non valide ({path}) : 'seen' doit être une liste")
    return data


def prune_state(state, max_seen):
    """Limite la croissance de l'état en ne conservant que les ``max_seen`` derniers liens (0 = aucune limite)."""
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
        help="sources séparées par des virgules : hn,github,reddit,rss (défaut : toutes)",
    )
    p.add_argument("--days", type=float, default=7, help="fenêtre temporelle en jours (défaut 7)")
    p.add_argument("--query", action="append", default=[], help="mot-clé (répétable) pour HN et Reddit")
    p.add_argument("--queries-file", help="fichier avec un mot-clé par ligne")
    p.add_argument(
        "--github-query", action="append", default=[], help="requête GitHub pour nouveaux dépôts (répétable)"
    )
    p.add_argument("--subreddit", action="append", default=[], help="subreddit à lire (répétable)")
    p.add_argument(
        "--feed", action="append", default=[], help="URL de flux RSS/Atom (répétable) ; remplace les flux par défaut"
    )
    p.add_argument("--limit", type=int, default=25, help="résultats max par demande à chaque source (défaut 25)")
    p.add_argument("--max-items", type=int, default=200, help="nombre maximum d'éléments en sortie (défaut 200)")
    p.add_argument("--min-score", type=int, default=0, help="score minimum pour HN/Reddit/GitHub (défaut 0)")
    p.add_argument("--state-file", help="fichier JSON avec les liens déjà signalés (anti-doublons)")
    p.add_argument("--update-state", action="store_true", help="ajoute au fichier d'état les liens renvoyés")
    p.add_argument("--include-seen", action="store_true", help="n'exclut pas les liens déjà présents dans l'état")
    p.add_argument("--output", "-o", help="fichier de sortie (défaut : stdout)")
    p.add_argument("--format", choices=["json", "md", "csv"], default="json")
    p.add_argument("--timeout", type=float, default=15, help="timeout HTTP en secondes (défaut 15)")
    p.add_argument(
        "--dry-run", action="store_true", help="n'écrit pas le fichier d'état (affiche seulement ce qu'il ferait)"
    )
    p.add_argument(
        "--workers", type=int, default=4, help="sources interrogées en parallèle (défaut 4 ; 1 = séquentiel)"
    )
    p.add_argument(
        "--state-max",
        type=int,
        default=DEFAULT_STATE_MAX,
        help=f"liens max conservés dans le fichier d'état, les plus anciens sont supprimés "
        f"(défaut {DEFAULT_STATE_MAX} ; 0 = aucune limite)",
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
    lines = [f"# Collecte ({result['generated_at']}, {result['days']} derniers jours)", ""]
    for i in items:
        sc = f" [{i['score']}]" if i["score"] is not None else ""
        lines.append(f"- **{i['source']}** {(i['published_at'] or '')[:10]}{sc} [{i['title']}]({i['url']})")
    if result["errors"]:
        lines += [
            "",
            "Sources ignorées : " + "; ".join(f"{e['source']} ({e['query']}) : {e['error']}" for e in result["errors"]),
        ]
    return "\n".join(lines) + "\n"


def main(argv=None):
    args = build_parser().parse_args(argv)
    sources = [s.strip().lower() for s in args.sources.split(",") if s.strip()]
    bad = [s for s in sources if s not in ALL_SOURCES]
    if bad:
        log(f"Sources inconnues : {', '.join(bad)}. Valides : {', '.join(ALL_SOURCES)}")
        return 2
    try:
        return _main(args, sources)
    except InputError as exc:
        log(f"erreur : {exc}")
        return 2


def _main(args, sources):
    queries = list(args.query)
    if args.queries_file:
        if not os.path.isfile(args.queries_file):
            raise InputError(f"fichier de requêtes introuvable : {args.queries_file}")
        try:
            with open(args.queries_file, encoding="utf-8") as fh:
                queries += [l.strip() for l in fh if l.strip() and not l.startswith("#")]
        except (OSError, UnicodeDecodeError) as exc:
            raise InputError(f"fichier de requêtes illisible ({args.queries_file}) : {exc}") from exc
    for feed in args.feed:
        check_http_url(feed)
    if args.update_state and not args.state_file:
        log("avertissement : --update-state ignoré car --state-file est manquant")
    if args.workers < 1:
        raise InputError("--workers doit être >= 1")
    if args.state_max < 0:
        raise InputError("--state-max doit être >= 0")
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
    # chaque source écrit dans sa propre liste d'erreurs : aucun accès partagé entre threads
    per_source_errors = {name: [] for name, _, _ in jobs}
    if len(jobs) > 1 and args.workers > 1:
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(args.workers, len(jobs))) as pool:
            futures = {name: pool.submit(fn, *a, per_source_errors[name]) for name, fn, a in jobs}
            results = {name: futures[name].result() for name, _, _ in jobs}
    else:
        results = {name: fn(*a, per_source_errors[name]) for name, fn, a in jobs}
    for name, _, _ in jobs:  # ordre stable, indépendant de la fin des threads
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
            raise InputError(f"impossible d'écrire {args.output} : {exc.strerror or exc}") from exc
        log(f"Écrit {args.output} : {len(uniq)} éléments")
    else:
        sys.stdout.write(text)

    if args.update_state and args.state_file:
        if args.dry_run:
            log(f"[dry-run] état {args.state_file} non mis à jour ({len(uniq)} liens)")
        else:
            today = now.date().isoformat()
            state["seen"] += [{"url": i["url"], "title": i["title"], "date": today} for i in uniq]
            prune_state(state, args.state_max)
            save_state(args.state_file, state)
            log(f"État mis à jour : {args.state_file} ({len(state['seen'])} liens au total)")
    log(f"Éléments : {len(uniq)} ; déjà vus exclus : {skipped_seen} ; sources ignorées : {len(errors)}")
    return 0 if uniq or len(errors) < max(1, len(sources)) else 1


if __name__ == "__main__":
    sys.exit(main())
