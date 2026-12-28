# Script common/trend/

Negli esempi, su Windows usa `py` al posto di `python3`. Gli script si possono lanciare da qualsiasi cartella.

Tutti e tre gli export CSV neutralizzano la **CSV formula injection**: le celle testuali che iniziano con `=`, `+`, `-`, `@`, tabulazione o ritorno a capo ricevono un apostrofo iniziale (i numeri negativi restano numeri).

## common/trend/youtube_trends.it.py

**Cosa fa:** `search` cerca video con la YouTube Data API v3; `suggest` mostra suggerimenti di ricerca YouTube (endpoint pubblico non ufficiale).

**Dipendenze:** `requests`.

| Variabile | Obbligatoria | Uso |
|---|---|---|
| `YOUTUBE_API_KEY` | per `search` | chiave API YouTube Data v3 |
| `YT_API_KEY` | alternativa | usata se `YOUTUBE_API_KEY` manca |

| Comando | Parametro | Descrizione | Default |
|---|---|---|---|
| `search` | `queries` | una o più query | — |
| `search` | `--queries-file` | file con una query per riga (`#` = commento) | — |
| `search` | `--limit` | risultati per query | 10 |
| `search` | `--order` | `relevance`, `date`, `viewCount`, `rating`, `title` | relevance |
| `search` | `--days` | solo video pubblicati negli ultimi N giorni | — |
| `search` | `--region` | codice paese ISO (es. IT) | — |
| `search` | `--language` | lingua preferita ISO 639-1 | — |
| `search` | `--duration` | `short`, `medium`, `long` | — |
| `suggest` | `queries`, `--queries-file` | query | — |
| `suggest` | `--language` | lingua dei suggerimenti | — |
| entrambi | `--format {table,json,csv}` | formato di output | table |
| entrambi | `--output` | file di output (crea le cartelle mancanti) | stdout |

```bash
python3 common/trend/youtube_trends.it.py search "phonk mix" --order viewCount --days 7 --limit 10
python3 common/trend/youtube_trends.it.py search --queries-file query.txt --order date --format csv --output out/risultati.csv
python3 common/trend/youtube_trends.it.py suggest "traduzione" --language it
```

Output di esempio (`search`, tabella): `2026-12-20 | Titolo del video | Nome canale | https://www.youtube.com/watch?v=...`

Exit code: `0` ok; `2` errore (chiave mancante, nessuna query, file query mancante, errore API, output non scrivibile).

## common/trend/google_trends.it.py

**Cosa fa:** confronta l'interesse di ricerca di più keyword (media, primo e ultimo quarto del periodo, massimo, variazione). Oltre 5 keyword divide in gruppi con la prima come riferimento.

**Dipendenze:** `pytrends`, `pandas` (extra `.[trends]`). pytrends usa endpoint non ufficiali e può ricevere 429.

**Variabili d'ambiente:** nessuna.

| Parametro | Descrizione | Default |
|---|---|---|
| `keywords` | keyword da confrontare | — |
| `--keywords-file` | file con una keyword per riga | — |
| `--timeframe` | periodo (es. `now 7-d`, `today 1-m`, `today 3-m`) | `now 7-d` |
| `--geo` | paese ISO (es. IT, US); vuoto = mondo | "" |
| `--property {,youtube,news,images,froogle}` | tipo di ricerca | web |
| `--language` | lingua interfaccia (hl) | it-IT |
| `--pause` | pausa tra richieste (s) | 3.0 |
| `--retries` | tentativi per richiesta | 3 |
| `--format {table,json,csv}` | formato di output | table |
| `--output` | file di output (crea le cartelle mancanti) | stdout |
| `-h`, `--help` | aiuto | — |

```bash
python3 common/trend/google_trends.it.py "keyword uno" "keyword due" --timeframe "now 7-d" --geo IT
python3 common/trend/google_trends.it.py --keywords-file keyword.txt --property youtube --format csv --output out/gt.csv
```

Output di esempio: `keyword uno                    media   42.3 | inizio   30.1 | fine   55.0 | max 100 | var 1.83`

Exit code: `0` risultati trovati; `1` nessun risultato; `2` errore (nessuna keyword, file mancante, pytrends non installato, output non scrivibile).

## common/trend/collect_public_feeds.it.py

**Cosa fa:** raccoglie novità recenti da Hacker News, GitHub, Reddit e feed RSS/Atom, con anti-duplicati tramite file di stato. Le fonti vengono interrogate in parallelo.

**Dipendenze:** solo libreria standard.

| Variabile | Obbligatoria | Uso |
|---|---|---|
| `GITHUB_TOKEN` / `GH_TOKEN` | no | alza il limite della GitHub Search API |
| `COLLECT_USER_AGENT` | no | User-Agent (default `openbot-scripts/1.0 (+https://example.invalid)`) |

