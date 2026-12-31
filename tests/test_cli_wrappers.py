"""Test dei wrapper CLI dei tool esterni (seo/, qa/, docs/, llm/).

I test che lanciano un tool finto non richiedono installazioni: il finto tool e' uno script
Python indicato con `--bin`. Gli smoke test reali girano solo se il tool e' installato e
lavorano offline (server HTTP locale, file temporanei, stdin).
"""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import unittest
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "common"))

import importlib.util

_cw_spec = importlib.util.spec_from_file_location("cli_wrap", ROOT / "common" / "cli_wrap.it.py")
assert _cw_spec is not None
cli_wrap = importlib.util.module_from_spec(_cw_spec)
sys.modules["cli_wrap"] = cli_wrap
assert _cw_spec is not None
assert _cw_spec.loader is not None
_cw_spec.loader.exec_module(cli_wrap)

WRAPPERS = {
    "common/seo/seo_audit.it.py": "seo-audit",
    "common/seo/siteone_crawler.it.py": "siteone-crawler",
    "common/seo/lighthouse_audit.it.py": "lighthouse",
    "common/qa/axe_audit.it.py": "axe",
    "common/docs/trafilatura_extract.it.py": "trafilatura",
    "common/docs/normattiva_md.it.py": "normattiva2md",
    "common/docs/markitdown_convert.it.py": "markitdown",
    "common/llm/headroom_compress.it.py": "headroom",
}
URL_WRAPPERS = [
    "common/seo/seo_audit.it.py",
    "common/seo/siteone_crawler.it.py",
    "common/seo/lighthouse_audit.it.py",
    "common/qa/axe_audit.it.py",
]

HTML = """<!doctype html><html><head><title>Pagina di prova</title>
<meta name="description" content="Descrizione di prova"></head><body><main>
<h1>Titolo principale</h1>
<p>Questo e' un paragrafo di prova con abbastanza testo da essere estratto come contenuto
principale della pagina. Contiene piu' frasi per rendere affidabile l'estrazione.</p>
<p>Secondo paragrafo con altro contenuto utile per verificare l'estrazione del testo.</p>
<img src="foto.png"></main></body></html>"""

AKN = """<?xml version="1.0" encoding="UTF-8"?>
<akomaNtoso xmlns="http://docs.oasis-open.org/legaldocml/ns/akn/3.0"><act name="legge">
<meta><identification source="#ix">
<FRBRWork><FRBRthis value="/akn/it/act/legge/stato/2020-01-01/1/main"/>
<FRBRuri value="/akn/it/act/legge/stato/2020-01-01/1"/>
<FRBRdate date="2020-01-01" name="generazione"/><FRBRauthor href="#s"/><FRBRcountry value="it"/></FRBRWork>
<FRBRExpression><FRBRthis value="/akn/it/act/legge/stato/2020-01-01/1/ita@/main"/>
<FRBRuri value="/akn/it/act/legge/stato/2020-01-01/1/ita@"/>
<FRBRdate date="2020-01-01" name="generazione"/><FRBRauthor href="#s"/>
<FRBRlanguage language="ita"/></FRBRExpression>
<FRBRManifestation><FRBRthis value="/akn/it/act/legge/stato/2020-01-01/1/ita@/main.xml"/>
<FRBRuri value="/akn/it/act/legge/stato/2020-01-01/1/ita@.xml"/>
<FRBRdate date="2020-01-01" name="generazione"/><FRBRauthor href="#s"/></FRBRManifestation>
</identification></meta>
<preface><p>LEGGE 1 gennaio 2020, n. 1</p></preface>
<body>
<article eId="art_1"><num>Art. 1.</num><heading>Finalita</heading><paragraph eId="art_1__para_1"><num>1.</num>
<content><p>Questa e' una disposizione di prova.</p></content></paragraph></article>
<article eId="art_2"><num>Art. 2.</num><paragraph eId="art_2__para_1"><num>1.</num>
<content><p>Seconda disposizione di prova.</p></content></paragraph></article>
</body></act></akomaNtoso>
"""

