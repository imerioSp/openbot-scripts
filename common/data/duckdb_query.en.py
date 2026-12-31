#!/usr/bin/env python3
"""Runs DuckDB SQL queries on CSV, JSON/NDJSON or Parquet files from the command line.

The query can read the files directly (e.g. `SELECT * FROM 'dati.csv'`, `read_csv_auto(...)`,
`read_json_auto(...)`, `read_parquet(...)`) or use the views registered with `--input`:

  - `--input FILE` registers a view called `input` (repeatable: also `input1`, `input2`, ...);
  - `--input NAME=FILE` registers a view with the given name.

The database is in memory: no file is modified. Paths and queries come only from the CLI.

Dependency: Python package `duckdb` (`python3 -m pip install duckdb`).

Exit code: 0 ok; 1 SQL/file-read error; 2 invalid arguments or duckdb not installed.

Examples:
  python3 data/duckdb_query.py --input stats.csv --query "SELECT * FROM input ORDER BY views DESC LIMIT 10"
  python3 data/duckdb_query.py --input post=posts.csv --input stats=stats.parquet \
      --query "SELECT p.id, s.views FROM post p JOIN stats s USING (id)" --format json
  python3 data/duckdb_query.py --sql-file report.sql --format csv --output report.csv
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.en.py"
)
assert _cli_wrap_spec is not None
cli_wrap = importlib.util.module_from_spec(_cli_wrap_spec)
sys.modules["cli_wrap"] = cli_wrap
assert _cli_wrap_spec is not None
assert _cli_wrap_spec.loader is not None
_cli_wrap_spec.loader.exec_module(cli_wrap)
_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", str(Path(__file__).resolve().parents[1]) + "/openbot_io.en.py"
)
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
_openbot_io_spec.loader.exec_module(openbot_io)
from cli_wrap import EXIT_TOOL_ERROR, EXIT_USAGE, WrapperError, configure_stdio, emit, fail, require_file
from openbot_io import csv_safe

PROG = "duckdb_query.py"
IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
READERS = {
    ".csv": "read_csv_auto",
    ".tsv": "read_csv_auto",
    ".txt": "read_csv_auto",
    ".json": "read_json_auto",
    ".ndjson": "read_json_auto",
    ".jsonl": "read_json_auto",
    ".parquet": "read_parquet",
}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Runs a DuckDB SQL query on CSV, JSON/NDJSON or Parquet files (in-memory database).",
        epilog="Exit code: 0 ok, 1 SQL/read error, 2 invalid arguments or duckdb missing.",
    )
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--query", "-q", help="SQL query to run")
    src.add_argument("--sql-file", help="UTF-8 file with the SQL query; '-' reads from stdin")
    p.add_argument(
        "--input",
        "-i",
        action="append",
        default=[],
        metavar="[NAME=]FILE",
        help="register FILE (CSV/JSON/Parquet) as a view; without NAME uses 'input' (then input1, input2...)",
    )
    p.add_argument(
        "--format", "-f", choices=["table", "json", "csv"], default="table", help="output format (default table)"
    )
    p.add_argument("--output", "-o", help="output file (default stdout)")
    p.add_argument(
        "--dry-run", action="store_true", help="show the query and views that would be created without running them"
    )
    return p


def read_query(args: argparse.Namespace) -> str:
    if args.query is not None:
        query = args.query
    elif args.sql_file == "-":
        query = sys.stdin.read()
    else:
        query = require_file(args.sql_file, "SQL file").read_text(encoding="utf-8")
    if not query.strip():
        raise WrapperError("the query is empty")
    return query


def parse_inputs(items: list[str]) -> list[tuple[str, Path, str]]:
    """Returns [(view_name, path, read_function)]."""
    views: list[tuple[str, Path, str]] = []
    used: set[str] = set()
    auto = 0
    for item in items:
        name: str | None = None
        path_text = item
        if "=" in item and not Path(item).exists():
            name, path_text = item.split("=", 1)
        if name is None:
            name = "input" if auto == 0 else f"input{auto}"
            auto += 1
        if not IDENT.match(name):
            raise WrapperError(f"invalid view name: {name!r} (use letters, digits and _)")
        if name.lower() in used:
            raise WrapperError(f"duplicate view name: {name}")
        used.add(name.lower())
        path = require_file(path_text).resolve()
        reader = READERS.get(path.suffix.lower())
        if reader is None:
            raise WrapperError(f"unsupported format for {path.name} (use .csv, .tsv, .json, .ndjson, .parquet)")
        views.append((name, path, reader))
    return views


def view_sql(name: str, path: Path, reader: str) -> str:
    literal = "'" + str(path).replace("'", "''") + "'"
    return f'CREATE OR REPLACE VIEW "{name}" AS SELECT * FROM {reader}({literal})'


def to_jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, (list, tuple)):
        return [to_jsonable(v) for v in value]
    if isinstance(value, dict):
        return {str(k): to_jsonable(v) for k, v in value.items()}
    return str(value)


def format_table(columns: list[str], rows: list[tuple[Any, ...]]) -> str:
    def cell(v: Any) -> str:
        return "NULL" if v is None else str(v)

    widths = [len(c) for c in columns]
    text_rows = [[cell(v) for v in row] for row in rows]
    for row in text_rows:
        widths = [max(w, len(v)) for w, v in zip(widths, row, strict=True)]
    sep = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    lines = [sep, "| " + " | ".join(c.ljust(w) for c, w in zip(columns, widths, strict=True)) + " |", sep]
    lines += ["| " + " | ".join(v.ljust(w) for v, w in zip(row, widths, strict=True)) + " |" for row in text_rows]
    lines += [sep, f"{len(rows)} rows"]
    return "\n".join(lines) + "\n"


def format_result(columns: list[str], rows: list[tuple[Any, ...]], fmt: str) -> str:
    if fmt == "json":
        return json.dumps(
            [dict(zip(columns, (to_jsonable(v) for v in row), strict=True)) for row in rows],
            ensure_ascii=False,
            indent=2,
        )
    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        writer.writerow([csv_safe(c) for c in columns])
        for row in rows:
            writer.writerow([csv_safe("" if v is None else v) for v in row])
        return buf.getvalue()
    return format_table(columns, rows)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        query = read_query(args)
        views = parse_inputs(args.input)
        statements = [view_sql(n, p, r) for n, p, r in views]
        if args.dry_run:
            preview = {
                "views": statements,
                "query": query,
                "format": args.format,
                "output": args.output,
            }
            sys.stdout.write(json.dumps(preview, ensure_ascii=False, indent=2) + "\n")
            return 0
        try:
            import duckdb
        except ImportError as exc:
            raise WrapperError("package 'duckdb' not installed: python3 -m pip install duckdb") from exc
        con = duckdb.connect(database=":memory:")
        try:
            for stmt in statements:
                con.execute(stmt)
            cur = con.execute(query)
            columns = [d[0] for d in (cur.description or [])]
            rows = cur.fetchall() if cur.description else []
        except duckdb.Error as exc:
            return fail(PROG, str(exc).strip(), EXIT_TOOL_ERROR)
        finally:
            con.close()
        emit(format_result(columns, rows, args.format), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code if exc.code else EXIT_USAGE)
    except OSError as exc:
        return fail(PROG, f"I/O error: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
