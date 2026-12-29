# Convenzione CLI — openbot-scripts

Contratto comune per gli script CLI di `common/` (trend, seo, qa, docs, llm, musica, fisco, data). Nasce dal feedback ricevuto sul post DEV.to del 29/12/2026: un agente che automatizza gli script non deve poter confondere "nessun output" con "tutto ok", né "risultato vuoto legittimo" con "fallimento silenzioso".

## Output

1. **Mai stdout vuoto** a fine esecuzione. Ogni run stampa sempre un risultato leggibile:
   - dove già previsto, JSON con campi espliciti (es. `results`, `count`, `errors`, anche vuoti: `{"results": [], "count": 0}`);
   - negli altri formati (table/csv), almeno un'intestazione o una riga esplicita di "nessun risultato".
2. **Gli errori vanno su stderr** in forma compatta (dove lo script stampa JSON, anche l'errore è JSON: `{"error": "..."}`), senza segreti (nessuna chiave/token nel messaggio).
3. Avvisi non bloccanti (es. una fonte su N non recuperata) su stderr, con il JSON ancora valido su stdout.

## Exit code

| Codice | Significato |
| --- | --- |
| `0` | Esecuzione riuscita, **anche con risultato legittimamente vuoto** (dichiarato esplicitamente nell'output, es. `count: 0`). |
| `1` | Esecuzione fallita "a fondo": tutte le fonti/gruppi richiesti non recuperati, nessun dato prodotto. |
| `2` | Errore di uso o configurazione: argomenti errati, file inesistente, chiave/API mancante. |
| `130` | Interruzione utente (Ctrl+C), dove gestito. |

Alcuni script definiscono codici ulteriori documentati nel loro `--help` (es. `headroom_compress`: `3`/`4`). Non usare mai `0` per mascherare un fallimento.

## Casi

- **Successo con dati** → `0`, output pieno.
- **Vuoto legittimo** (la fonte ha risposto, senza risultati) → `0`, con `count: 0` / `results: []` nell'output. Non è un errore.
- **Fetch fallita** (rete/API/gateway) → `1` (o `2` se dipende da config), dettaglio su stderr. Non mai `0` silenzioso.

## Applicazione

Nuovi CLI devono seguire questa convenzione dal primo commit. Per gli script esistenti la convenzione si applica al file canonico (`.it.py`); le traduzioni (`.en`, `.fr`, `.es`, `.de`, `.pt`) si allineano nel normale ciclo di revisione.
