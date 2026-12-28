# Script common/fisco/

Simulazioni fiscali 2026 generiche, solo calcolo locale, solo libreria standard. Risultati indicativi, da verificare con un commercialista. Negli esempi, su Windows usa `py` al posto di `python3`.

> **Avviso:** questi script fanno solo simulazioni indicative. Non sono consulenza fiscale né contabile e non sostituiscono il parere di un commercialista. Verifica sempre con un professionista prima di prendere decisioni tributarie.

**Variabili d'ambiente:** nessuna per entrambi gli script.

## common/fisco/simulazione_royalty_2026.it.py

**Cosa fa:** calcola IRPEF e addizionali su redditi extra senza P.IVA (royalty, piattaforme) per diritti d'autore (deduzione forfettaria 25%, o 40% under 35) e redditi diversi. `--ritenuta-estera` stima il credito d'imposta estero (art. 165 TUIR).

| Parametro | Descrizione | Default |
|---|---|---|
| `--lordi LORDI [LORDI ...]` | importi lordi annui in EUR | obbligatorio |
| `--classificazione {...}` | una o più tra `diritti_autore`, `diritti_autore_under35`, `redditi_diversi` | tutte e tre |
| `--aliquota-marginale {23.0,33.0,43.0}` | aliquota marginale IRPEF in % | tutte e tre |
| `--add-regionale ADD_REGIONALE` | addizionale regionale in % | 0.0 |
| `--add-comunale ADD_COMUNALE` | addizionale comunale in % | 0.0 |
| `--ritenuta-estera RITENUTA_ESTERA` | ritenuta estera in % sul lordo (≥ 0) | — |
| `--format {table,json}` | formato di output | table |
| `--output OUTPUT` | scrive l'output su file (crea le cartelle mancanti) | stdout |
| `-h`, `--help` | aiuto | — |

```bash
python3 common/fisco/simulazione_royalty_2026.it.py --lordi 1000 3000 5000 --add-regionale 1.73 --add-comunale 0.8
python3 common/fisco/simulazione_royalty_2026.it.py --lordi 2000 --aliquota-marginale 33 --classificazione diritti_autore --format json --output out/royalty.json
```

Output di esempio:

```text
Addizionale regionale 0.00% | addizionale comunale 0.00%
    Lordo | Classificazione                            | Aliq. |  Imponib. |    IRPEF |  Add.reg |  Add.com |   Totale |     Netto
  1000.00 | Diritti d'autore (deduzione 25%)           |   33% |    750.00 |   247.50 |     0.00 |     0.00 |   247.50 |    752.50

Risultato indicativo: verificare con un commercialista.
```

Exit code: `0` ok; `2` errore (importi, addizionali o ritenuta estera negativi, argomenti non validi, output non scrivibile). `totale_imposte` e' la somma di IRPEF e addizionali gia' arrotondati al centesimo, e `netto` = lordo - `totale_imposte`: le colonne tornano sempre, senza differenze di 0,01.

## common/fisco/simulazione_piva_ordinaria_2026.it.py

**Cosa fa:** confronta il netto annuo di un dipendente con redditi extra restando senza P.IVA oppure aprendo una P.IVA ordinaria (Gestione Separata, Commercianti o senza contributi). Se i costi superano l'utile, imponibile e imposte degli scenari P.IVA restano a zero (mai imposte negative); il netto può essere negativo perché i costi restano dovuti.

| Parametro | Descrizione | Default |
|---|---|---|
| `--utili UTILI [UTILI ...]` | utili lordi annui dell'attività extra in EUR (≥ 0) | obbligatorio |
| `--aliquota-marginale {23.0,33.0,43.0}` | aliquota marginale IRPEF in % | 43.0 |
| `--add-regionale ADD_REGIONALE` | addizionale regionale in % | 0.0 |
| `--add-comunale ADD_COMUNALE` | addizionale comunale in % | 0.0 |
| `--commercialista COMMERCIALISTA` | costo annuo commercialista in EUR | 1500.0 |
| `--pec PEC` | costo annuo PEC in EUR | 10.0 |
| `--firma-digitale FIRMA_DIGITALE` | costo annuo firma digitale in EUR | 25.0 |
| `--num-fatture NUM_FATTURE` | fatture annue soggette a bollo | 12 |
| `--bollo BOLLO` | bollo per fattura in EUR | 2.0 |
| `--diritto-camerale DIRITTO_CAMERALE` | diritto camerale annuo in EUR | 0.0 |
| `--gs-aliquota GS_ALIQUOTA` | aliquota Gestione Separata in % | 24.0 |
| `--com-aliquota COM_ALIQUOTA` | aliquota Gestione Commercianti in % | 24.48 |
| `--com-minimale-reddito COM_MINIMALE_REDDITO` | reddito minimale Commercianti | 18808.0 |
| `--com-contributo-minimale COM_CONTRIBUTO_MINIMALE` | contributo annuo sul minimale | 4611.64 |
| `--format {table,json}` | formato di output | table |
| `--output OUTPUT` | scrive l'output su file (crea le cartelle mancanti) | stdout |
| `-h`, `--help` | aiuto | — |

```bash
python3 common/fisco/simulazione_piva_ordinaria_2026.it.py --utili 3000 5000 10000 --aliquota-marginale 43 --add-regionale 1.73 --add-comunale 0.8 --commercialista 1500
python3 common/fisco/simulazione_piva_ordinaria_2026.it.py --utili 500 --format json
```

Output di esempio:

```text
Aliquota marginale totale 43.00% | costi gestione P.IVA 1559.00 EUR (+ diritto camerale 0.00 negli scenari d'impresa)
    Utile | Scenario                         | Contributi |    Imposte |      Costi | Costo tot. |      Netto | Diff. oggi
  3000.00 | Oggi (occasionale)               |       0.00 |    1290.00 |       0.00 |    1290.00 |    1710.00 |       0.00
```

Exit code: `0` ok; `2` errore (utili negativi, argomenti non validi, output non scrivibile).
