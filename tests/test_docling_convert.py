"""Test di docs/docling_convert.it.py: risoluzione binario, dry-run, conversione con finto docling."""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "docs" / "docling_convert.it.py"

FAKE = r"""#!/usr/bin/env python3
import json, sys
from pathlib import Path
args = sys.argv[1:]
assert args[0] == "convert", args
src = Path(args[1])
fmt = args[args.index("--to") + 1]
out = Path(args[args.index("--output") + 1])
if src.stem == "fail":
    print("errore finto", file=sys.stderr); sys.exit(3)
ext = ".md" if fmt == "md" else ".json"
text = "| a | b |\n|---|---|\n| 1 | 2 |\n" if fmt == "md" else json.dumps({"tables": [{"rows": 1}]})
(out / (src.stem + ext)).write_text(text, encoding="utf-8")
"""


def run(*args, env=None):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=60, env=env, check=False
    )


class DoclingConvertTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.fake = self.tmp / "docling"
        self.fake.write_text(FAKE, encoding="utf-8")
        self.fake.chmod(self.fake.stat().st_mode | stat.S_IEXEC)
        self.pdf = self.tmp / "tabella.pdf"
        self.pdf.write_bytes(b"%PDF-1.4\n%%EOF\n")

    def tearDown(self):
        self._tmp.cleanup()

    def test_dry_run(self):
        r = run(str(self.pdf), "--docling-bin", str(self.fake), "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("convert", r.stdout)
        self.assertIn("--to md", r.stdout)

    def test_markdown_stdout(self):
        r = run(str(self.pdf), "--docling-bin", str(self.fake))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("| a | b |", r.stdout)

    def test_json_output_file(self):
        out = self.tmp / "o.json"
        r = run(str(self.pdf), "--docling-bin", str(self.fake), "--format", "json", "--output", str(out))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(out.read_text(encoding="utf-8"))["tables"], [{"rows": 1}])

    def test_env_bin(self):
        env = dict(os.environ, DOCLING_BIN=str(self.fake))
        # il venv dedicato ha precedenza sull'env se presente; verifica solo che non fallisca per argomenti
        r = run(str(self.pdf), "--docling-bin", str(self.fake), "--no-ocr", env=env)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_tool_failure(self):
        bad = self.tmp / "fail.pdf"
        bad.write_bytes(b"%PDF-1.4\n")
        r = run(str(bad), "--docling-bin", str(self.fake))
        self.assertEqual(r.returncode, 1)
        self.assertIn("errore finto", r.stderr)

    def test_missing_input(self):
        r = run(str(self.tmp / "nope.pdf"), "--docling-bin", str(self.fake))
        self.assertEqual(r.returncode, 2)

    def test_missing_binary(self):
        r = run(str(self.pdf), "--docling-bin", str(self.tmp / "assente"))
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
