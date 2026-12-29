#!/usr/bin/env python3
"""Comparación del interés de búsqueda en el tiempo con Google Trends (via pytrends).

Las palabras clave vienen de la línea de comandos o de un archivo,
no están fijadas en el código. Para cada palabra clave calcula la media, la media del primer y
del último cuarto del periodo, el máximo y la variación (último cuarto / primer cuarto).
Google Trends permite un máximo de 5 palabras clave por solicitud: las listas más largas
se dividen en grupos que comparten la primera palabra clave como referencia.

Dependencias: pytrends, pandas (pip install pytrends).
Nota: pytrends usa endpoints no oficiales de Google Trends y puede recibir errores 429.

Ejemplos:
  python3 trend/google_trends.py "palabra clave uno" "palabra clave dos" --timeframe "now 7-d" --geo IT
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.es.py"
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
        except Exception as exc:  # pytrends lanza excepciones variadas (429, red)  # noqa: BLE001 - error de una fuente externa: se salta y se señala
            if k == retries - 1:
                print(f"aviso: grupo {group} no recuperado ({type(exc).__name__})", file=sys.stderr)
                return None
            time.sleep(5 * (k + 1))
    return None


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Compara el interés de Google Trends de varias palabras clave.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("keywords", nargs="*", help="palabras clave a comparar")
    p.add_argument("--keywords-file", help="archivo con una palabra clave por línea")
    p.add_argument(
        "--timeframe", default="now 7-d", help="periodo de Google Trends (p. ej. 'now 7-d', 'today 1-m', 'today 3-m')"
    )
    p.add_argument("--geo", default="", help="país ISO (p. ej. IT, US); vacío = todo el mundo")
    p.add_argument(
        "--property",
        default="",
        choices=["", "youtube", "news", "images", "froogle"],
        help="tipo de búsqueda: vacío = web, 'youtube' = búsqueda en YouTube",
    )
    p.add_argument("--language", default="it-IT", help="idioma de la interfaz (hl)")
    p.add_argument("--pause", type=float, default=3.0, help="pausa en segundos entre solicitudes")
    p.add_argument("--retries", type=int, default=3, help="intentos por solicitud")
    p.add_argument("--format", choices=["table", "json", "csv"], default="table", help="formato de salida")
    p.add_argument("--output", help="escribir la salida en este archivo en lugar de la pantalla")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        kws = list(dict.fromkeys(args.keywords))
        if args.keywords_file:
            if not os.path.isfile(args.keywords_file):
                raise TrendsError(f"archivo de palabras clave no encontrado: {args.keywords_file}")
            with open(args.keywords_file, encoding="utf-8") as f:
                kws += [k.strip() for k in f if k.strip() and k.strip() not in kws]
        if not kws:
            raise TrendsError("sin palabras clave: pasa al menos una palabra clave o --keywords-file")
        try:
            from pytrends.request import TrendReq
        except ImportError as exc:
            raise TrendsError("pytrends no instalado: pip install pytrends") from exc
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
                f"{r['keyword']:<30} media {r['mean']:>6} | inicio {r['first_quarter']:>6} | "
                f"fin {r['last_quarter']:>6} | máx {r['max']:>3} | var {r['change_ratio']}"
                for r in rows
            )
        if args.output:
            try:
                write_output(text, args.output)
            except OSError as exc:
                raise TrendsError(f"no se puede escribir {args.output}: {exc.strerror or exc}") from exc
            print(f"OK {args.output}: {len(rows)} palabras clave")
        else:
            print(text)
        return 0 if rows else 1
    except TrendsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
