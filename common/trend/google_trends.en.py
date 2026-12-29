#!/usr/bin/env python3
"""Compare search interest over time with Google Trends (via pytrends).

Keywords come from the command line or from a file,
they are not fixed in the code. For each keyword it computes the mean, the mean of the first and
last quarter of the period, the maximum and the change (last quarter / first quarter).
Google Trends allows at most 5 keywords per request: longer lists
are split into groups that share the first keyword as reference.

Dependencies: pytrends, pandas (pip install pytrends).
Note: pytrends uses unofficial Google Trends endpoints and may receive 429 errors.

Examples:
  python3 trend/google_trends.py "keyword one" "keyword two" --timeframe "now 7-d" --geo IT
  python3 trend/google_trends.py --keywords-file keyword.txt --property youtube --format csv --output gt.csv
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import importlib.util

_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.en.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import csv_safe_mapping, write_output


class TrendsError(Exception):
    pass


def chunks(keywords: list[str], anchor: str) -> list[list[str]]:
    if len(keywords) <= 5:
        return [keywords]
    rest = [k for k in keywords if k != anchor]
    return [[anchor] + rest[i : i + 4] for i in range(0, len(rest), 4)]


def summarize(df, kw: str) -> dict:
    s = df[kw]
    n = len(s)
    q = max(1, n // 4)
    first = float(s.iloc[:q].mean())
    last = float(s.iloc[-q:].mean())
    return {
        "mean": round(float(s.mean()), 1),
        "first_quarter": round(first, 1),
        "last_quarter": round(last, 1),
        "max": int(s.max()),
        "change_ratio": round(last / first, 2) if first > 0 else None,
    }


def fetch(p, group, timeframe, geo, prop, retries):
    for k in range(retries):
        try:
            p.build_payload(group, timeframe=timeframe, geo=geo, gprop=prop)
            return p.interest_over_time()
        except Exception as exc:  # pytrends raises various exceptions (429, network)  # noqa: BLE001 - error from an external source: skip and report it
            if k == retries - 1:
                print(f"warning: group {group} not retrieved ({type(exc).__name__})", file=sys.stderr)
                return None
            time.sleep(5 * (k + 1))
    return None


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Compare Google Trends interest of several keywords.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("keywords", nargs="*", help="keywords to compare")
    p.add_argument("--keywords-file", help="file with one keyword per line")
    p.add_argument(
        "--timeframe", default="now 7-d", help="Google Trends period (e.g. 'now 7-d', 'today 1-m', 'today 3-m')"
    )
    p.add_argument("--geo", default="", help="ISO country (e.g. IT, US); empty = worldwide")
    p.add_argument(
        "--property",
        default="",
        choices=["", "youtube", "news", "images", "froogle"],
        help="search type: empty = web, 'youtube' = YouTube search",
    )
    p.add_argument("--language", default="it-IT", help="interface language (hl)")
    p.add_argument("--pause", type=float, default=3.0, help="pause in seconds between requests")
    p.add_argument("--retries", type=int, default=3, help="attempts per request")
    p.add_argument("--format", choices=["table", "json", "csv"], default="table", help="output format")
    p.add_argument("--output", help="write the output to this file instead of the screen")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        kws = list(dict.fromkeys(args.keywords))
        if args.keywords_file:
            if not os.path.isfile(args.keywords_file):
                raise TrendsError(f"keyword file not found: {args.keywords_file}")
            with open(args.keywords_file, encoding="utf-8") as f:
                kws += [k.strip() for k in f if k.strip() and k.strip() not in kws]
        if not kws:
            raise TrendsError("no keyword: pass at least one keyword or --keywords-file")
        try:
            from pytrends.request import TrendReq
        except ImportError as exc:
            raise TrendsError("pytrends not installed: pip install pytrends") from exc
        p = TrendReq(hl=args.language, tz=0, timeout=(10, 25))
        rows = []
        groups = chunks(kws, kws[0])
        for i, g in enumerate(groups):
            df = fetch(p, g, args.timeframe, args.geo, args.property, args.retries)
            if df is not None and not df.empty:
                for kw in g:
                    if kw in df.columns and (kw != kws[0] or i == 0 or len(groups) == 1):
                        rows.append({"keyword": kw, "group": i + 1, **summarize(df, kw)})
            if i < len(groups) - 1:
                time.sleep(args.pause)
        if args.format == "json":
            text = json.dumps(
                {
                    "timeframe": args.timeframe,
                    "geo": args.geo or "WW",
                    "property": args.property or "web",
                    "results": rows,
                },
                indent=2,
                ensure_ascii=False,
            )
        elif args.format == "csv":
            buf = io.StringIO()
            fields = ["keyword", "group", "mean", "first_quarter", "last_quarter", "max", "change_ratio"]
            w = csv.DictWriter(buf, fieldnames=fields)
            w.writeheader()
            w.writerows(csv_safe_mapping(r) for r in rows)
            text = buf.getvalue().rstrip("\n")
        else:
            text = "\n".join(
                f"{r['keyword']:<30} mean {r['mean']:>6} | start {r['first_quarter']:>6} | "
                f"end {r['last_quarter']:>6} | max {r['max']:>3} | var {r['change_ratio']}"
                for r in rows
            )
        if args.output:
            try:
                write_output(text, args.output)
            except OSError as exc:
                raise TrendsError(f"cannot write {args.output}: {exc.strerror or exc}") from exc
            print(f"OK {args.output}: {len(rows)} keywords")
        else:
            print(text)
        return 0 if rows else 1
    except TrendsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
