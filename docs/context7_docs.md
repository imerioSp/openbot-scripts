# common/docs/context7_docs.it.py

**Scopo:** cerca una libreria pubblica su Context7 e ne scarica la documentazione aggiornata (utile per API di librerie pubbliche come Next.js, Zod, Pydantic).

## Dipendenze

- Python 3.10+ (solo libreria standard)
- Nessuna chiave obbligatoria: l'API pubblica funziona senza chiave
- `CONTEXT7_API_KEY` (facoltativa): inviata come Bearer per limiti più alti; non viene mai stampata

## Uso

```bash
python3 common/docs/context7_docs.it.py --library zod --topic schema
python3 common/docs/context7_docs.it.py --library-id /vercel/next.js --topic generateMetadata --tokens 3000
python3 common/docs/context7_docs.it.py --library pydantic --search-only
python3 common/docs/context7_docs.it.py --library react --json --output react-docs.json
python3 common/docs/context7_docs.it.py --library react --dry-run
```

### Parametri

| Parametro | Descrizione |
|---|---|
| `--library` / `-l` | nome della libreria da cercare (es. `zod`, `next.js`) |
| `--library-id` | id Context7 già noto (es. `/colinhacks/zod`) |
| `--topic` / `-t` | argomento su cui focalizzare la documentazione |
| `--tokens` | numero indicativo di token di documentazione |
| `--search-only` | mostra solo i risultati della ricerca libreria |
| `--json` | output JSON (id scelto, risultati ricerca, documentazione) |
| `--output` / `-o` | file di output (default stdout) |
| `--timeout` | timeout HTTP in secondi (default 30) |
| `--dry-run` | mostra gli URL che verrebbero chiamati senza chiamarli |

## Note

- Usa **solo per librerie e documentazione pubbliche**: nome e topic vengono inviati al servizio esterno Context7.
- Flusso: cerca la libreria (`/api/v2/libs/search`), sceglie il primo risultato (o usa `--library-id`), poi scarica il contesto (`/api/v2/context`).

## Exit code

- `0` ok
- `1` errore di rete/API o libreria non trovata
- `2` argomenti non validi
