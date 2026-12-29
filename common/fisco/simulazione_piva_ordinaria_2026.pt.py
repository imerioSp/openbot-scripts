#!/usr/bin/env python3
"""Simulação genérica do custo anual de uma Partita IVA em regime ordinário (2026)
para um trabalhador dependente que também tem rendimentos extra, em comparação com ficar sem Partita IVA.

Não contém dados pessoais: lucros, alíquotas, adicionalidades e custos são passados pela linha de comandos.

Pressupostos de cálculo (como no script original):
- o rendimento de trabalho dependente já está no escalão marginal indicado, pelo que os rendimentos
  extra são tributados à alíquota marginal (IRPEF + adicionalidades);
- sem Partita IVA o rendimento extra é ocasional: sem dedução dos custos de gestão e sem
  contribuição abaixo de 5.000 EUR; variante com Gestione Separata acima de 5.000 EUR;
- com Partita IVA os custos de gestão (contabilista, PEC, assinatura digital, selos, direito camerale)
  são dedutíveis; contribuições INPS: Gestione Separata, Gestione Commercianti, ou nenhuma.

Apenas cálculo local. Resultado indicativo, não é um aconselhamento.

Exemplo:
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.pt.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

# INPS 2026 (valores alteráveis pela CLI se mudarem)
# Gestione Separata, profissionais já segurados noutra forma obrigatória: 24%
GS_ALIQUOTA = 0.24
# Gestione Commercianti: 24,48%; mínimo 18.808 EUR; contribuição sobre o mínimo 4.611,64 EUR
COM_ALIQUOTA = 0.2448
COM_MINIMALE_REDDITO = 18808.00
COM_CONTRIBUTO_MINIMALE = 4611.64
SOGLIA_OCCASIONALE = 5000.0


def senza_piva(utile, marg, gs_oltre_soglia=False, gs=GS_ALIQUOTA):
    contributi = gs * max(utile - SOGLIA_OCCASIONALE, 0.0) if gs_oltre_soglia else 0.0
    # perda ou lucro nulo: nenhum imposto (nunca impostos negativos)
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
    # se os custos superam o lucro o rendimento é negativo: base tributável e impostos continuam a zero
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
        description="Compara o líquido anual com e sem Partita IVA ordinária para rendimentos extra de um dependente.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--utili",
        type=float,
        nargs="+",
        required=True,
        help="lucros brutos anuais da atividade extra em EUR (receitas - despesas)",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        default=43.0,
        help="alíquota marginal IRPEF em %% dada pelo rendimento total",
    )
    p.add_argument("--add-regionale", type=float, default=0.0, help="adicionalidade regional em %%")
    p.add_argument("--add-comunale", type=float, default=0.0, help="adicionalidade municipal em %%")
    p.add_argument("--commercialista", type=float, default=1500.0, help="custo anual do contabilista em EUR")
    p.add_argument("--pec", type=float, default=10.0, help="custo anual da PEC em EUR")
    p.add_argument("--firma-digitale", type=float, default=25.0, help="custo anual da assinatura digital em EUR")
    p.add_argument("--num-fatture", type=int, default=12, help="faturas anuais sujeitas a selo")
    p.add_argument("--bollo", type=float, default=2.0, help="selo por fatura em EUR")
    p.add_argument(
        "--diritto-camerale",
        type=float,
        default=0.0,
        help="direito camerale anual em EUR (apenas cenários de empresa / Commercianti)",
    )
    p.add_argument("--gs-aliquota", type=float, default=GS_ALIQUOTA * 100, help="alíquota Gestione Separata em %%")
    p.add_argument(
        "--com-aliquota", type=float, default=COM_ALIQUOTA * 100, help="alíquota Gestione Commercianti em %%"
    )
    p.add_argument(
        "--com-minimale-reddito", type=float, default=COM_MINIMALE_REDDITO, help="rendimento mínimo Commercianti"
    )
    p.add_argument(
        "--com-contributo-minimale",
        type=float,
        default=COM_CONTRIBUTO_MINIMALE,
        help="contribuição anual sobre o mínimo Commercianti",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="formato de saída")
    p.add_argument("--output", help="escreve a saída neste ficheiro")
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
            print(f"erro: {nome} deve ser um número finito (nada de nan ou inf)", file=sys.stderr)
            return 2
    if any(u < 0 for u in a.utili):
        print("erro: os lucros devem ser >= 0", file=sys.stderr)
        return 2
    if a.add_regionale < 0 or a.add_comunale < 0:
        print("erro: as adicionalidades devem ser >= 0", file=sys.stderr)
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
            print(f"erro: {nome} deve ser >= 0", file=sys.stderr)
            return 2
    marg = IRPEF[a.aliquota_marginale] + (a.add_regionale + a.add_comunale) / 100
    bolli = a.num_fatture * a.bollo
    base_fissi = bolli + a.pec + a.firma_digitale + a.commercialista
    gs = a.gs_aliquota / 100
    risultati = []
    for u in a.utili:
        oggi = senza_piva(u, marg)
        scenari = [("Hoje (ocasional)", oggi)]
        if u > SOGLIA_OCCASIONALE:
            scenari.append(("Hoje + Gest. Separata acima de 5.000", senza_piva(u, marg, True, gs)))
        scenari.append(("Partita IVA + Gest. Separata", con_piva(u, marg, "separata", base_fissi, gs)))
        scenari.append(
            (
                "Partita IVA + Commercianti",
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
            ("Partita IVA empresa, sem contribuições", con_piva(u, marg, "nessuna", base_fissi + a.diritto_camerale))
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
                f"Alíquota marginal total {marg * 100:.2f}% | custos de gestão da Partita IVA {base_fissi:.2f} EUR "
                f"(+ direito camerale {a.diritto_camerale:.2f} nos cenários de empresa)"
            ),
            (
                f"{'Lucro':>9} | {'Cenário':<32} | {'Contribuições':>14} | {'Impostos':>10} | {'Custos':>10} | "
                f"{'Custo tot.':>10} | {'Líquido':>10} | {'Diff. hoje':>10}"
            ),
        ]
        for r in risultati:
            lines.append(
                f"{r['utile']:9.2f} | {r['scenario']:<32} | {r['contributi']:14.2f} | {r['imposte']:10.2f} | "
                f"{r['costi']:10.2f} | {r['costo_totale']:10.2f} | {r['netto']:10.2f} | {r['differenza_vs_oggi']:10.2f}"
            )
        lines.append("Resultado indicativo: verificar com INPS/contabilista.")
        text = "\n".join(lines)
    if a.output:
        try:
            write_output(text, a.output)
        except OSError as exc:
            print(f"erro: impossível escrever {a.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {a.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
