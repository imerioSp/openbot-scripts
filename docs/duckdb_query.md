# common/data/duckdb_query.it.py

**Scopo:** eseguire query SQL DuckDB su file CSV, JSON/NDJSON o Parquet da riga di comando, con database in memoria (nessun file modificato).

## Dipendenze

- Python 3.10+ (solo libreria standard per lo script)
- Pacchetto Python `duckdb` (`python3 -m pip install duckdb`)

## Uso

```bash
python3 common/data/duckdb_query.it.py --input stats.csv --query "SELECT * FROM input ORDER BY views DESC LIMIT 10"
python3 common/data/duckdb_query.it.py --input post=posts.csv --input stats=stats.parquet \
  --query "SELECT p.id, s.views FROM post p JOIN stats s USING (id)" --format json
python3 common/data/duckdb_query.it.py --sql-file report.sql --format csv --output report.csv
python3 common/data/duckdb_query.it.py --input dati.csv --query "SELECT * FROM input" --dry-run
```

### Parametri

| Parametro | Descrizione |
|---|---|
| `--query` / `-q` | query SQL da eseguire |
| `--sql-file` | file UTF-8 con la query SQL (`-` = stdin) |
| `--input` / `-i` | registra file come vista (`FILE` -> `input`, o `NOME=FILE`); ripetibile |
| `--format` / `-f` | `table` (default), `json`, `csv` |
| `--output` / `-o` | file di output (default stdout) |
| `--dry-run` | mostra query e viste senza eseguirle |

## Note

- Le viste registrate sono `input` (poi `input1`, `input2`, ...) oppure il nome dato (`NOME=FILE`).
- Supporta anche lettura diretta nella query: `read_csv_auto(...)`, `read_json_auto(...)`, `read_parquet(...)`.

## Exit code

- `0` ok
- `1` errore SQL/lettura file
- `2` argomenti non validi o `duckdb` non installato
