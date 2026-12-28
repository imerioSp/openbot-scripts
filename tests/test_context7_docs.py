"""Test offline di docs/context7_docs.it.py con un server HTTP locale."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "docs" / "context7_docs.it.py"
REQUESTS: list[tuple[str, str | None]] = []


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        REQUESTS.append((self.path, self.headers.get("Authorization")))
        parsed = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(parsed.query)
        if parsed.path.endswith("/libs/search"):
            name = q.get("libraryName", [""])[0]
            results = [] if name == "sconosciuta" else [{"id": "/colinhacks/zod", "title": "Zod", "stars": 1}]
            body = json.dumps({"results": results}).encode()
        elif parsed.path.endswith("/context"):
            if q.get("libraryId") == ["/limited"]:
                self.send_response(429)
                self.end_headers()
                return
            body = f"### docs per {q.get('libraryId', [''])[0]} topic {q.get('query', [''])[0]}".encode()
        else:
            self.send_response(404)
            self.end_headers()
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


class Context7Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}/api/v2"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def run_cli(self, *args, key=None):
        env = dict(os.environ)
        env.pop("CONTEXT7_API_KEY", None)
        if key:
            env["CONTEXT7_API_KEY"] = key
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--base-url", self.base, *args],
            capture_output=True,
            text=True,
            timeout=30,
            env=env,
            check=False,
        )

    def test_search_and_fetch(self):
        r = self.run_cli("--library", "zod", "--topic", "schema")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("/colinhacks/zod", r.stdout)
        self.assertIn("schema", r.stdout)

    def test_library_id_json_with_key(self):
        r = self.run_cli(
            "--library-id", "/vercel/next.js", "--topic", "metadata", "--tokens", "500", "--json", key="segreto-c7"
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(d["library_id"], "/vercel/next.js")
        self.assertNotIn("segreto-c7", r.stdout + r.stderr)
        self.assertEqual(REQUESTS[-1][1], "Bearer segreto-c7")
        self.assertIn("tokens=500", REQUESTS[-1][0])

    def test_search_only(self):
        r = self.run_cli("--library", "zod", "--search-only")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("/colinhacks/zod", r.stdout)

    def test_not_found(self):
        r = self.run_cli("--library", "sconosciuta")
        self.assertEqual(r.returncode, 1)
        self.assertIn("nessuna libreria", r.stderr)

    def test_rate_limited(self):
        r = self.run_cli("--library-id", "/limited")
        self.assertEqual(r.returncode, 1)
        self.assertIn("429", r.stderr)

    def test_dry_run_no_request(self):
        before = len(REQUESTS)
        r = self.run_cli("--library", "zod", "--topic", "schema", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("libs/search", r.stdout)
        self.assertEqual(len(REQUESTS), before)

    def test_missing_library_arg(self):
        self.assertEqual(self.run_cli().returncode, 2)


if __name__ == "__main__":
    unittest.main()
