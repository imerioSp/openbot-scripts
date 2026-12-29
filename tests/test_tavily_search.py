"""Test offline di trend/tavily_search.it.py: payload, dry-run, mock HTTP, redazione della chiave."""

import importlib.util
import io
import json
import os
import subprocess
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "trend" / "tavily_search.it.py"

spec = importlib.util.spec_from_file_location("tavily_search", SCRIPT)
assert spec is not None and spec.loader is not None
tavily = importlib.util.module_from_spec(spec)
assert spec is not None
assert spec.loader is not None
spec.loader.exec_module(tavily)

FAKE = "tvly-fake-key-000"


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def run_cli(*args, env=None):
    e = dict(os.environ)
    e.pop("TAVILY_API_KEY", None)
    if env:
        e.update(env)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=60, env=e, check=False
    )


def call_main(args, response=None, env=None):
    out, err = io.StringIO(), io.StringIO()
    req = None
    with mock.patch.dict(os.environ, env or {}, clear=False):
        if response is None:
            rc = tavily.main(args, stdout=out, stderr=err)
        else:
            with mock.patch("urllib.request.urlopen", side_effect=response) as m:
                rc = tavily.main(args, stdout=out, stderr=err)
                req = m.call_args[0][0] if m.call_args else None
    return rc, out.getvalue(), err.getvalue(), req


class DryRunTests(unittest.TestCase):
    def test_help(self):
        r = run_cli("--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        for opt in ("--mode", "--query", "--urls", "--depth", "--max-results", "--topic", "--json", "--dry-run"):
            self.assertIn(opt, r.stdout)

    def test_dry_run_search_defaults_without_key(self):
        r = run_cli("--mode", "search", "--query", "free tier LLM", "--dry-run", env={"TAVILY_API_KEY": FAKE})
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(d["endpoint"], "https://api.tavily.com/search")
        self.assertEqual(
            d["payload"], {"query": "free tier LLM", "search_depth": "basic", "topic": "general", "max_results": 5}
        )
        self.assertTrue(d["api_key_present"])
        self.assertNotIn(FAKE, r.stdout + r.stderr)

    def test_dry_run_search_options(self):
        r = run_cli(
            "--query", "promo", "--depth", "advanced", "--topic", "news", "--max-results", "10", "--include-answer",
            "--dry-run",
        )  # fmt: skip
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(d["payload"]["search_depth"], "advanced")
        self.assertEqual(d["payload"]["topic"], "news")
        self.assertEqual(d["payload"]["max_results"], 10)
        self.assertTrue(d["payload"]["include_answer"])
        self.assertFalse(d["api_key_present"])

    def test_dry_run_extract(self):
        r = run_cli("--mode", "extract", "--urls", "https://a.example/x,https://b.example/y", "https://c.example",
                    "--depth", "advanced", "--dry-run")  # fmt: skip
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(d["endpoint"], "https://api.tavily.com/extract")
        self.assertEqual(d["payload"]["urls"], ["https://a.example/x", "https://b.example/y", "https://c.example"])
        self.assertEqual(d["payload"]["extract_depth"], "advanced")

    def test_validation_errors(self):
        for args, msg in [
            (("--mode", "search", "--dry-run"), "--query"),
            (("--mode", "extract", "--dry-run"), "--urls"),
            (("--mode", "extract", "--urls", "ftp://x", "--dry-run"), "URL non validi"),
            (("--query", "q", "--max-results", "50", "--dry-run"), "--max-results"),
        ]:
            with self.subTest(args=args):
                r = run_cli(*args)
                self.assertEqual(r.returncode, 1)
                self.assertIn(msg, r.stderr)

    def test_missing_key(self):
        r = run_cli("--query", "q")
        self.assertEqual(r.returncode, 1)
        self.assertIn("TAVILY_API_KEY", r.stderr)


class MockedCallTests(unittest.TestCase):
    def test_search_text_and_bearer_header(self):
        body = {"results": [{"title": "Titolo", "url": "https://x.example", "content": "contenuto  utile"}]}
        rc, out, err, req = call_main(
            ["--query", "q"],
            response=lambda req, timeout=None: FakeResponse(json.dumps(body).encode()),
            env={"TAVILY_API_KEY": FAKE},
        )
        self.assertEqual(rc, 0, err)
        self.assertIn("1. Titolo", out)
        self.assertIn("https://x.example", out)
        self.assertIn("contenuto utile", out)
        self.assertEqual(req.get_header("Authorization"), "Bearer " + FAKE)
        self.assertEqual(req.full_url, "https://api.tavily.com/search")
        self.assertNotIn(FAKE, req.data.decode())

    def test_extract_json_and_output_file(self):
        import tempfile

        body = {"results": [{"url": "https://x.example", "raw_content": "testo"}], "failed_results": []}
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "sub", "out.json")
            rc, out, err, req = call_main(
                ["--mode", "extract", "--urls", "https://x.example", "--json", "--output", path],
                response=lambda req, timeout=None: FakeResponse(json.dumps(body).encode()),
                env={"TAVILY_API_KEY": FAKE},
            )
            self.assertEqual(rc, 0, err)
            self.assertEqual(out, "")
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(json.load(fh), body)
        self.assertEqual(req.full_url, "https://api.tavily.com/extract")

    def test_http_error_redacts_key(self):
        err_body = json.dumps({"detail": {"error": "Unauthorized " + FAKE}}).encode()

        def boom(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, 401, "Unauthorized", {}, io.BytesIO(err_body))

        rc, out, err, _req = call_main(["--query", "q"], response=boom, env={"TAVILY_API_KEY": FAKE})
        self.assertEqual(rc, 1)
        self.assertIn("HTTP 401", err)
        self.assertNotIn(FAKE, out + err)


if __name__ == "__main__":
    unittest.main()