| Parametro | Descrizione | Default |
|---|---|---|
| `--sources` | fonti separate da virgola: `hn,github,reddit,rss` | tutte |
| `--days` | finestra temporale in giorni | 7 |
| `--query` | parola chiave (ripetibile) per HN e Reddit | query predefinite |
| `--queries-file` | file con una parola chiave per riga | — |
| `--github-query` | query GitHub (ripetibile) | — |
| `--subreddit` | subreddit (ripetibile) | predefiniti |
| `--feed` | URL feed RSS/Atom `http://` o `https://` (ripetibile) | feed predefiniti |
| `--limit` | risultati massimi per richiesta | 25 |
| `--max-items` | elementi massimi in output | 200 |
| `--min-score` | punteggio minimo HN/Reddit/GitHub | 0 |
| `--state-file` | JSON con i link già segnalati | — |
| `--update-state` | aggiunge allo stato i link restituiti (richiede `--state-file`, altrimenti avviso) | no |
| `--include-seen` | non esclude i link già nello stato | no |
| `--output`, `-o` | file di output (crea le cartelle mancanti) | stdout |
| `--format {json,md,csv}` | formato di output | json |
| `--timeout` | timeout HTTP in secondi | 15 |
| `--dry-run` | non scrive il file di stato | no |
| `--workers` | fonti interrogate in parallelo (1 = sequenziale) | 4 |
| `--state-max` | link massimi nello stato, i più vecchi vengono rimossi (0 = nessun limite) | 5000 |
| `-h`, `--help` | aiuto | — |

Sono accettati solo URL `http://` e `https://` (`file://` viene rifiutato). Se il JSON di Reddit non risponde, il fallback RSS usa la ricerca del subreddit quando c'è una query.

```bash
python3 common/trend/collect_public_feeds.it.py --days 1 --query "MCP server" --query "free tier LLM" --format md
python3 common/trend/collect_public_feeds.it.py --sources hn,github,rss --github-query "mcp server" --feed https://github.blog/changelog/feed/ --state-file seen.json --update-state --output out/nuovi.json
python3 common/trend/collect_public_feeds.it.py --sources reddit --subreddit LocalLLaMA --days 3 --dry-run
```

Output di esempio (`--format md`):

```markdown
# Raccolta (2026-12-24T10:47:09+00:00, ultimi 7 giorni)

- **hn** 2026-12-23 [12] [Titolo](https://example.com/articolo)
```

I messaggi di avanzamento vanno su stderr.

Exit code: `0` ok; `1` nessun elemento e tutte le fonti in errore; `2` parametri o file non validi (fonte sconosciuta, URL non http/https, `--queries-file` mancante, stato JSON corrotto, output non scrivibile).

## common/trend/tavily_search.it.py

**Cosa fa:** ricerca web con la Tavily Search API (`--mode search`) oppure estrazione del testo pulito da uno o più URL con la Tavily Extract API (`--mode extract`). Solo libreria standard.

**Dipendenze:** nessuna esterna.

| Variabile | Obbligatoria | Uso |
|---|---|---|
| `TAVILY_API_KEY` | sì (non per `--dry-run`) | chiave API Tavily, inviata come `Authorization: Bearer` |

| Parametro | Descrizione | Default |
|---|---|---|
| `--mode {search,extract}` | modalità | search |
| `--query QUERY` | query di ricerca (search) | — |
| `--urls URL [URL ...]` | URL da estrarre (extract), anche separati da virgola, max 20 | — |
| `--depth {basic,advanced}` | profondità di ricerca/estrazione (`advanced` costa più crediti) | basic |
| `--max-results N` | risultati massimi (search), 0-20 | 5 |
| `--topic {general,news}` | categoria (search) | general |
| `--include-answer` | include la risposta sintetica di Tavily (search) | no |
| `--timeout` | timeout HTTP in secondi | 60 |
| `--json` | risposta JSON grezza | no (testo) |
| `--output` | file di output (crea le cartelle mancanti) | stdout |
| `--dry-run` | mostra endpoint e payload senza chiamare l'API e senza chiave | no |

```bash
python3 common/trend/tavily_search.it.py --mode search --query "free tier LLM dicembre" --topic news --max-results 5
python3 common/trend/tavily_search.it.py --mode search --query "promo banche" --depth advanced --json --output out/risultati.json
python3 common/trend/tavily_search.it.py --mode extract --urls https://example.com/regolamento --depth advanced
```

Output di esempio (search, testo):

```text
1. Titolo del risultato
   https://example.com/pagina
   Estratto del contenuto ...
```

Privacy: invia a Tavily solo query e URL pubblici, mai dati personali o fiscali. La chiave non viene mai stampata.

Exit code: `0` ok; `1` errore (chiave mancante, parametri non validi, errore HTTP/rete, output non scrivibile).
