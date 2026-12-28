import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "prompt_audit_periodic.it.py"


def run(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


class PromptAuditPeriodicTests(unittest.TestCase):
    def test_help(self):
        r = run("--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("usage", r.stdout.lower())

    def test_reports_metrics(self):
        r = run(str(ROOT), "--glob", "*.py", "--format", "json")
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["tool"], "prompt_audit_periodic")
        self.assertGreaterEqual(data["totals"]["files"], 1)
        self.assertGreater(data["totals"]["chars"], 0)

    def test_fail_on_warn(self):
        r = run(str(SCRIPT), "--max-chars", "10", "--fail-on-warn")
        self.assertEqual(r.returncode, 1)


if __name__ == "__main__":
    unittest.main()
