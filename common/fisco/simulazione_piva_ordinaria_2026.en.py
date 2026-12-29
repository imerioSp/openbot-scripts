#!/usr/bin/env python3
"""Generic simulation of the annual cost of an ordinary VAT number (Partita IVA, 2026)
for an employee who also has extra income, compared with staying without a VAT number.

It contains no personal data: profits, rates, surtaxes and costs are passed from the command line.

Calculation assumptions (as in the original script):
- employee income is already in the marginal bracket indicated, so extra income is taxed at the
  marginal rate (IRPEF + surtaxes);
- without a VAT number the extra income is occasional: no deduction of management costs and no
  contribution below 5,000 EUR; variant with Separate Management (Gestione Separata) above 5,000 EUR;
- with a VAT number the management costs (accountant, PEC, digital signature, stamp duties, chamber fee)
  are deductible; INPS contributions: Separate Management, Merchants' Management, or none.

Local calculation only. Indicative result, not professional advice.

Example:
  python3 fisco/simulazione_piva_ordinaria_2026.py --utili 3000 5000 10000 --aliquota-marginale 43 \
      --add-regionale 1.73 --add-comunale 0.8 --commercialista 1500
"""

from __future__ import annotations

import argparse
import json
import math
import sys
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
from openbot_io import write_output

IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

# INPS 2026 (values changeable from CLI if they change)
# Separate Management (Gestione Separata), professionals already insured with another mandatory scheme: 24%
GS_ALIQUOTA = 0.24
# Merchants' Management (Gestione Commercianti): 24.48%; minimum income 18,808 EUR; contribution on the minimum 4,611.64 EUR
COM_ALIQUOTA = 0.2448
COM_MINIMALE_REDDITO = 18808.00
COM_CONTRIBUTO_MINIMALE = 4611.64
SOGLIA_OCCASIONALE = 5000.0


def senza_piva(utile, marg, gs_oltre_soglia=False, gs=GS_ALIQUOTA):
    contributi = gs * max(utile - SOGLIA_OCCASIONALE, 0.0) if gs_oltre_soglia else 0.0
    # loss or zero profit: no tax (never negative taxes)
    imposte = max(0.0, utile - contributi) * marg
    return {
        "contributi": contributi,
        "imposte": imposte,
        "costi": 0.0,
        "costo_totale": contributi + imposte,
        "netto": utile - contributi - imposte,
    }


def con_piva(
    utile,
    marg,
    gestione,
    costi,
    gs=GS_ALIQUOTA,
    com_aliq=COM_ALIQUOTA,
    com_min_reddito=COM_MINIMALE_REDDITO,
    com_min_contrib=COM_CONTRIBUTO_MINIMALE,
):
    reddito = utile - costi
    if gestione == "separata":
        contributi = gs * max(reddito, 0.0)
    elif gestione == "commercianti":
        contributi = com_min_contrib + com_aliq * max(reddito - com_min_reddito, 0.0)
    elif gestione == "nessuna":
        contributi = 0.0
    else:
        raise ValueError(gestione)
    # if costs exceed profit the income is negative: taxable base and taxes stay at zero
    imposte = max(0.0, reddito - contributi) * marg
    totale = contributi + imposte + costi
    return {
        "contributi": contributi,
        "imposte": imposte,
        "costi": costi,
        "costo_totale": totale,
        "netto": utile - totale,
    }


def r2(d):
    return {k: round(v, 2) for k, v in d.items()}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Compares the annual net income with and without an ordinary VAT number for an employee's extra income.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--utili",
        type=float,
        nargs="+",
        required=True,
        help="annual gross profits of the extra activity in EUR (revenue - expenses)",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        default=43.0,
        help="marginal IRPEF rate in %% given by the total income",
    )
    p.add_argument("--add-regionale", type=float, default=0.0, help="regional surtax in %%")
    p.add_argument("--add-comunale", type=float, default=0.0, help="municipal surtax in %%")
    p.add_argument("--commercialista", type=float, default=1500.0, help="annual accountant cost in EUR")
    p.add_argument("--pec", type=float, default=10.0, help="annual PEC cost in EUR")
    p.add_argument("--firma-digitale", type=float, default=25.0, help="annual digital signature cost in EUR")
    p.add_argument("--num-fatture", type=int, default=12, help="annual invoices subject to stamp duty")
    p.add_argument("--bollo", type=float, default=2.0, help="stamp duty per invoice in EUR")
    p.add_argument(
        "--diritto-camerale",
        type=float,
        default=0.0,
        help="annual chamber fee in EUR (business scenarios / Merchants only)",
    )
    p.add_argument("--gs-aliquota", type=float, default=GS_ALIQUOTA * 100, help="Separate Management rate in %%")
    p.add_argument("--com-aliquota", type=float, default=COM_ALIQUOTA * 100, help="Merchants' Management rate in %%")
    p.add_argument(
        "--com-minimale-reddito", type=float, default=COM_MINIMALE_REDDITO, help="minimum income for Merchants"
    )
    p.add_argument(
        "--com-contributo-minimale",
        type=float,
        default=COM_CONTRIBUTO_MINIMALE,
        help="annual contribution on the Merchants' minimum",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="output format")
    p.add_argument("--output", help="write the output to this file")
    return p


