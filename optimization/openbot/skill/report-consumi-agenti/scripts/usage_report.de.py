"""Agenten-Nutzungsbericht aus openbot.db (nur Lesefahrt).

Verwendung:
    python3 usage_report.py
    python3 usage_report.py 2026-12-04 2026-12-05

Zusätzlich zum Verbrauch pro Tag gibt es die Modell-Zuverlässigkeit der letzten 30 Tage aus
(RELIABILITY_DAYS, um das Fenster zu ändern):
    IA = 100 - %leere Aufrufe - %fehlgeschlagene Turns - 0.5 x %Abbrüche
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
        description="Agentenutzungsbericht aus openbot.db (nur Lesend).",
        epilog="Ohne Argumente: Summen von heute und gestern (Europe/Rome). Mit zwei Daten: von Tag 1 bis Tag 2.",
    )
    p.add_argument("da", nargs="?", help="Starttag JJJJ-MM-TT (Standard: gestern)")
    p.add_argument("a", nargs="?", help="Endtag JJJJ-MM-TT (Standard: heute)")
    p.add_argument(
        "--db",
        help="Pfad zu openbot.db (Standard: OPENBOT_DB oder der OpenBot-Konfigurationsordner)",
    )
    return p


def main(argv: list[str] | None = None) -> None:
    args = _build_parser().parse_args(argv)
    db = args.db or os.environ.get("OPENBOT_DB") or _default_db()
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    rows = list(con.execute("select * from agent_usage_records"))
    if not rows:
        print("keine Nutzungsdatensätze")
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
        print(f"== {d}: Datensätze={sum(v['n'] for v in agg.values())} Tokens={total_tok} Kosten=${total_cost:.4f}")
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
        f"== Modell-Zuverlässigkeit (letzte {RELIABILITY_DAYS} Tage: vom {cutoff.astimezone(ROME).date()} bis {now.date()})"
    )
    print(
        "   IA = 100 - %leere Aufrufe - %fehlgeschlagene Turns - 0.5 x %Abbrüche | hoch >=90, mittel 70-89, niedrig <70"
    )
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
        label = "HOCH" if ia >= 90 else ("MITTEL" if ia >= 70 else "NIEDRIG")
        scored.append((ia, model, label, s, p_empty, p_failed, p_abandoned))
    for ia, model, label, s, pe, pf, pa in sorted(scored):
        print(
            f"  {model} | IA={ia} {label} | leer={pe:.0f}% | fehlgeschlagen={pf:.0f}% | Abbrüche={pa:.0f}% | Aufrufe={s['calls']} Turns={s['turns']}"
        )
    if insufficient:
        print(
            f"  unzureichende Daten (<{MIN_SAMPLE} Samples): "
            + ", ".join(f"{m} ({n})" for m, n in sorted(insufficient))
        )


if __name__ == "__main__":
    main()