SEO_REPORT = {
    "origin": "https://example.test",
    "pagesFetched": 3,
    "sitemapUrlCount": 2,
    "score": {"total": 71},
    "geo": {"total": 40},
    "findings": [
        {"severity": "P3", "category": "images", "where": "/", "message": "Immagine senza alt"},
        {"severity": "P1", "category": "indexability", "where": "/robots.txt", "message": "robots.txt  non risponde"},
        {"severity": "P2", "category": "links", "where": "/", "message": "Link rotto"},
    ],
}

SITEONE_REPORT = {
    "qualityScores": {
        "overall": {"code": "overall", "score": 8.6},
        "categories": [
            {"code": "performance", "score": 10.0, "weight": 0.2},
            {"code": "seo", "score": 9.0, "weight": 0.2},
        ],
    },
    "stats": {"totalUrls": 4, "countByStatus": {"200": 2, "404": 2}, "totalExecutionTime": 1.5},
    "summary": {
        "items": [
            {"aplCode": "brotli", "status": "WARNING", "text": "No Brotli"},
            {"aplCode": "lang", "status": "CRITICAL", "text": "2 pagine senza lang"},
            {"aplCode": "ok", "status": "OK", "text": "tutto bene"},
        ]
    },
    "tables": {"404": {"rows": [{"url": "https://example.test/manca.html"}]}},
}

LIGHTHOUSE_REPORT = {
    "finalDisplayedUrl": "https://example.test/",
    "lighthouseVersion": "13.9.1",
    "categories": {
        "seo": {
            "score": 0.92,
            "auditRefs": [{"id": "image-alt", "weight": 1}, {"id": "document-title", "weight": 1}],
        }
    },
    "audits": {
        "image-alt": {"title": "Immagini senza alt", "score": 0, "scoreDisplayMode": "binary"},
        "document-title": {"title": "Titolo", "score": 1, "scoreDisplayMode": "binary"},
        "largest-contentful-paint": {"displayValue": "1.2 s"},
    },
    "runWarnings": [],
}

AXE_RESULTS = [
    {
        "testEngine": {"name": "axe-core", "version": "4.14.1"},
        "url": "https://example.test/",
        "passes": [{}, {}],
        "incomplete": [],
        "violations": [
            {
                "id": "html-has-lang",
                "impact": "serious",
                "help": "html deve avere lang",
                "tags": ["wcag2a", "wcag311"],
                "nodes": [{"target": ["html"]}],
            }
        ],
    }
]


def tool_available(name: str) -> bool:
    try:
        cli_wrap.resolve_binary(name)
    except cli_wrap.WrapperError:
        return False
    return True


def headroom_python_available() -> bool:
    try:
        binary = cli_wrap.resolve_binary("headroom")
    except cli_wrap.WrapperError:
        return False
    interpreter = cli_wrap.python_for_script(binary)
    if not interpreter:
        return False
    probe = subprocess.run([interpreter, "-c", "import headroom"], capture_output=True, timeout=60, check=False)
    return probe.returncode == 0


class WrapperTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="wrapper-test-")
        self.tmp = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def run_wrapper(self, script: str, *args: str, stdin: str | None = None, env: dict[str, str] | None = None):
        return subprocess.run(
            [sys.executable, str(ROOT / script), *args],
            input=stdin,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=300,
            env=env,
            check=False,
        )

    def fake_tool(self, body: str, name: str = "fake-tool") -> str:
        """Crea un finto tool (script Python eseguibile) e ne restituisce il percorso."""
        path = self.tmp / name
        path.write_text(f"#!{sys.executable}\nimport json, os, sys, time\n{body}\n", encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        return str(path)

    def record_args_tool(self, extra: str = "") -> tuple[str, Path]:
        log = self.tmp / "args.json"
        body = f"json.dump(sys.argv[1:], open({str(log)!r}, 'w'))\n{extra}"
        return self.fake_tool(body), log


class CommonTests(WrapperTestCase):
    def test_help(self):
        for script in WRAPPERS:
            with self.subTest(script=script):
                r = self.run_wrapper(script, "--help")
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertIn("--dry-run", r.stdout)
                self.assertIn("--timeout", r.stdout)
                self.assertIn("--bin", r.stdout)

    def test_missing_binary(self):
        missing = str(self.tmp / "non-esiste")
        cases = {
            "common/seo/seo_audit.it.py": ["https://example.test"],
            "common/seo/siteone_crawler.it.py": ["https://example.test"],
            "common/seo/lighthouse_audit.it.py": ["https://example.test"],
            "common/qa/axe_audit.it.py": ["https://example.test"],
            "common/docs/trafilatura_extract.it.py": ["--input", str(self._write("p.html", HTML))],
            "common/docs/normattiva_md.it.py": ["--input", str(self._write("l.xml", AKN))],
            "common/docs/markitdown_convert.it.py": [str(self._write("t.csv", "a,b\n1,2\n"))],
            "common/llm/headroom_compress.it.py": [str(self._write("l.txt", "riga\n"))],
        }
        for script, args in cases.items():
            with self.subTest(script=script):
                r = self.run_wrapper(script, *args, "--bin", missing)
                self.assertEqual(r.returncode, 2, r.stderr)
                self.assertIn("non trovato", r.stderr)

    def test_invalid_timeout(self):
        for value in ("0", "-5", "abc", "nan", "inf"):
            with self.subTest(value=value):
                r = self.run_wrapper("common/seo/seo_audit.it.py", "https://example.test", "--timeout", value)
                self.assertEqual(r.returncode, 2, r.stderr)

    def test_invalid_urls(self):
        for script in URL_WRAPPERS:
            for url in ("notaurl", "ftp://example.test/x", "https://", "http://a b"):
                with self.subTest(script=script, url=url):
                    r = self.run_wrapper(script, url, "--dry-run")
                    self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
                    self.assertIn("URL non valido", r.stderr)

    def test_dry_run_prints_resolved_command(self):
        tool = self.fake_tool("pass")
        for script in URL_WRAPPERS:
            with self.subTest(script=script):
                r = self.run_wrapper(script, "https://example.test/", "--bin", tool, "--dry-run")
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertTrue(r.stdout.startswith("dry-run: "), r.stdout)
                self.assertIn(os.path.basename(tool), r.stdout)
                self.assertIn("https://example.test/", r.stdout)

    def test_timeout_exit_124(self):
        tool = self.fake_tool("time.sleep(30)")
        cases = {
            "common/seo/seo_audit.it.py": ["https://example.test"],
            "common/seo/siteone_crawler.it.py": ["https://example.test"],
            "common/seo/lighthouse_audit.it.py": ["https://example.test"],
            "common/qa/axe_audit.it.py": ["https://example.test"],
            "common/docs/trafilatura_extract.it.py": ["--input", str(self._write("p.html", HTML))],
            "common/docs/normattiva_md.it.py": ["--input", str(self._write("l.xml", AKN))],
            "common/docs/markitdown_convert.it.py": [str(self._write("t.csv", "a,b\n1,2\n"))],
        }
        for script, args in cases.items():
            with self.subTest(script=script):
                r = self.run_wrapper(script, *args, "--bin", tool, "--timeout", "1")
                self.assertEqual(r.returncode, 124, r.stderr)
                self.assertIn("timeout", r.stderr)

    def test_tool_failure_exit_1(self):
        tool = self.fake_tool("sys.stderr.write('guasto simulato\\n'); sys.exit(3)")
        cases = {
            "common/seo/seo_audit.it.py": ["https://example.test"],
            "common/seo/siteone_crawler.it.py": ["https://example.test"],
            "common/seo/lighthouse_audit.it.py": ["https://example.test"],
            "common/qa/axe_audit.it.py": ["https://example.test"],
            "common/docs/trafilatura_extract.it.py": ["--input", str(self._write("p.html", HTML))],
            "common/docs/normattiva_md.it.py": ["--input", str(self._write("l.xml", AKN))],
            "common/docs/markitdown_convert.it.py": [str(self._write("t.csv", "a,b\n1,2\n"))],
        }
        for script, args in cases.items():
            with self.subTest(script=script):
                r = self.run_wrapper(script, *args, "--bin", tool)
                self.assertEqual(r.returncode, 1, r.stderr)
                self.assertIn("codice 3", r.stderr)

    def test_resolve_binary_fallback_local_bin(self):
        home = self.tmp / "home"
        bindir = home / ".local" / "bin"
        bindir.mkdir(parents=True)
        exe = bindir / "strumento-finto"
        exe.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        exe.chmod(0o755)
        old_home = os.environ.get("HOME")
        old_userprofile = os.environ.get("USERPROFILE")
        old_path = os.environ.get("PATH")
        try:
            os.environ["HOME"] = str(home)
            os.environ["USERPROFILE"] = str(home)
            os.environ["PATH"] = str(self.tmp / "vuota")
            self.assertEqual(Path(cli_wrap.resolve_binary("strumento-finto")).resolve(), exe.resolve())
            with self.assertRaises(cli_wrap.WrapperError) as ctx:
                cli_wrap.resolve_binary("altro-strumento")
            self.assertEqual(ctx.exception.code, 2)
            self.assertEqual(Path(cli_wrap.resolve_binary("strumento-finto", str(exe))).resolve(), exe.resolve())
        finally:
            for key, value in (("HOME", old_home), ("USERPROFILE", old_userprofile), ("PATH", old_path)):
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value

    def test_parse_json_output_with_noise(self):
        self.assertEqual(cli_wrap.parse_json_output('log\n{"a": 1}\n'), {"a": 1})
        self.assertEqual(cli_wrap.parse_json_output("[1, 2]"), [1, 2])
        with self.assertRaises(ValueError):
            cli_wrap.parse_json_output("niente json")

    def _write(self, name: str, text: str) -> Path:
        path = self.tmp / name
        path.write_text(text, encoding="utf-8")
        return path


class ParsingTests(WrapperTestCase):
    def test_seo_audit_summary_and_flags(self):
        report = self.tmp / "fixture.json"
        report.write_text(json.dumps(SEO_REPORT), encoding="utf-8")
        tool, log = self.record_args_tool(
            "args = sys.argv[1:]\n"
            "import shutil as sh\n"
            "sh.copyfile(" + repr(str(report)) + ", args[args.index('--json') + 1])\n"
            "sys.exit(1 if args[args.index('--fail-on') + 1] != 'never' else 0)"
        )
        r = self.run_wrapper("common/seo/seo_audit.it.py", "https://example.test", "--bin", tool, "--fail-on", "P1")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("SEO 71/100 | GEO 40/100 | pagine 3", r.stdout)
        self.assertIn("findings: P1 1  P2 1  P3 1", r.stdout)
        lines = [line for line in r.stdout.splitlines() if line.startswith("- ")]
        self.assertTrue(lines[0].startswith("- P1"), lines)
        self.assertIn("robots.txt non risponde", lines[0])
        args = json.loads(log.read_text(encoding="utf-8"))
        self.assertEqual(args[args.index("--url") + 1], "https://example.test")
        self.assertEqual(args[args.index("--delay") + 1], "250")
        strict = self.run_wrapper(
            "common/seo/seo_audit.it.py", "https://example.test", "--bin", tool, "--fail-on", "P1", "--strict"
        )
        self.assertEqual(strict.returncode, 1, strict.stderr)
        js = self.run_wrapper("common/seo/seo_audit.it.py", "https://example.test", "--bin", tool, "--format", "json")
        data = json.loads(js.stdout)
        self.assertEqual(data["findings_count"], {"P1": 1, "P2": 1, "P3": 1})

    def test_seo_audit_missing_report(self):
        tool = self.fake_tool("pass")
        r = self.run_wrapper("common/seo/seo_audit.it.py", "https://example.test", "--bin", tool)
        self.assertEqual(r.returncode, 1)
        self.assertIn("report JSON", r.stderr)

    def test_siteone_summary(self):
        report = self.tmp / "siteone.json"
        report.write_text(json.dumps(SITEONE_REPORT), encoding="utf-8")
        tool, log = self.record_args_tool(
            "args = sys.argv[1:]\n"
            "target = [a.split('=', 1)[1] for a in args if a.startswith('--output-json-file=')][0]\n"
            "import shutil as sh\n"
            "sh.copyfile(" + repr(str(report)) + ", target)\n"
            "open(" + repr(str(self.tmp / "cwd.txt")) + ", 'w').write(os.getcwd())"
        )
        out = self.tmp / "out" / "riassunto.json"
        r = self.run_wrapper(
            "common/seo/siteone_crawler.it.py",
            "https://example.test",
            "--bin",
            tool,
            "--format",
            "json",
            "--output",
            str(out),
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(data["overall_score"], 8.6)
        self.assertEqual(data["scores"], {"performance": 10.0, "seo": 9.0})
        self.assertEqual([i["status"] for i in data["issues"]], ["CRITICAL", "WARNING"])
        self.assertEqual(data["not_found"], ["https://example.test/manca.html"])
        args = json.loads(log.read_text(encoding="utf-8"))
        self.assertIn("--output-html-report=", args)
        self.assertIn("--max-visited-urls=100", args)
        cwd = Path((self.tmp / "cwd.txt").read_text(encoding="utf-8"))
        self.assertFalse(cwd.exists(), "la cartella temporanea del crawler deve essere rimossa")

    def test_lighthouse_summary_and_default_flags(self):
        tool, log = self.record_args_tool("print(json.dumps(" + repr(LIGHTHOUSE_REPORT) + "))")
        r = self.run_wrapper("common/seo/lighthouse_audit.it.py", "https://example.test/", "--bin", tool)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("punteggi: seo 92", r.stdout)
        self.assertIn("audit non superati: 1", r.stdout)
        self.assertIn("- image-alt: Immagini senza alt", r.stdout)
        self.assertIn("largest-contentful-paint 1.2 s", r.stdout)
        args = json.loads(log.read_text(encoding="utf-8"))
        self.assertIn("--chrome-flags=--headless=new --no-sandbox", args)
        self.assertIn("--output=json", args)
        r2 = self.run_wrapper(
            "common/seo/lighthouse_audit.it.py", "https://example.test/", "--bin", tool, "--chrome-flags=--headless"
        )
        self.assertEqual(r2.returncode, 0, r2.stderr)
        self.assertIn("--chrome-flags=--headless", json.loads(log.read_text(encoding="utf-8")))
        bad = self.run_wrapper(
            "common/seo/lighthouse_audit.it.py", "https://example.test/", "--bin", tool, "--categories", "foo"
        )
        self.assertEqual(bad.returncode, 2)

    def test_lighthouse_runtime_error(self):
        report = {"runtimeError": {"code": "CHROME_INTERSTITIAL_ERROR", "message": "pagina non caricata"}}
        tool = self.fake_tool("print(json.dumps(" + repr(report) + ")); sys.exit(1)")
        r = self.run_wrapper("common/seo/lighthouse_audit.it.py", "https://example.test/", "--bin", tool)
        self.assertEqual(r.returncode, 1)
        self.assertIn("CHROME_INTERSTITIAL_ERROR", r.stderr)

    def test_axe_summary_and_load_error(self):
        tool, log = self.record_args_tool("print(json.dumps(" + repr(AXE_RESULTS) + "))")
        r = self.run_wrapper("common/qa/axe_audit.it.py", "https://example.test/", "--bin", tool)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("violazioni: 1 (critical 0  serious 1", r.stdout)
        self.assertIn("html-has-lang [wcag2a,wcag311]", r.stdout)
        args = json.loads(log.read_text(encoding="utf-8"))
        self.assertIn("--stdout", args)
        self.assertIn("wcag22aa", args[args.index("--tags") + 1])
        strict = self.run_wrapper(
            "common/qa/axe_audit.it.py", "https://example.test/", "--bin", tool, "--fail-on-violations"
        )
        self.assertEqual(strict.returncode, 1)
        error_page = [dict(AXE_RESULTS[0], url="chrome-error://chromewebdata/", violations=[])]
        tool2 = self.fake_tool("print(json.dumps(" + repr(error_page) + "))")
        failed = self.run_wrapper("common/qa/axe_audit.it.py", "https://example.test/", "--bin", tool2)
        self.assertEqual(failed.returncode, 1)
        self.assertIn("non caricata", failed.stdout + failed.stderr)


class DocsInputTests(WrapperTestCase):
    def test_trafilatura_requires_input(self):
        r = self.run_wrapper("common/docs/trafilatura_extract.it.py")
        self.assertEqual(r.returncode, 2)
        self.assertRegex(r.stderr, "nessun input|input HTML vuoto")
        bad = self.run_wrapper("common/docs/trafilatura_extract.it.py", "--url", "notaurl")
        self.assertEqual(bad.returncode, 2)
        missing = self.run_wrapper("common/docs/trafilatura_extract.it.py", "--input", str(self.tmp / "manca.html"))
        self.assertEqual(missing.returncode, 2)

    def test_normattiva_input_checks(self):
        r = self.run_wrapper("common/docs/normattiva_md.it.py")
        self.assertEqual(r.returncode, 2)
        host = self.run_wrapper("common/docs/normattiva_md.it.py", "--url", "https://example.test/legge")
        self.assertEqual(host.returncode, 2)
        self.assertIn("normattiva.it", host.stderr)
        xml = self.tmp / "l.xml"
        xml.write_text(AKN, encoding="utf-8")
        art = self.run_wrapper("common/docs/normattiva_md.it.py", "--input", str(xml), "--art", "quattro")
        self.assertEqual(art.returncode, 2)

    def test_markitdown_missing_file(self):
        r = self.run_wrapper("common/docs/markitdown_convert.it.py", str(self.tmp / "manca.pdf"))
        self.assertEqual(r.returncode, 2)
        self.assertIn("non trovato", r.stderr)

    def test_headroom_input_checks(self):
        r = self.run_wrapper("common/llm/headroom_compress.it.py", str(self.tmp / "manca.log"))
        self.assertEqual(r.returncode, 2)
        empty = self.tmp / "vuoto.log"
        empty.write_text("   \n", encoding="utf-8")
        r2 = self.run_wrapper("common/llm/headroom_compress.it.py", str(empty))
        self.assertEqual(r2.returncode, 2)
        self.assertIn("vuoto", r2.stderr)


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        pass


class RealSmokeTests(WrapperTestCase):
    """Smoke test reali e offline: eseguiti solo se il tool e' installato."""

    site: Path
    server: ThreadingHTTPServer
    thread: threading.Thread
    base: str

    @classmethod
    def setUpClass(cls) -> None:
        cls.site = Path(tempfile.mkdtemp(prefix="wrapper-site-"))
        (cls.site / "index.html").write_text(HTML, encoding="utf-8")
        handler = partial(_QuietHandler, directory=str(cls.site))
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        shutil.rmtree(cls.site, ignore_errors=True)

    @unittest.skipUnless(tool_available("trafilatura"), "trafilatura non installato")
    def test_trafilatura_stdin_and_file(self):
        r = self.run_wrapper("common/docs/trafilatura_extract.it.py", stdin=HTML)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("paragrafo di prova", r.stdout)
        self.assertNotIn("DependencyWarning", r.stderr)
        html = self.tmp / "p.html"
        html.write_text(HTML, encoding="utf-8")
        md = self.run_wrapper("common/docs/trafilatura_extract.it.py", "--input", str(html), "--format", "markdown")
        self.assertEqual(md.returncode, 0, md.stderr)
        self.assertIn("# Titolo principale", md.stdout)
        js = self.run_wrapper("common/docs/trafilatura_extract.it.py", "--input", str(html), "--format", "json")
        self.assertEqual(js.returncode, 0, js.stderr)
        self.assertIn("text", json.loads(js.stdout))

    @unittest.skipUnless(tool_available("markitdown"), "markitdown non installato")
    def test_markitdown_file_and_stdin(self):
        csv = self.tmp / "t.csv"
        csv.write_text("a,b\n1,2\n", encoding="utf-8")
        r = self.run_wrapper("common/docs/markitdown_convert.it.py", str(csv))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("| a | b |", r.stdout)
        s = self.run_wrapper("common/docs/markitdown_convert.it.py", "-", "--extension", ".csv", stdin="x,y\n3,4\n")
        self.assertEqual(s.returncode, 0, s.stderr)
        self.assertIn("| x | y |", s.stdout)
        out = self.tmp / "sub" / "t.md"
        o = self.run_wrapper("common/docs/markitdown_convert.it.py", str(csv), "--output", str(out))
        self.assertEqual(o.returncode, 0, o.stderr)
        self.assertIn("| 1 | 2 |", out.read_text(encoding="utf-8"))

    @unittest.skipUnless(tool_available("normattiva2md"), "normattiva2md non installato")
    def test_normattiva_local_xml(self):
        xml = self.tmp / "legge.xml"
        xml.write_text(AKN, encoding="utf-8")
        r = self.run_wrapper("common/docs/normattiva_md.it.py", "--input", str(xml))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Art. 1.", r.stdout)
        self.assertIn("Art. 2.", r.stdout)
        art = self.run_wrapper("common/docs/normattiva_md.it.py", "--input", str(xml), "--art", "2")
        self.assertEqual(art.returncode, 0, art.stderr)
        self.assertIn("Art. 2.", art.stdout)
        self.assertNotIn("Art. 1.", art.stdout)
        missing = self.run_wrapper("common/docs/normattiva_md.it.py", "--input", str(xml), "--art", "99")
        self.assertEqual(missing.returncode, 1)

    @unittest.skipUnless(headroom_python_available(), "headroom non installato")
    def test_headroom_log_and_json(self):
        log = self.tmp / "app.log"
        lines = [f"2026-12-24T10:{i % 60:02d}:00 INFO worker processed job {i} status=ok" for i in range(380)]
        lines += [f"2026-12-24T11:00:0{k} ERROR db connection failed host=db{k}" for k in range(9)]
        log.write_text("\n".join(lines) + "\n", encoding="utf-8")
        workspace_before = Path.home() / ".headroom"
        stamp = workspace_before.stat().st_mtime if workspace_before.exists() else None
        r = self.run_wrapper("common/llm/headroom_compress.it.py", str(log), "--format", "json")
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertGreater(data["tokens_before"], data["tokens_after"])
        self.assertIn("ERROR db connection failed", data["content"])
        lossless = self.run_wrapper("common/llm/headroom_compress.it.py", str(log), "--lossless", "--format", "json")
        self.assertEqual(lossless.returncode, 0, lossless.stderr)
        self.assertEqual(json.loads(lossless.stdout)["mode"], "lossless")
        payload = json.dumps([{"id": i, "name": f"item {i}", "status": "active"} for i in range(300)])
        js = self.run_wrapper("common/llm/headroom_compress.it.py", "--stats", stdin=payload)
        self.assertEqual(js.returncode, 0, js.stderr)
        self.assertIn("risparmio", js.stderr)
        if stamp is not None:
            self.assertEqual(workspace_before.stat().st_mtime, stamp, "headroom non deve scrivere in ~/.headroom")

    @unittest.skipUnless(tool_available("seo-audit"), "seo-audit non installato")
    def test_seo_audit_local_site(self):
        r = self.run_wrapper(
            "common/seo/seo_audit.it.py",
            self.base,
            "--max-pages",
            "3",
            "--no-field-data",
            "--no-live-bots",
            "--format",
            "json",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertIsInstance(data["seo_score"], int | float)
        self.assertIn("P2", data["findings_count"])

    @unittest.skipUnless(tool_available("siteone-crawler"), "siteone-crawler non installato")
    def test_siteone_local_site(self):
        cwd = self.tmp / "lavoro"
        cwd.mkdir()
        r = subprocess.run(
            [
                sys.executable,
                str(ROOT / "common/seo/siteone_crawler.it.py"),
                self.base,
                "--max-urls",
                "10",
                "--format",
                "json",
            ],
            capture_output=True,
            text=True,
            cwd=cwd,
            timeout=300,
            check=False,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertIsInstance(data["overall_score"], int | float)
        self.assertEqual(list(cwd.iterdir()), [], "siteone non deve lasciare file nella cartella corrente")

    @unittest.skipUnless(
        tool_available("lighthouse") and shutil.which("google-chrome") is not None, "lighthouse/Chrome non installati"
    )
    def test_lighthouse_local_site(self):
        r = self.run_wrapper(
            "common/seo/lighthouse_audit.it.py", self.base + "/", "--categories", "seo", "--format", "json"
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertIn("seo", data["scores"])

    @unittest.skipUnless(tool_available("axe"), "axe non installato")
    def test_axe_local_site(self):
        r = self.run_wrapper("common/qa/axe_audit.it.py", self.base + "/", "--format", "json")
        if r.returncode != 0 and "This version of ChromeDriver only supports Chrome version" in r.stderr:
            self.skipTest(f"ChromeDriver/Chromium mismatch nell'ambiente: {r.stderr.strip().splitlines()[-1]}")
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        ids = [v["id"] for v in data["pages"][0]["violations"]]
        self.assertIn("html-has-lang", ids)


if __name__ == "__main__":
    unittest.main()
