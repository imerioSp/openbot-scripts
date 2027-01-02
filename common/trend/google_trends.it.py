#!/usr/bin/env python3
"""Confronto dell'interesse di ricerca nel tempo con Google Trends (via pytrends).

Le keyword arrivano da riga di comando o da file,
non sono fissate nel codice. Per ogni keyword calcola media, media del primo e
dell'ultimo quarto del periodo, massimo e variazione (ultimo quarto / primo quarto).
Google Trends consente al massimo 5 keyword per richiesta: le liste piu' lunghe
vengono divise in gruppi che condividono la prima keyword come riferimento.

Dipendenze: pytrends, pandas (pip install pytrends).
Nota: pytrends usa endpoint non ufficiali di Google Trends e puo' ricevere errori 429.

Esempi:
  python3 trend/google_trends.py "keyword uno" "keyword due" --timeframe "now 7-d" --geo IT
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.it.py"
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
        except Exception as exc:  # pytrends solleva eccezioni varie (429, rete)  # noqa: BLE001 - errore di una fonte esterna: si salta e si segnala
            if k == retries - 1:
                print(f"avviso: gruppo {group} non recuperato ({type(exc).__name__})", file=sys.stderr)
                return None
            time.sleep(5 * (k + 1))
    return None


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Confronta l'interesse Google Trends di piu' keyword.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("keywords", nargs="*", help="keyword da confrontare")
    p.add_argument("--keywords-file", help="file con una keyword per riga")
    p.add_argument(
        "--timeframe", default="now 7-d", help="periodo Google Trends (es. 'now 7-d', 'today 1-m', 'today 3-m')"
    )
    p.add_argument("--geo", default="", help="paese ISO (es. IT, US); vuoto = tutto il mondo")
    p.add_argument(
        "--property",
        default="",
        choices=["", "youtube", "news", "images", "froogle"],
        help="tipo di ricerca: vuoto = web, 'youtube' = ricerca YouTube",
    )
    p.add_argument("--language", default="it-IT", help="lingua dell'interfaccia (hl)")
    p.add_argument("--pause", type=float, default=3.0, help="pausa in secondi tra le richieste")
    p.add_argument("--retries", type=int, default=3, help="tentativi per richiesta")
    p.add_argument("--format", choices=["table", "json", "csv"], default="table", help="formato di output")
    p.add_argument("--output", help="scrive l'output in questo file invece che a schermo")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        kws = list(dict.fromkeys(args.keywords))
        if args.keywords_file:
            if not os.path.isfile(args.keywords_file):
                raise TrendsError(f"file delle keyword non trovato: {args.keywords_file}")
            with open(args.keywords_file, encoding="utf-8") as f:
                kws += [k.strip() for k in f if k.strip() and k.strip() not in kws]
        if not kws:
            raise TrendsError("nessuna keyword: passa almeno una keyword o --keywords-file")
        try:
            from pytrends.request import TrendReq
        except ImportError as exc:
            raise TrendsError("pytrends non installato: pip install pytrends") from exc
        p = TrendReq(hl=args.language, tz=0, timeout=(10, 25))
        rows = []
        groups_failed = 0
        groups = chunks(kws, kws[0])
        for i, g in enumerate(groups):
            df = fetch(p, g, args.timeframe, args.geo, args.property, args.retries)
            if df is None:
                groups_failed += 1
            elif not df.empty:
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
                    "groups_failed": groups_failed,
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
                f"{r['keyword']:<30} media {r['mean']:>6} | inizio {r['first_quarter']:>6} | "
                f"fine {r['last_quarter']:>6} | max {r['max']:>3} | var {r['change_ratio']}"
                for r in rows
            )
        if args.output:
            try:
                write_output(text, args.output)
            except OSError as exc:
                raise TrendsError(f"impossibile scrivere {args.output}: {exc.strerror or exc}") from exc
            print(f"OK {args.output}: {len(rows)} keyword")
        else:
            # Convenzione CLI (docs/cli-conventions.md): mai stdout vuoto,
            # anche con zero risultati in formato table o csv.
            print(text if text.strip() else "(nessun risultato)")
        # Convenzione CLI (docs/cli-conventions.md): 0 = esecuzione riuscita, anche
        # con risultato legittimamente vuoto (gruppi recuperati ma senza dati);
        # 1 = tutti i gruppi non recuperati (fallimento rete/API); 2 = uso/config.
        if rows or groups_failed < len(groups):
            return 0
        return 1
    except TrendsError as exc:
        print(f"errore: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
