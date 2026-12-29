"""Informe de consumo de agentes desde openbot.db (solo lectura).

Uso:
    python3 usage_report.py
    python3 usage_report.py 2026-12-04 2026-12-05

Además del consumo por día, imprime la fiabilidad de los modelos en los últimos 30 días
(RELIABILITY_DAYS para cambiar la ventana):
    IA = 100 - %llamadas vacías - %turnos fallidos - 0.5 x %abandonos
"""

import argparse
import json
import os
import sqlite3
from collections import defaultdict
from datetime import datetime, timedelta, timezone

ROME = timezone(timedelta(hours=1))
KEYS = ("uncachedInput", "cachedInput", "cacheCreation", "output", "total_tokens", "total")
RELIABILITY_DAYS = int(os.environ.get("RELIABILITY_DAYS", "30"))
MIN_SAMPLE = 10


def _default_db() -> str:
    if os.name == "nt" and os.environ.get("APPDATA"):
        return os.path.join(os.environ["APPDATA"], "OpenBot", "openbot.db")
    return os.path.join(os.path.expanduser("~"), ".config", "OpenBot", "openbot.db")


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="usage_report.py",
        description="Informe de consumo de agentes desde openbot.db (solo lectura).",
        epilog="Sin argumentos: totales de hoy y ayer (Europe/Rome). Con dos fechas: del día 1 al día 2.",
    )
    p.add_argument("da", nargs="?", help="día inicial AAAA-MM-DD (predeterminado: ayer)")
    p.add_argument("a", nargs="?", help="día final AAAA-MM-DD (predeterminado: hoy)")
    p.add_argument(
        "--db",
        help="ruta de openbot.db (predeterminado: OPENBOT_DB o la carpeta de configuración de OpenBot)",
    )
    return p


def main(argv: list[str] | None = None) -> None:
    args = _build_parser().parse_args(argv)
    db = args.db or os.environ.get("OPENBOT_DB") or _default_db()
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    rows = list(con.execute("select * from agent_usage_records"))
    if not rows:
        print("no hay registros de uso")
        return

    if args.da and args.a:
        days = [datetime.strptime(args.da, "%Y-%m-%d").date(), datetime.strptime(args.a, "%Y-%m-%d").date()]
    else:
        today = datetime.now(ROME).date()
        days = [today, today - timedelta(days=1)]

    def day_of(r):
        return datetime.fromisoformat(r["occurred_at"].replace("Z", "+00:00")).astimezone(ROME).date()

    for d in days:
        agg: dict[tuple, dict] = {}
        for r in rows:
            if day_of(r) != d:
                continue
            tok = json.loads(r["tokens_json"] or "{}")
            key = (r["agent_id"], r["provider"], r["model"])
            slot = agg.setdefault(key, {"tokens": 0, "cost": 0.0, "n": 0})
            slot["tokens"] += sum(int(tok.get(k) or 0) for k in KEYS)
            slot["cost"] += float(r["estimated_cost_usd"] or 0)
            slot["n"] += 1
        total_tok = sum(v["tokens"] for v in agg.values())
        total_cost = sum(v["cost"] for v in agg.values())
        print(f"== {d}: registros={sum(v['n'] for v in agg.values())} tokens={total_tok} costo=${total_cost:.4f}")
        for (agent, prov, model), v in sorted(agg.items(), key=lambda x: -x[1]["tokens"]):
            print(f"  {agent} | {prov}/{model} | tok={v['tokens']} | ${v['cost']:.4f} | n={v['n']}")

    print_reliability(con)


def _aware(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def print_reliability(con: sqlite3.Connection) -> None:
    now = datetime.now(ROME)
    cutoff = (now.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=RELIABILITY_DAYS)).astimezone(
        timezone.utc
    )

    status = {r["turn_id"]: r["status"] for r in con.execute("select turn_id, status from projection_turns")}
    activity = defaultdict(list)
    for r in con.execute("select turn_id, model, occurred_at from agent_usage_activity order by occurred_at"):
        if _aware(r["occurred_at"]) >= cutoff:
            activity[r["turn_id"]].append(r["model"])

    stats: dict[str, dict[str, int]] = defaultdict(
        lambda: {"calls": 0, "empty": 0, "turns": 0, "failed": 0, "abandoned": 0}
    )
    for r in con.execute("select model, tokens_json, occurred_at from agent_usage_records"):
        if _aware(r["occurred_at"]) < cutoff:
            continue
        s = stats[r["model"]]
        s["calls"] += 1
        tok = json.loads(r["tokens_json"] or "{}")
        if sum(int(tok.get(k) or 0) for k in KEYS) == 0:
            s["empty"] += 1

    for turn_id, models_in_turn in activity.items():
        st = status.get(turn_id)
        models = list(dict.fromkeys(models_in_turn))
        last = models_in_turn[-1]
        for m in models:
            s = stats[m]
            s["turns"] += 1
            if st == "failed" and m == last:
                s["failed"] += 1
            if len(models) > 1 and m != last:
                s["abandoned"] += 1

    print()
    print(
        f"== Fiabilidad de los modelos (últimos {RELIABILITY_DAYS} días: del {cutoff.astimezone(ROME).date()} al {now.date()})"
    )
    print("   IA = 100 - %llamadas vacías - %turnos fallidos - 0.5 x %abandonos | alta >=90, media 70-89, baja <70")
    scored = []
    insufficient = []
    for model, s in stats.items():
        sample = s["calls"] + s["turns"]
        if sample < MIN_SAMPLE:
            insufficient.append((model, sample))
            continue
        p_empty = 100 * s["empty"] / s["calls"] if s["calls"] else 0.0
        p_failed = 100 * s["failed"] / s["turns"] if s["turns"] else 0.0
        p_abandoned = 100 * s["abandoned"] / s["turns"] if s["turns"] else 0.0
        ia = max(0, min(100, round(100 - p_empty - p_failed - 0.5 * p_abandoned)))
        label = "ALTA" if ia >= 90 else ("MEDIA" if ia >= 70 else "BAJA")
        scored.append((ia, model, label, s, p_empty, p_failed, p_abandoned))
    for ia, model, label, s, pe, pf, pa in sorted(scored):
        print(
            f"  {model} | IA={ia} {label} | vacías={pe:.0f}% | fallidos={pf:.0f}% | abandones={pa:.0f}% | llamadas={s['calls']} turnos={s['turns']}"
        )
    if insufficient:
        print(
            f"  datos insuficientes (<{MIN_SAMPLE} muestras): "
            + ", ".join(f"{m} ({n})" for m, n in sorted(insufficient))
        )


if __name__ == "__main__":
    main()
