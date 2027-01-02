#!/usr/bin/env python3
"""Simulation générique des impôts 2026 sur les revenus supplémentaires d'une personne physique
(ex. redevances musicales, revenus de plateformes vidéo), sans Partita IVA.

Les montants, les taux des suppléments et la classification du revenu sont passés en ligne de commande.
Ne contient aucune donnée personnelle : toutes les valeurs sont des paramètres ou des exemples génériques.

Pour chaque montant brut, il calcule la base imposable, l'IRPEF, les suppléments régional et communal,
pour chaque classification choisie :
- diritti_autore : déduction forfaitaire 25 % (art. 53 c. 8 / 54 TUIR) ;
- diritti_autore_under35 : déduction forfaitaire 40 % (auteur de moins de 35 ans) ;
- redditi_diversi : aucune déduction forfaitaire.
Le taux marginal IRPEF dépend du revenu global : il peut être indiqué
(--aliquota-marginale) ou le tableau peut être calculé pour tous les taux.

Calcul local uniquement, aucun service externe. Résultat indicatif, pas un conseil professionnel.

Exemples :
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
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.fr.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

# IRPEF 2026 : 23 % jusqu'à 28.000 ; 33 % de 28.001 à 50.000 ; 43 % au-delà de 50.000
# https://www.agenziaentrate.gov.it/portale/imposta-sul-reddito-delle-persone-fisiche-irpef-/aliquote-e-calcolo-dell-irpef-cittadini
IRPEF = {23.0: 0.23, 33.0: 0.33, 43.0: 0.43}

DEDUZIONI = {
    "diritti_autore": 0.25,
    "diritti_autore_under35": 0.40,
    "redditi_diversi": 0.0,
}
ETICHETTE = {
    "diritti_autore": "Droits d'auteur (déduction 25%)",
    "diritti_autore_under35": "Droits d'auteur moins de 35 ans (déduction 40%)",
    "redditi_diversi": "Revenus divers (aucune déduction)",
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
                # le total et le net sont calculés à partir des postes déjà arrondis au centime : ainsi
                # irpef + add_regionale + add_comunale = totale_imposte et lordo - totale_imposte = netto
                # (l'arrondi de la somme exacte pouvait faire différer le total de 0,01 de la somme des postes).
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
    """Art. 165 TUIR : crédit = min(impôt étranger définitif, impôt italien sur le revenu étranger),
    ici approché avec le taux marginal."""
    return min(imposta_estera, imponibile * aliquota)


def stampa(righe, add_reg, add_com):
    print(f"Supplément régional {add_reg:.2f}% | supplément communal {add_com:.2f}%")
    print(
        f"{'Brut':>9} | {'Classification':<42} | {'Taux':>5} | {'Imposable':>9} | {'IRPEF':>8} | "
        f"{'Sup.rég':>8} | {'Sup.com':>8} | {'Total':>8} | {'Net':>9}"
    )
    for r in righe:
        print(
            f"{r['lordo']:9.2f} | {ETICHETTE[r['classificazione']]:<42} | {r['aliquota_irpef']:4.0f}% | "
            f"{r['imponibile']:9.2f} | {r['irpef']:8.2f} | {r['add_regionale']:8.2f} | "
            f"{r['add_comunale']:8.2f} | {r['totale_imposte']:8.2f} | {r['netto']:9.2f}"
        )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Simule l'IRPEF et les suppléments 2026 sur des revenus supplémentaires sans Partita IVA (redevances, plateformes).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--lordi", type=float, nargs="+", required=True, help="montants bruts annuels en EUR (ex. 1000 3000 5000)"
    )
    p.add_argument(
        "--classificazione",
        nargs="+",
        choices=sorted(DEDUZIONI),
        default=list(DEDUZIONI),
        help="classifications fiscales à comparer",
    )
    p.add_argument(
        "--aliquota-marginale",
        type=float,
        choices=[23.0, 33.0, 43.0],
        help="taux marginal IRPEF en %% donné par le revenu global ; défaut : les trois",
    )
    p.add_argument(
        "--add-regionale",
        type=float,
        default=0.0,
        help="supplément régional IRPEF en %% (taux du tranche applicable)",
    )
    p.add_argument("--add-comunale", type=float, default=0.0, help="supplément communal IRPEF en %%")
    p.add_argument(
        "--ritenuta-estera",
        type=float,
        help="retenue d'impôt étrangère en %% sur le brut, pour estimer le crédit d'impôt étranger (art. 165 TUIR)",
    )
    p.add_argument("--format", choices=["table", "json"], default="table", help="format de sortie")
    p.add_argument("--output", help="écrit la sortie dans ce fichier")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    numerici = [*args.lordi, args.add_regionale, args.add_comunale]
    if args.ritenuta_estera is not None:
        numerici.append(args.ritenuta_estera)
    if any(not math.isfinite(x) for x in numerici):
        print("erreur : les valeurs numériques doivent être finies (pas de nan ou inf)", file=sys.stderr)
        return 2
    if any(x < 0 for x in args.lordi):
        print("erreur : les montants bruts doivent être >= 0", file=sys.stderr)
        return 2
    if args.add_regionale < 0 or args.add_comunale < 0:
        print("erreur : les suppléments doivent être >= 0", file=sys.stderr)
        return 2
    if args.ritenuta_estera is not None and args.ritenuta_estera < 0:
        print("erreur : --ritenuta-estera doit être >= 0", file=sys.stderr)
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
                print(f"\nCrédit d'impôt étranger (retenue {args.ritenuta_estera:.2f}% sur le brut) :")
                for c in credito:
                    print(
                        f"  brut {c['lordo']:.2f} | {ETICHETTE[c['classificazione']]} | {c['aliquota_irpef']:.0f}% | "
                        f"impôt étranger {c['imposta_estera']:.2f} | crédit {c['credito_utilizzabile']:.2f}"
                    )
            print("\nRésultat indicatif : vérifier avec un comptable.")
        text = buf.getvalue().rstrip("\n")
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"erreur : impossible d'écrire {args.output} : {exc.strerror or exc}", file=sys.stderr)
            return 2
        print(f"OK {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
