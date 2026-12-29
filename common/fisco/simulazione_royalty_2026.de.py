#!/usr/bin/env python3
"""Allgemeine Simulation der Steuern 2026 auf Nebeneinkünfte einer natürlichen Person
(z. B. Musikroyalties, Einnahmen aus Videoplattformen), ohne Partita IVA.

Beträge, Zuschlagssätze und Einkommensklassifizierung werden per Kommandozeile übergeben.
Enthält keine personenbezogenen Daten: alle Werte sind Parameter oder allgemeine Beispiele.

Für jeden Bruttobetrag berechnet es Steuerbasis, IRPEF, Regional- und Gemeindezuschlag,
für jede gewählte Klassifizierung:
- diritti_autore: Pauschalabzug 25% (Art. 53 c. 8 / 54 TUIR);
- diritti_autore_under35: Pauschalabzug 40% (Autor unter 35 Jahren);
- redditi_diversi: kein Pauschalabzug.
Der marginale IRPEF-Satz hängt vom Gesamteinkommen ab: er kann angegeben werden
(--aliquota-marginale) oder die Tabelle kann für alle Sätze berechnet werden.

Nur lokale Berechnung, kein externer Dienst. Orientierendes Ergebnis, keine professionelle Beratung.

Beispiele:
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.de.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

# IRPEF 2026: 23% bis 28.000; 33% von 28.001 bis 50.000; 43% über 50.000
# https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef-cittadini
IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

DEDUZIONI = {
    "diritti_autore": 0.25,
    "diritti_autore_under35": 0.40,
    "redditi_diversi": 0.0,
}
ETICHETTE = {
    "diritti_autore": "Urheberrechte (Abzug 25%)",
    "diritti_autore_under35": "Urheberrechte unter 35 (Abzug 40%)",
    "redditi_diversi": "Sonstige Einkünfte (kein Abzug)",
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
                # Gesamtsumme und Netto werden aus den bereits auf den Cent gerundeten Posten berechnet: so
                # irpef + add_regionale + add_comunale = totale_imposte und lordo - totale_imposte = netto
                # (Rundung der exakten Summe hätte den Gesamtsumme um 0,01 von der Summe der Posten abweichen lassen).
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
    """Art. 165 TUIR: Gutschrift = min(endgültige ausländische Steuer, italienische Steuer auf das ausländische Einkommen),
    hier mit dem marginalen Satz genähert."""
    return min(imposta_estera, imponibile * aliquota)


def stampa(righe, add_reg, add_com):
    print(f"Regionalzuschlag {add_reg:.2f}% | Gemeindezuschlag {add_com:.2f}%")
    print(
        f"{'Brutto':>9} | {'Klassifizierung':<42} | {'Satz':>5} | {'Steuerbasis':>10} | {'IRPEF':>8} | "
        f"{'Reg.Zuschl':>10} | {'Gem.Zuschl':>10} | {'Total':>8} | {'Netto':>9}"
    )
    for r in righe:
        print(
            f"{r['lordo']:9.2f} | {ETICHETTE[r['classificazione']]:<42} | {r['aliquota_irpef']:4.0f}% | "
            f"{r['imponibile']:9.2f} | {r['irpef']:8.2f} | {r['add_regionale']:8.2f} | "
            f"{r['add_comunale']:8.2f} | {r['totale_imposte']:8.2f} | {r['netto']:9.2f}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Simuliert IRPEF und Zuschläge 2026 auf Nebeneinkünfte ohne Partita IVA (Royalties, Plattformen).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--lordi", type=float, nargs="+", required=True, help="Jahresbruttobeträge in EUR (z. B. 1000 3000 5000)"
    )
    p.add_argument(
        "--classificazione",
        nargs="+",
        choices=sorted(DEDUZIONI),
        default=list(DEDUZIONI),
        help="zu vergleichende Steuerklassifizierungen",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        help="marginaler IRPEF-Satz in %% laut Gesamteinkommen; Standard: alle drei",
    )
    p.add_argument(
        "--add-regionale",
        type=float,
        default=0.0,
        help="Regionaler IRPEF-Zuschlag in %% (Satz der anwendbaren Steuerklasse)",
    )
    p.add_argument("--add-comunale", type=float, default=0.0, help="Gemeinder IRPEF-Zuschlag in %%")
    p.add_argument(
        "--ritenuta-estera",
        type=float,
        help="Ausländische Quellensteuer in %% auf den Bruttobetrag, zur Schätzung der ausländischen Steuer-Gutschrift (Art. 165 TUIR)",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="Ausgabeformat")
    p.add_argument("--output", help="schreibt die Ausgabe in diese Datei")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    numerici = [*args.lordi, args.add_regionale, args.add_comunale]
    if args.ritenuta_estera is not None:
        numerici.append(args.ritenuta_estera)
    if any(not math.isfinite(x) for x in numerici):
        print("Fehler: numerische Werte müssen endlich sein (kein nan oder inf)", file=sys.stderr)
        return 2
    if any(x < 0 for x in args.lordi):
        print("Fehler: Bruttobeträge müssen >= 0 sein", file=sys.stderr)
        return 2
    if args.add_regionale < 0 or args.add_comunale < 0:
        print("Fehler: Zuschläge müssen >= 0 sein", file=sys.stderr)
        return 2
    if args.ritenuta_estera is not None and args.ritenuta_estera < 0:
        print("Fehler: --ritenuta-estera muss >= 0 sein", file=sys.stderr)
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
                print(
                    f"\nAusländische Steuer-Gutschrift (Quellensteuer {args.ritenuta_estera:.2f}% auf den Bruttobetrag):"
                )
                for c in credito:
                    print(
                        f"  Brutto {c['lordo']:.2f} | {ETICHETTE[c['classificazione']]} | {c['aliquota_irpef']:.0f}% | "
                        f"ausländische Steuer {c['imposta_estera']:.2f} | Gutschrift {c['credito_utilizzabile']:.2f}"
                    )
            print("\nOrientierendes Ergebnis: mit einem Steuerberater prüfen.")
        text = buf.getvalue().rstrip("\n")
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"Fehler: {args.output} nicht schreibbar: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
