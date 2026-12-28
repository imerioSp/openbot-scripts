"""Test di data/duckdb_query.it.py (saltati se duckdb non e' installato, tranne dry-run ed errori d'uso)."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "data" / "duckdb_query.it.py"
HAS_DUCKDB = importlib.util.find_spec("duckdb") is not None


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=60, check=False)


class DuckDBQueryTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.csv = self.tmp / "stats.csv"
        self.csv.write_text("canale,views\nchannel_a,120\nchannel_b,300\nchannel_a,80\n", encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    def test_dry_run_shows_views(self):
        r = run("--input", str(self.csv), "--query", "SELECT * FROM input", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertIn('CREATE OR REPLACE VIEW "input"', d["views"][0])
        self.assertIn("read_csv_auto", d["views"][0])

    def test_missing_query(self):
        self.assertEqual(run("--input", str(self.csv)).returncode, 2)

    def test_missing_file(self):
        r = run("--input", str(self.tmp / "nope.csv"), "--query", "SELECT 1")
        self.assertEqual(r.returncode, 2)

    def test_bad_view_name(self):
        r = run("--input", f"bad-name={self.csv}", "--query", "SELECT 1", "--dry-run")
        self.assertEqual(r.returncode, 2)

    @unittest.skipUnless(HAS_DUCKDB, "duckdb non installato")
    def test_table_aggregation(self):
        r = run(
            "--input",
            str(self.csv),
            "--query",
            "SELECT canale, sum(views) AS tot FROM input GROUP BY canale ORDER BY tot DESC",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("channel_b", r.stdout)
        self.assertLess(r.stdout.index("channel_b"), r.stdout.index("channel_a"))
        self.assertIn("300", r.stdout)

    @unittest.skipUnless(HAS_DUCKDB, "duckdb non installato")
    def test_json_named_views_and_join(self):
        other = self.tmp / "nomi.json"
        other.write_text(
            json.dumps(
                [{"canale": "channel_a", "nome": "channel a team"}, {"canale": "channel_b", "nome": "Channel B"}]
            ),
            encoding="utf-8",
        )
        r = run(
            "--input",
            f"s={self.csv}",
            "--input",
            f"n={other}",
            "--query",
            "SELECT n.nome, sum(s.views) AS tot FROM s JOIN n USING (canale) GROUP BY n.nome ORDER BY n.nome",
            "--format",
            "json",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(
            json.loads(r.stdout), [{"nome": "Channel B", "tot": 300}, {"nome": "channel a team", "tot": 200}]
        )

    @unittest.skipUnless(HAS_DUCKDB, "duckdb non installato")
    def test_csv_output_file_and_sql_file(self):
        sql = self.tmp / "q.sql"
        sql.write_text(f"SELECT count(*) AS n FROM '{self.csv.as_posix()}'", encoding="utf-8")
        out = self.tmp / "out.csv"
        r = run("--sql-file", str(sql), "--format", "csv", "--output", str(out))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(out.read_text(encoding="utf-8"), "n\n3\n")

    @unittest.skipUnless(HAS_DUCKDB, "duckdb non installato")
    def test_parquet_roundtrip(self):
        import duckdb

        pq = self.tmp / "stats.parquet"
        duckdb.sql(f"COPY (SELECT * FROM read_csv_auto('{self.csv.as_posix()}')) TO '{pq.as_posix()}' (FORMAT parquet)")
        r = run("--input", str(pq), "--query", "SELECT sum(views) AS tot FROM input", "--format", "json")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), [{"tot": 500}])

    @unittest.skipUnless(HAS_DUCKDB, "duckdb non installato")
    def test_sql_error_exit_1(self):
        r = run("--input", str(self.csv), "--query", "SELECT missing FROM input")
        self.assertEqual(r.returncode, 1)
        self.assertIn("errore", r.stderr)


if __name__ == "__main__":
    unittest.main()
