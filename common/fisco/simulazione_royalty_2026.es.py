#!/usr/bin/env python3
"""Simulación genérica de los impuestos 2026 sobre ingresos extra de una persona física
(p. ej. royalties musicales, ingresos de plataformas de vídeo), sin Partita IVA.

Los importes, los tipos de los recargos y la clasificación del ingreso se pasan desde la línea de comandos.
No contiene datos personales: todos los valores son parámetros o ejemplos genéricos.

Para cada importe bruto calcula la base imponible, IRPEF, recargo regional y comunal,
para cada clasificación elegida:
- diritti_autore: deducción forfaitaria 25% (art. 53 c. 8 / 54 TUIR);
- diritti_autore_under35: deducción forfaitaria 40% (autor con menos de 35 años);
- redditi_diversi: ninguna deducción forfaitaria.
El tipo marginal IRPEF depende del ingreso total: se puede indicar
(--aliquota-marginale) o calcular la tabla para todos los tipos.

Solo cálculo local, ningún servicio externo. Resultado indicativo, no es un asesoramiento.

Ejemplos:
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.es.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

# IRPEF 2026: 23% hasta 28.000; 33% de 28.001 a 50.000; 43% por encima de 50.000
# https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef-cittadini
IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

DEDUZIONI = {
    "diritti_autore": 0.25,
    "diritti_autore_under35": 0.40,
    "redditi_diversi": 0.0,
}
ETICHETTE = {
    "diritti_autore": "Derechos de autor (deducción 25%)",
    "diritti_autore_under35": "Derechos de autor menores de 35 (deducción 40%)",
    "redditi_diversi": "Otros ingresos (sin deducción)",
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
                # el total y el neto se calculan a partir de las partidas ya redondeadas al céntimo: así
                # irpef + add_regionale + add_comunale = totale_imposte y lordo - totale_imposte = netto
                # (redondeando la suma exacta el total podía diferir en 0,01 de la suma de las partidas).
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
    """Art. 165 TUIR: crédito = min(impuesto extranjero definitivo, impuesto italiano sobre el ingreso extranjero),
    aquí aproximado con el tipo marginal."""
    return min(imposta_estera, imponibile * aliquota)


def stampa(righe, add_reg, add_com):
    print(f"Recargo regional {add_reg:.2f}% | recargo comunal {add_com:.2f}%")
    print(
        f"{'Bruto':>9} | {'Clasificación':<42} | {'Tipo':>5} | {'Imponible':>9} | {'IRPEF':>8} | "
        f"{'Rec.reg':>8} | {'Rec.com':>8} | {'Total':>8} | {'Neto':>9}"
    )
    for r in righe:
        print(
            f"{r['lordo']:9.2f} | {ETICHETTE[r['classificazione']]:<42} | {r['aliquota_irpef']:4.0f}% | "
            f"{r['imponibile']:9.2f} | {r['irpef']:8.2f} | {r['add_regionale']:8.2f} | "
            f"{r['add_comunale']:8.2f} | {r['totale_imposte']:8.2f} | {r['netto']:9.2f}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Simula IRPEF y recargos 2026 sobre ingresos extra sin Partita IVA (royalties, plataformas).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--lordi", type=float, nargs="+", required=True, help="importes brutos anuales en EUR (p. ej. 1000 3000 5000)"
    )
    p.add_argument(
        "--classificazione",
        nargs="+",
        choices=sorted(DEDUZIONI),
        default=list(DEDUZIONI),
        help="clasificaciones fiscales a comparar",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        help="tipo marginal IRPEF en %% dado por el ingreso total; defecto: los tres",
    )
    p.add_argument(
        "--add-regionale",
        type=float,
        default=0.0,
        help="recargo regional IRPEF en %% (tipo del tramo aplicable)",
    )
    p.add_argument("--add-comunale", type=float, default=0.0, help="recargo comunal IRPEF en %%")
    p.add_argument(
        "--ritenuta-estera",
        type=float,
        help="retención extranjera en %% sobre el bruto, para estimar el crédito fiscal extranjero (art. 165 TUIR)",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="formato de salida")
    p.add_argument("--output", help="escribe la salida en este archivo")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    numerici = [*args.lordi, args.add_regionale, args.add_comunale]
    if args.ritenuta_estera is not None:
        numerici.append(args.ritenuta_estera)
    if any(not math.isfinite(x) for x in numerici):
        print("error: los valores numéricos deben ser finitos (nada de nan o inf)", file=sys.stderr)
        return 2
    if any(x < 0 for x in args.lordi):
        print("error: los importes brutos deben ser >= 0", file=sys.stderr)
        return 2
    if args.add_regionale < 0 or args.add_comunale < 0:
        print("error: los recargos deben ser >= 0", file=sys.stderr)
        return 2
    if args.ritenuta_estera is not None and args.ritenuta_estera < 0:
        print("error: --ritenuta-estera debe ser >= 0", file=sys.stderr)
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
                print(f"\nCrédito de impuestos extranjeros (retención {args.ritenuta_estera:.2f}% sobre el bruto):")
                for c in credito:
                    print(
                        f"  bruto {c['lordo']:.2f} | {ETICHETTE[c['classificazione']]} | {c['aliquota_irpef']:.0f}% | "
                        f"impuesto extranjero {c['imposta_estera']:.2f} | crédito {c['credito_utilizzabile']:.2f}"
                    )
            print("\nResultado indicativo: verificar con un gestor.")
        text = buf.getvalue().rstrip("\n")
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"error: no se puede escribir {args.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
