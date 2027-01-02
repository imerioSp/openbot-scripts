#!/usr/bin/env python3
"""Simulação genérica dos impostos 2026 sobre rendimentos extra de uma pessoa física
(ex. royalties musicais, receitas de plataformas de vídeo), sem Partita IVA.

Os montantes, as alíquotas dos adicionais e a classificação do rendimento são passados pela linha de comandos.
Não contém dados pessoais: todos os valores são parâmetros ou exemplos genéricos.

Para cada montante bruto calcula a base tributável, IRPEF, adicionalidade regional e municipal,
para cada classificação escolhida:
- diritti_autore: dedução flat-rate 25% (art. 53 c. 8 / 54 TUIR);
- diritti_autore_under35: dedução flat-rate 40% (autor com menos de 35 anos);
- redditi_diversi: nenhuma dedução flat-rate.
A alíquota marginal IRPEF depende do rendimento total: pode ser indicada
(--aliquota-marginale) ou a tabela pode ser calculada para todas as alíquotas.

Apenas cálculo local, nenhum serviço externo. Resultado indicativo, não é um aconselhamento.

Exemplos:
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.pt.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

# IRPEF 2026: 23% até 28.000; 33% de 28.001 a 50.000; 43% acima de 50.000
# https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef-cittadini
IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

DEDUZIONI = {
    "diritti_autore": 0.25,
    "diritti_autore_under35": 0.40,
    "redditi_diversi": 0.0,
}
ETICHETTE = {
    "diritti_autore": "Direitos de autor (dedução 25%)",
    "diritti_autore_under35": "Direitos de autor menores de 35 (dedução 40%)",
    "redditi_diversi": "Rendimentos diversos (sem dedução)",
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
                # o total e o líquido são calculados a partir das rubricas já arredondadas ao cêntimo: assim
                # irpef + add_regionale + add_comunale = totale_imposte e lordo - totale_imposte = netto
                # (arredondando a soma exata o total poderia diferir 0,01 da soma das rubricas).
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
    """Art. 165 TUIR: crédito = min(imposto estrangeiro definitivo, imposto italiano sobre o rendimento estrangeiro),
    aqui aproximado com a alíquota marginal."""
    return min(imposta_estera, imponibile * aliquota)


def stampa(righe, add_reg, add_com):
    print(f"Adicionalidade regional {add_reg:.2f}% | adicionalidade municipal {add_com:.2f}%")
    print(
        f"{'Bruto':>9} | {'Classificação':<42} | {'Aliq.':>5} | {'Tributável':>9} | {'IRPEF':>8} | "
        f"{'Adic.reg':>8} | {'Adic.com':>8} | {'Total':>8} | {'Líquido':>9}"
    )
    for r in righe:
        print(
            f"{r['lordo']:9.2f} | {ETICHETTE[r['classificazione']]:<42} | {r['aliquota_irpef']:4.0f}% | "
            f"{r['imponibile']:9.2f} | {r['irpef']:8.2f} | {r['add_regionale']:8.2f} | "
            f"{r['add_comunale']:8.2f} | {r['totale_imposte']:8.2f} | {r['netto']:9.2f}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Simula IRPEF e adicionalidades 2026 sobre rendimentos extra sem Partita IVA (royalties, plataformas).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--lordi", type=float, nargs="+", required=True, help="montantes brutos anuais em EUR (ex. 1000 3000 5000)"
    )
    p.add_argument(
        "--classificazione",
        nargs="+",
        choices=sorted(DEDUZIONI),
        default=list(DEDUZIONI),
        help="classificações fiscais a comparar",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        help="alíquota marginal IRPEF em %% dada pelo rendimento total; predefinição: todas as três",
    )
    p.add_argument(
        "--add-regionale",
        type=float,
        default=0.0,
        help="adicionalidade regional IRPEF em %% (alíquota do escalão aplicável)",
    )
    p.add_argument("--add-comunale", type=float, default=0.0, help="adicionalidade municipal IRPEF em %%")
    p.add_argument(
        "--ritenuta-estera",
        type=float,
        help="retenção estrangeira em %% sobre o bruto, para estimar o crédito fiscal estrangeiro (art. 165 TUIR)",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="formato de saída")
    p.add_argument("--output", help="escreve a saída neste ficheiro")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    numerici = [*args.lordi, args.add_regionale, args.add_comunale]
    if args.ritenuta_estera is not None:
        numerici.append(args.ritenuta_estera)
    if any(not math.isfinite(x) for x in numerici):
        print("erro: os valores numéricos devem ser finitos (nada de nan ou inf)", file=sys.stderr)
        return 2
    if any(x < 0 for x in args.lordi):
        print("erro: os montantes brutos devem ser >= 0", file=sys.stderr)
        return 2
    if args.add_regionale < 0 or args.add_comunale < 0:
        print("erro: as adicionalidades devem ser >= 0", file=sys.stderr)
        return 2
    if args.ritenuta_estera is not None and args.ritenuta_estera < 0:
        print("erro: --ritenuta-estera deve ser >= 0", file=sys.stderr)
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
                print(f"\nCrédito de impostos estrangeiros (retenção {args.ritenuta_estera:.2f}% sobre o bruto):")
                for c in credito:
                    print(
                        f"  bruto {c['lordo']:.2f} | {ETICHETTE[c['classificazione']]} | {c['aliquota_irpef']:.0f}% | "
                        f"imposto estrangeiro {c['imposta_estera']:.2f} | crédito {c['credito_utilizzabile']:.2f}"
                    )
            print("\nResultado indicativo: verificar com um contabilista.")
        text = buf.getvalue().rstrip("\n")
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"erro: impossível escrever {args.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
