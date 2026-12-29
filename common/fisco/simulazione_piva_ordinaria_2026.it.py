#!/usr/bin/env python3
"""Simulazione generica del costo annuo di una Partita IVA in regime ordinario (2026)
per un lavoratore dipendente che ha anche redditi extra, rispetto a restare senza P.IVA.

Non contiene dati personali: utili, aliquote, addizionali e costi si passano da riga di comando.

Ipotesi di calcolo (come nello script originale):
- il reddito da lavoro dipendente e' gia' nello scaglione marginale indicato, quindi i redditi
  extra sono tassati all'aliquota marginale (IRPEF + addizionali);
- senza P.IVA il reddito extra e' occasionale: nessuna deduzione dei costi di gestione e nessun
  contributo sotto 5.000 EUR; variante con Gestione Separata oltre 5.000 EUR;
- con P.IVA i costi di gestione (commercialista, PEC, firma, bolli, diritto camerale) sono deducibili;
  contributi INPS: Gestione Separata, Gestione Commercianti, oppure nessuno.

Solo calcolo locale. Risultato indicativo, non una consulenza.

Esempio:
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.it.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

# INPS 2026 (valori modificabili da CLI se cambiano)
# Gestione Separata, professionisti gia' assicurati presso altra forma obbligatoria: 24%
GS_ALIQUOTA = 0.24
# Gestione Commercianti: 24,48%; minimale 18.808 EUR; contributo sul minimale 4.611,64 EUR
COM_ALIQUOTA = 0.2448
COM_MINIMALE_REDDITO = 18808.00
COM_CONTRIBUTO_MINIMALE = 4611.64
SOGLIA_OCCASIONALE = 5000.0


def senza_piva(utile, marg, gs_oltre_soglia=False, gs=GS_ALIQUOTA):
    contributi = gs * max(utile - SOGLIA_OCCASIONALE, 0.0) if gs_oltre_soglia else 0.0
    # perdita o utile nullo: nessuna imposta (mai imposte negative)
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
    # se i costi superano l'utile il reddito e' negativo: imponibile e imposte restano a zero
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
        description="Confronta il netto annuo con e senza Partita IVA ordinaria per redditi extra di un dipendente.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--utili",
        type=float,
        nargs="+",
        required=True,
        help="utili lordi annui dell'attivita' extra in EUR (incassi - spese)",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        default=43.0,
        help="aliquota marginale IRPEF in %% data dal reddito complessivo",
    )
    p.add_argument("--add-regionale", type=float, default=0.0, help="addizionale regionale in %%")
    p.add_argument("--add-comunale", type=float, default=0.0, help="addizionale comunale in %%")
    p.add_argument("--commercialista", type=float, default=1500.0, help="costo annuo del commercialista in EUR")
    p.add_argument("--pec", type=float, default=10.0, help="costo annuo PEC in EUR")
    p.add_argument("--firma-digitale", type=float, default=25.0, help="costo annuo firma digitale in EUR")
    p.add_argument("--num-fatture", type=int, default=12, help="fatture annue soggette a bollo")
    p.add_argument("--bollo", type=float, default=2.0, help="bollo per fattura in EUR")
    p.add_argument(
        "--diritto-camerale",
        type=float,
        default=0.0,
        help="diritto camerale annuo in EUR (solo scenari d'impresa / Commercianti)",
    )
    p.add_argument("--gs-aliquota", type=float, default=GS_ALIQUOTA * 100, help="aliquota Gestione Separata in %%")
    p.add_argument(
        "--com-aliquota", type=float, default=COM_ALIQUOTA * 100, help="aliquota Gestione Commercianti in %%"
    )
    p.add_argument(
        "--com-minimale-reddito", type=float, default=COM_MINIMALE_REDDITO, help="reddito minimale Commercianti"
    )
    p.add_argument(
        "--com-contributo-minimale",
        type=float,
        default=COM_CONTRIBUTO_MINIMALE,
        help="contributo annuo sul minimale Commercianti",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="formato di output")
    p.add_argument("--output", help="scrive l'output in questo file")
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
            print(f"errore: {nome} deve essere un numero finito (niente nan o inf)", file=sys.stderr)
            return 2
    if any(u < 0 for u in a.utili):
        print("errore: gli utili devono essere >= 0", file=sys.stderr)
        return 2
    if a.add_regionale < 0 or a.add_comunale < 0:
        print("errore: le addizionali devono essere >= 0", file=sys.stderr)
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
            print(f"errore: {nome} deve essere >= 0", file=sys.stderr)
            return 2
    marg = IRPEF[a.aliquota_marginale] + (a.add_regionale + a.add_comunale) / 100
    bolli = a.num_fatture * a.bollo
    base_fissi = bolli + a.pec + a.firma_digitale + a.commercialista
    gs = a.gs_aliquota / 100
    risultati = []
    for u in a.utili:
        oggi = senza_piva(u, marg)
        scenari = [("Oggi (occasionale)", oggi)]
        if u > SOGLIA_OCCASIONALE:
            scenari.append(("Oggi + GS oltre 5.000", senza_piva(u, marg, True, gs)))
        scenari.append(("P.IVA + Gest. Separata", con_piva(u, marg, "separata", base_fissi, gs)))
        scenari.append(
            (
                "P.IVA + Commercianti",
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
            ("P.IVA impresa, senza contributi", con_piva(u, marg, "nessuna", base_fissi + a.diritto_camerale))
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
                f"Aliquota marginale totale {marg * 100:.2f}% | costi gestione P.IVA {base_fissi:.2f} EUR "
                f"(+ diritto camerale {a.diritto_camerale:.2f} negli scenari d'impresa)"
            ),
            (
                f"{'Utile':>9} | {'Scenario':<32} | {'Contributi':>10} | {'Imposte':>10} | {'Costi':>10} | "
                f"{'Costo tot.':>10} | {'Netto':>10} | {'Diff. oggi':>10}"
            ),
        ]
        for r in risultati:
            lines.append(
                f"{r['utile']:9.2f} | {r['scenario']:<32} | {r['contributi']:10.2f} | {r['imposte']:10.2f} | "
                f"{r['costi']:10.2f} | {r['costo_totale']:10.2f} | {r['netto']:10.2f} | {r['differenza_vs_oggi']:10.2f}"
            )
        lines.append("Risultato indicativo: verificare con INPS/commercialista.")
        text = "\n".join(lines)
    if a.output:
        try:
            write_output(text, a.output)
        except OSError as exc:
            print(f"errore: impossibile scrivere {a.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {a.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
