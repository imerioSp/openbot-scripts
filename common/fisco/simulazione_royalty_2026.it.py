#!/usr/bin/env python3
"""Simulazione generica delle imposte 2026 su redditi extra di una persona fisica
(es. royalty musicali, ricavi da piattaforme video), senza Partita IVA.

Importi, aliquote
delle addizionali e classificazione del reddito si passano da riga di comando.
Non contiene dati personali: tutti i valori sono parametri o esempi generici.

Per ogni importo lordo calcola imponibile, IRPEF, addizionale regionale e comunale,
per ciascuna classificazione scelta:
- diritti_autore: deduzione forfettaria 25% (art. 53 c. 8 / 54 TUIR);
- diritti_autore_under35: deduzione forfettaria 40% (autore con meno di 35 anni);
- redditi_diversi: nessuna deduzione forfettaria.
L'aliquota marginale IRPEF dipende dal reddito complessivo: si puo' indicare
(--aliquota-marginale) oppure calcolare la tabella per tutte le aliquote.

Solo calcolo locale, nessun servizio esterno. Risultato indicativo, non una consulenza.

Esempi:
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.it.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

# IRPEF 2026: 23% fino a 28.000; 33% da 28.001 a 50.000; 43% oltre 50.000
# https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef-cittadini
IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

DEDUZIONI = {
    "diritti_autore": 0.25,
    "diritti_autore_under35": 0.40,
    "redditi_diversi": 0.0,
}
ETICHETTE = {
    "diritti_autore": "Diritti d'autore (deduzione 25%)",
    "diritti_autore_under35": "Diritti d'autore under 35 (deduzione 40%)",
    "redditi_diversi": "Redditi diversi (nessuna deduzione)",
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
                # totale e netto calcolati dalle voci gia' arrotondate al centesimo: cosi'
                # irpef + add_regionale + add_comunale = totale_imposte e lordo - totale_imposte = netto
                # (arrotondando la somma esatta il totale poteva differire di 0,01 dalla somma delle voci).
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
    """Art. 165 TUIR: credito = min(imposta estera definitiva, imposta italiana sul reddito estero),
    qui approssimato con l'aliquota marginale."""
    return min(imposta_estera, imponibile * aliquota)


def stampa(righe, add_reg, add_com):
    print(f"Addizionale regionale {add_reg:.2f}% | addizionale comunale {add_com:.2f}%")
    print(
        f"{'Lordo':>9} | {'Classificazione':<42} | {'Aliq.':>5} | {'Imponib.':>9} | {'IRPEF':>8} | "
        f"{'Add.reg':>8} | {'Add.com':>8} | {'Totale':>8} | {'Netto':>9}"
    )
    for r in righe:
        print(
            f"{r['lordo']:9.2f} | {ETICHETTE[r['classificazione']]:<42} | {r['aliquota_irpef']:4.0f}% | "
            f"{r['imponibile']:9.2f} | {r['irpef']:8.2f} | {r['add_regionale']:8.2f} | "
            f"{r['add_comunale']:8.2f} | {r['totale_imposte']:8.2f} | {r['netto']:9.2f}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Simula IRPEF e addizionali 2026 su redditi extra senza Partita IVA (royalty, piattaforme).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--lordi", type=float, nargs="+", required=True, help="importi lordi annui in EUR (es. 1000 3000 5000)"
    )
    p.add_argument(
        "--classificazione",
        nargs="+",
        choices=sorted(DEDUZIONI),
        default=list(DEDUZIONI),
        help="classificazioni fiscali da confrontare",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        help="aliquota marginale IRPEF in %% data dal reddito complessivo; default: tutte e tre",
    )
    p.add_argument(
        "--add-regionale",
        type=float,
        default=0.0,
        help="addizionale regionale IRPEF in %% (aliquota dello scaglione applicabile)",
    )
    p.add_argument("--add-comunale", type=float, default=0.0, help="addizionale comunale IRPEF in %%")
    p.add_argument(
        "--ritenuta-estera",
        type=float,
        help="ritenuta estera in %% sul lordo, per stimare il credito d'imposta estero (art. 165 TUIR)",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="formato di output")
    p.add_argument("--output", help="scrive l'output in questo file")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    numerici = [*args.lordi, args.add_regionale, args.add_comunale]
    if args.ritenuta_estera is not None:
        numerici.append(args.ritenuta_estera)
    if any(not math.isfinite(x) for x in numerici):
        print("errore: i valori numerici devono essere finiti (niente nan o inf)", file=sys.stderr)
        return 2
    if any(x < 0 for x in args.lordi):
        print("errore: gli importi lordi devono essere >= 0", file=sys.stderr)
        return 2
    if args.add_regionale < 0 or args.add_comunale < 0:
        print("errore: le addizionali devono essere >= 0", file=sys.stderr)
        return 2
    if args.ritenuta_estera is not None and args.ritenuta_estera < 0:
        print("errore: --ritenuta-estera deve essere >= 0", file=sys.stderr)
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
                print(f"\nCredito imposte estere (ritenuta {args.ritenuta_estera:.2f}% sul lordo):")
                for c in credito:
                    print(
                        f"  lordo {c['lordo']:.2f} | {ETICHETTE[c['classificazione']]} | {c['aliquota_irpef']:.0f}% | "
                        f"imposta estera {c['imposta_estera']:.2f} | credito {c['credito_utilizzabile']:.2f}"
                    )
            print("\nRisultato indicativo: verificare con un commercialista.")
        text = buf.getvalue().rstrip("\n")
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"errore: impossibile scrivere {args.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
