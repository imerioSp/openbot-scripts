#!/usr/bin/env python3
"""Generic simulation of 2026 taxes on an individual's extra income
(e.g. music royalties, video platform revenue), without a VAT number (Partita IVA).

Amounts, surtax rates and income classification are passed from the command line.
It contains no personal data: all values are parameters or generic examples.

For each gross amount it computes the taxable base, IRPEF, regional and municipal surtax,
for each chosen classification:
- diritti_autore: flat 25% deduction (art. 53 c. 8 / 54 TUIR);
- diritti_autore_under35: flat 40% deduction (author under 35 years old);
- redditi_diversi: no flat deduction.
The marginal IRPEF rate depends on the total income: it can be indicated
(--aliquota-marginale) or the table can be computed for all rates.

Local calculation only, no external service. Indicative result, not professional advice.

Examples:
  python3 fisco/simulazione_royalty_2026.py --lordi 1000 3000 5000 --add-regionale 1.73 --add-comunale 0.8
  python3 fisco/simulazione_royalty_2026.py --lordi 2000 --aliquota-marginale 33 --classificazione diritti_autore --format json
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

# IRPEF 2026: 23% up to 28,000; 33% from 28,001 to 50,000; 43% above 50,000
# https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef-cittadini
IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

DEDUZIONI = {
    "diritti_autore": 0.25,
    "diritti_autore_under35": 0.40,
    "redditi_diversi": 0.0,
}
ETICHETTE = {
    "diritti_autore": "Copyright (25% deduction)",
    "diritti_autore_under35": "Copyright under 35 (40% deduction)",
    "redditi_diversi": "Other income (no deduction)",
}


def simula(lordi, classi, aliquote, add_reg, add_com):
    righe = []
    for lordo in lordi:
        for cls in classi:
            imponibile = lordo * (1 - DEDUZIONI[cls])
            for aliq in aliquote:
                irpef = imponibile * IRPEF[aliq]
                reg = imponibile * add_reg / 100
                com = imponibile * add_com / 100
                # total and net computed from the items already rounded to the cent: so
                # irpef + add_regionale + add_comunale = totale_imposte and lordo - totale_imposte = netto
                # (rounding the exact sum could make the total differ by 0.01 from the sum of the items).
                irpef_r, reg_r, com_r = round(irpef, 2), round(reg, 2), round(com, 2)
                totale_r = round(irpef_r + reg_r + com_r, 2)
                righe.append(
                    {
                        "lordo": lordo,
                        "classificazione": cls,
                        "aliquota_irpef": aliq,
                        "imponibile": round(imponibile, 2),
                        "irpef": irpef_r,
                        "add_regionale": reg_r,
                        "add_comunale": com_r,
                        "totale_imposte": totale_r,
                        "netto": round(lordo - totale_r, 2),
                    }
                )
    return righe


def credito_estero(imponibile, imposta_estera, aliquota):
    """Art. 165 TUIR: credit = min(final foreign tax, Italian tax on the foreign income),
    here approximated with the marginal rate."""
    return min(imposta_estera, imponibile * aliquota)


def stampa(righe, add_reg, add_com):
    print(f"Regional surtax {add_reg:.2f}% | municipal surtax {add_com:.2f}%")
    print(
        f"{'Gross':>9} | {'Classification':<42} | {'Rate':>5} | {'Taxable':>9} | {'IRPEF':>8} | "
        f"{'Reg.tax':>8} | {'Com.tax':>8} | {'Total':>8} | {'Net':>9}"
    )
    for r in righe:
        print(
            f"{r['lordo']:9.2f} | {ETICHETTE[r['classificazione']]:<42} | {r['aliquota_irpef']:4.0f}% | "
            f"{r['imponibile']:9.2f} | {r['irpef']:8.2f} | {r['add_regionale']:8.2f} | "
            f"{r['add_comunale']:8.2f} | {r['totale_imposte']:8.2f} | {r['netto']:9.2f}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Simulates 2026 IRPEF and surtaxes on extra income without a VAT number (royalties, platforms).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--lordi", type=float, nargs="+", required=True, help="annual gross amounts in EUR (e.g. 1000 3000 5000)"
    )
    p.add_argument(
        "--classificazione",
        nargs="+",
        choices=sorted(DEDUZIONI),
        default=list(DEDUZIONI),
        help="tax classifications to compare",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        help="marginal IRPEF rate in %% given by the total income; default: all three",
    )
    p.add_argument(
        "--add-regionale",
        type=float,
        default=0.0,
        help="regional IRPEF surtax in %% (rate of the applicable bracket)",
    )
    p.add_argument("--add-comunale", type=float, default=0.0, help="municipal IRPEF surtax in %%")
    p.add_argument(
        "--ritenuta-estera",
        type=float,
        help="foreign withholding tax in %% on the gross amount, to estimate the foreign tax credit (art. 165 TUIR)",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="output format")
    p.add_argument("--output", help="write the output to this file")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    numerici = [*args.lordi, args.add_regionale, args.add_comunale]
    if args.ritenuta_estera is not None:
        numerici.append(args.ritenuta_estera)
    if any(not math.isfinite(x) for x in numerici):
        print("error: numeric values must be finite (no nan or inf)", file=sys.stderr)
        return 2
    if any(x < 0 for x in args.lordi):
        print("error: gross amounts must be >= 0", file=sys.stderr)
        return 2
    if args.add_regionale < 0 or args.add_comunale < 0:
        print("error: surtaxes must be >= 0", file=sys.stderr)
        return 2
    if args.ritenuta_estera is not None and args.ritenuta_estera < 0:
        print("error: --ritenuta-estera must be >= 0", file=sys.stderr)
        return 2
    aliquote = [args.aliquota_marginale] if args.aliquota_marginale else sorted(IRPEF)
    righe = simula(args.lordi, args.classificazione, aliquote, args.add_regionale, args.add_comunale)
    credito = None
    if args.ritenuta_estera is not None:
        credito = []
        for r in righe:
            estera = r["lordo"] * args.ritenuta_estera / 100
            credito.append(
                {
                    "lordo": r["lordo"],
                    "classificazione": r["classificazione"],
                    "aliquota_irpef": r["aliquota_irpef"],
                    "imposta_estera": round(estera, 2),
                    "credito_utilizzabile": round(
                        credito_estero(r["imponibile"], estera, IRPEF[r["aliquota_irpef"]]), 2
                    ),
                }
            )
    if args.format == "json":
        text = json.dumps({"righe": righe, "credito_estero": credito}, indent=2, ensure_ascii=False)
    else:
        import contextlib
        import io

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            stampa(righe, args.add_regionale, args.add_comunale)
            if credito:
                print(f"\nForeign tax credit (withholding {args.ritenuta_estera:.2f}% on gross):")
                for c in credito:
                    print(
                        f"  gross {c['lordo']:.2f} | {ETICHETTE[c['classificazione']]} | {c['aliquota_irpef']:.0f}% | "
                        f"foreign tax {c['imposta_estera']:.2f} | credit {c['credito_utilizzabile']:.2f}"
                    )
            print("\nIndicative result: verify with an accountant.")
        text = buf.getvalue().rstrip("\n")
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"error: cannot write {args.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
