"""Test della convenzione CLI (docs/cli-conventions.md).

Casi coperti: successo con dati (exit 0), vuoto legittimo (exit 0, output
esplicito), fetch fallita (exit non-zero, stderr non vuoto), e regola
"mai stdout vuoto" sui messaggi d'aiuto/uso degli script principali.
"""

import contextlib
import importlib.util
import io
import os
import subprocess
import sys
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Script CLI rappresentativi (no wrapper/librerie, no rete sul --help/--flag errato).
SCRIPTS = [
    "common/trend/youtube_trends.it.py",
    "common/trend/google_trends.it.py",
    "common/qa/axe_audit.it.py",
    "common/docs/trafilatura_extract.it.py",
]


def load_module(rel: str):
    spec = importlib.util.spec_from_file_location(Path(rel).stem + "_conv", ROOT / rel)
    assert spec is not None and spec.loader is not None, f"spec non valida per {rel}"
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(ROOT / script), *args],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )


class TestConvenzioneSubprocess(unittest.TestCase):
    def test_help_exit_zero_stdout_non_vuoto(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                r = run(script, "--help")
                self.assertEqual(r.returncode, 0, f"{script}: --help deve uscire 0")
                self.assertTrue(r.stdout.strip(), f"{script}: stdout vuoto su --help")

    def test_uso_errato_exit_non_zero_e_messaggio(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                r = run(script, "--flag-inesistente")
                self.assertNotEqual(r.returncode, 0, f"{script}: uso errato deve uscire non-zero")
                self.assertTrue(
                    (r.stderr or r.stdout).strip(),
                    f"{script}: nessun messaggio su uso errato",
                )


class TestGoogleTrendsExitCode(unittest.TestCase):
    """I tre casi della convenzione su google_trends.it.py (fetch mockata)."""

    def setUp(self):
        self.mod = load_module("common/trend/google_trends.it.py")
        # Stub di pytrends: main lo importa dentro la funzione.
        fake_pkg = types.ModuleType("pytrends")
        fake_req = types.ModuleType("pytrends.request")

        class _FakeTrendReq:
            def __init__(self, **_kw):
                pass

            def build_payload(self, *_a, **_k):
                pass

            def interest_over_time(self):  # mai usato: fetch e' mockata
                raise AssertionError("fetch doveva essere mockata")

        fake_req.TrendReq = _FakeTrendReq
        fake_pkg.request = fake_req
        sys.modules["pytrends"] = fake_pkg
        sys.modules["pytrends.request"] = fake_req

    def _run_main(self, fetch_ret):
        self.mod.fetch = lambda *a, **k: fetch_ret
        self.mod.summarize = lambda df, kw: {
            "mean": 1.0,
            "first_quarter": 1,
            "last_quarter": 1,
            "max": 1,
            "change_ratio": 0.0,
        }
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = self.mod.main(["--format", "json", "python"])
        return code, buf.getvalue()

    def test_successo_con_dati_exit_0(self):
        df = types.SimpleNamespace(empty=False, columns=["python"])
        code, out = self._run_main(df)
        self.assertEqual(code, 0)
        self.assertIn('"results"', out)
        self.assertIn('"keyword": "python"', out)
        self.assertIn('"groups_failed": 0', out)

    def test_vuoto_legittimo_exit_0_output_esplicito(self):
        df = types.SimpleNamespace(empty=True, columns=["python"])
        code, out = self._run_main(df)
        self.assertEqual(code, 0)
        self.assertIn('"results": []', out)
        self.assertTrue(out.strip(), "stdout vuoto: viola la convenzione CLI")

    def test_tutti_i_gruppi_falliti_exit_1(self):
        code, out = self._run_main(None)
        self.assertEqual(code, 1)
        self.assertIn('"groups_failed": 1', out)
        self.assertIn('"results": []', out)

    def test_table_vuoto_legittimo_stdout_non_vuoto(self):
        df = types.SimpleNamespace(empty=True, columns=["python"])
        self.mod.fetch = lambda *a, **k: df
        self.mod.summarize = lambda df, kw: {}
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = self.mod.main(["--format", "table", "python"])
        self.assertEqual(code, 0)
        self.assertEqual(buf.getvalue().strip(), "(nessun risultato)")


class TestYoutubeTrendsEmit(unittest.TestCase):
    def test_table_vuota_stdout_non_vuoto(self):
        mod = load_module("common/trend/youtube_trends.it.py")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            mod.emit([], "table", None)
        self.assertTrue(buf.getvalue().strip(), "emit table con 0 righe: stdout vuoto")

    def test_json_vuoto_non_vuoto(self):
        mod = load_module("common/trend/youtube_trends.it.py")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            mod.emit([], "json", None)
        self.assertEqual(buf.getvalue().strip(), "[]")


class TestTavilySearchExitCode(unittest.TestCase):
    """Convenzione exit code su tavily_search.it.py (nessuna rete)."""

    def setUp(self):
        self.mod = load_module("common/trend/tavily_search.it.py")

    def _run_main(self, argv, *, secret=None, call_api=None):
        # isola env e mocka rete
        old = os.environ.get(self.mod.ENV_KEY)
        if secret is None:
            os.environ.pop(self.mod.ENV_KEY, None)
        else:
            os.environ[self.mod.ENV_KEY] = secret
        if call_api is not None:
            self.mod.call_api = call_api
        buf_out, buf_err = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err):
                code = self.mod.main(argv)
        finally:
            if old is None:
                os.environ.pop(self.mod.ENV_KEY, None)
            else:
                os.environ[self.mod.ENV_KEY] = old
        return code, buf_out.getvalue(), buf_err.getvalue()

    def test_chiave_mancante_exit_2(self):
        code, _out, err = self._run_main(["--mode", "search", "--query", "test"])
        self.assertEqual(code, 2)
        self.assertIn("TAVILY_API_KEY", err)
        self.assertEqual(_out, "")

    def test_fetch_fallita_exit_1(self):
        def boom(*a, **k):
            raise self.mod.TavilyError("rete giu")

        code, _out, err = self._run_main(["--mode", "search", "--query", "test"], secret="tvly-test", call_api=boom)
        self.assertEqual(code, 1)
        self.assertIn("rete giu", err)

    def test_successo_risultato_vuoto_exit_0_output_non_vuoto(self):
        def empty(*a, **k):
            return {"results": [], "answer": "", "query": "test"}

        code, out, err = self._run_main(
            ["--mode", "search", "--query", "test", "--json"], secret="tvly-test", call_api=empty
        )
        self.assertEqual(code, 0)
        self.assertTrue(out.strip(), "stdout vuoto: viola la convenzione CLI")
        self.assertIn('"results": []', out)
        self.assertEqual(err, "")


if __name__ == "__main__":
    unittest.main()
