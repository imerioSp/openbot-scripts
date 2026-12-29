"""Test minimi per trend/collect_public_feeds.it.py, senza accesso alla rete."""

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "trend" / "collect_public_feeds.it.py"

spec = importlib.util.spec_from_file_location("collect_public_feeds", SCRIPT)
assert spec is not None and spec.loader is not None
cpf = importlib.util.module_from_spec(spec)
assert spec is not None
assert spec.loader is not None
spec.loader.exec_module(cpf)

RSS = b"""<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>
<item><title>Nuovo &amp; tool</title><link>https://example.com/a?utm_source=x</link>
<pubDate>Tue, 22 Dec 2026 10:00:00 GMT</pubDate><description>&lt;p&gt;Descrizione&lt;/p&gt;</description></item>
</channel></rss>"""

ATOM = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><title>Entry</title><link rel="alternate" href="https://example.com/b"/>
<updated>2026-12-23T08:00:00Z</updated><summary>Sommario</summary></entry></feed>"""


class CollectTests(unittest.TestCase):
    def test_help(self):
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True, timeout=60, check=False
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        for flag in ("--days", "--state-file", "--output", "--limit", "--dry-run", "--sources"):
            self.assertIn(flag, r.stdout)

    def test_unknown_source(self):
        r = subprocess.run(
            [sys.executable, str(SCRIPT), "--sources", "foo"], capture_output=True, text=True, timeout=60, check=False
        )
        self.assertEqual(r.returncode, 2)

    def test_parse_rss_and_atom(self):
        rss = cpf.parse_feed(RSS)
        self.assertEqual(len(rss), 1)
        self.assertEqual(rss[0][0], "Nuovo & tool")
        self.assertEqual(rss[0][1], "https://example.com/a?utm_source=x")
        self.assertEqual(rss[0][2].year, 2026)
        atom = cpf.parse_feed(ATOM)
        self.assertEqual(atom[0][1], "https://example.com/b")
        self.assertEqual(atom[0][2].day, 23)

    def test_normalize_url(self):
        self.assertEqual(
            cpf.normalize_url("https://WWW.Example.com/a/?utm_source=x&id=2#frag"), "https://example.com/a?id=2"
        )
        self.assertEqual(
            cpf.normalize_url("https://example.com/a"),
            cpf.normalize_url("http://example.com/a/".replace("http", "https")),
        )

    def test_state_roundtrip_and_dry_run(self):
        with tempfile.TemporaryDirectory() as d:
            path = str(Path(d) / "sub" / "seen.json")
            self.assertEqual(cpf.load_state(path)["seen"], [])
            cpf.save_state(path, {"seen": [{"url": "https://example.com/a", "title": "A", "date": "2026-12-24"}]})
            self.assertIn("https://example.com/a", cpf.seen_keys(cpf.load_state(path)))
            before = json.loads(Path(path).read_text())
            r = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--sources",
                    "rss",
                    "--feed",
                    "http://127.0.0.1:9/feed.xml",
                    "--timeout",
                    "2",
                    "--state-file",
                    path,
                    "--update-state",
                    "--dry-run",
                ],
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
            self.assertEqual(json.loads(Path(path).read_text()), before)
            self.assertIn("saltato", r.stderr)


if __name__ == "__main__":
    unittest.main()