def main(argv=None) -> int:
    a = build_parser().parse_args(argv)
    numerici = {
        "--utili": a.utili,
        "--add-regionale": [a.add_regionale],
        "--add-comunale": [a.add_comunale],
        "--commercialista": [a.commercialista],
        "--pec": [a.pec],
        "--firma-digitale": [a.firma_digitale],
        "--bollo": [a.bollo],
        "--diritto-camerale": [a.diritto_camerale],
        "--gs-aliquota": [a.gs_aliquota],
        "--com-aliquota": [a.com_aliquota],
        "--com-minimale-reddito": [a.com_minimale_reddito],
        "--com-contributo-minimale": [a.com_contributo_minimale],
    }
    for nome, valori in numerici.items():
        if any(not math.isfinite(v) for v in valori):
            print(f"error: {nome} must be a finite number (no nan or inf)", file=sys.stderr)
            return 2
    if any(u < 0 for u in a.utili):
        print("error: profits must be >= 0", file=sys.stderr)
        return 2
    if a.add_regionale < 0 or a.add_comunale < 0:
        print("error: surtaxes must be >= 0", file=sys.stderr)
        return 2
    for nome in (
        "--commercialista",
        "--pec",
        "--firma-digitale",
        "--bollo",
        "--diritto-camerale",
        "--gs-aliquota",
        "--com-aliquota",
        "--com-minimale-reddito",
        "--com-contributo-minimale",
    ):
        if any(v < 0 for v in numerici[nome]):
            print(f"error: {nome} must be >= 0", file=sys.stderr)
            return 2
    marg = IRPEF[a.aliquota_marginale] + (a.add_regionale + a.add_comunale) / 100
    bolli = a.num_fatture * a.bollo
    base_fissi = bolli + a.pec + a.firma_digitale + a.commercialista
    gs = a.gs_aliquota / 100
    risultati = []
    for u in a.utili:
        oggi = senza_piva(u, marg)
        scenari = [("Today (occasional)", oggi)]
        if u > SOGLIA_OCCASIONALE:
            scenari.append(("Today + Separate Mgmt above 5,000", senza_piva(u, marg, True, gs)))
        scenari.append(("VAT no. + Separate Mgmt", con_piva(u, marg, "separata", base_fissi, gs)))
        scenari.append(
            (
                "VAT no. + Merchants",
                con_piva(
                    u,
                    marg,
                    "commercianti",
                    base_fissi + a.diritto_camerale,
                    com_aliq=a.com_aliquota / 100,
                    com_min_reddito=a.com_minimale_reddito,
                    com_min_contrib=a.com_contributo_minimale,
                ),
            )
        )
        scenari.append(
            ("VAT no. business, no contributions", con_piva(u, marg, "nessuna", base_fissi + a.diritto_camerale))
        )
        for nome, r in scenari:
            risultati.append(
                {"utile": u, "scenario": nome, **r2(r), "differenza_vs_oggi": round(oggi["netto"] - r["netto"], 2)}
            )
    if a.format == "json":
        text = json.dumps(
            {"aliquota_marginale_totale": round(marg, 4), "risultati": risultati}, indent=2, ensure_ascii=False
        )
    else:
        lines = [
            (
                f"Total marginal rate {marg * 100:.2f}% | VAT no. management costs {base_fissi:.2f} EUR "
                f"(+ chamber fee {a.diritto_camerale:.2f} in business scenarios)"
            ),
            (
                f"{'Profit':>9} | {'Scenario':<32} | {'Contributions':>13} | {'Taxes':>10} | {'Costs':>10} | "
                f"{'Total cost':>10} | {'Net':>10} | {'Diff. today':>10}"
            ),
        ]
        for r in risultati:
            lines.append(
                f"{r['utile']:9.2f} | {r['scenario']:<32} | {r['contributi']:13.2f} | {r['imposte']:10.2f} | "
                f"{r['costi']:10.2f} | {r['costo_totale']:10.2f} | {r['netto']:10.2f} | {r['differenza_vs_oggi']:10.2f}"
            )
        lines.append("Indicative result: verify with INPS/accountant.")
        text = "\n".join(lines)
    if a.output:
        try:
            write_output(text, a.output)
        except OSError as exc:
            print(f"error: cannot write {a.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {a.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
