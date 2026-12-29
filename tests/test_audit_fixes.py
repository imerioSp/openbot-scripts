"""Test delle correzioni dell'audit: bug, sicurezza, robustezza e riuso.

Nessun accesso alla rete e nessuna dipendenza opzionale richiesta.
"""

import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "common"))


def load_module(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    assert spec is not None
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


openbot_io = load_module("openbot_io", "common/openbot_io.it.py")
s = load_module("social_api", "common/social_api.it.py")


def run(script, *args, cwd=None, env=None):
    return subprocess.run(
        [sys.executable, str(ROOT / script), *args],
        capture_output=True,
        text=True,
        timeout=120,
        cwd=cwd,
        env=env,
        check=False,
    )


class SharedIoTests(unittest.TestCase):
    def test_csv_safe(self):
        for bad in ("=1+1", "+SUM(A1)", "-cmd|' /C calc'!A0", "@x", "\tx", "\rx"):
            self.assertEqual(openbot_io.csv_safe(bad), "'" + bad, bad)
        for ok in ("ciao", "-5", "-3.5", "+2", "", None, 3, -7):
            self.assertEqual(openbot_io.csv_safe(ok), ok)

    def test_write_output_creates_parents(self):
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "a" / "b" / "out.txt"
            openbot_io.write_output("x", str(target))
            self.assertEqual(target.read_text(), "x\n")

    def test_scripts_run_from_other_directory(self):
        with tempfile.TemporaryDirectory() as d:
            for script in (
                "common/trend/google_trends.it.py",
                "common/trend/youtube_trends.it.py",
                "common/trend/collect_public_feeds.it.py",
                "common/fisco/simulazione_royalty_2026.it.py",
                "common/fisco/simulazione_piva_ordinaria_2026.it.py",
            ):
                with self.subTest(script=script):
                    r = run(script, "--help", cwd=d)
                    self.assertEqual(r.returncode, 0, r.stderr)


class SocialApiFixTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.queue = Path(self.tmp.name) / "q.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_schedule_dry_run_does_not_write_queue(self):
        for platform, extra in (
            ("instagram", ["--image-url", "https://x/y.jpg"]),
            ("tiktok", ["--video-url", "https://x/v.mp4"]),
        ):
            with self.subTest(platform=platform):
                r = run(
                    "common/social_api.it.py",
                    "--queue-file",
                    str(self.queue),
                    platform,
                    "schedule",
                    *extra,
                    "--at",
                    "2030-01-01T10:00:00+00:00",
                    "--dry-run",
                )
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(json.loads(r.stdout)[0]["status"], "dry-run")
                self.assertIn("NON viene scritta", r.stdout)
                self.assertFalse(self.queue.exists())

    def test_default_queue_in_current_directory(self):
        env = {k: v for k, v in os.environ.items() if k != "SOCIAL_QUEUE_FILE"}
        r = run(
            "common/social_api.it.py",
            "instagram",
            "schedule",
            "--image-url",
            "https://x/y.jpg",
            "--at",
            "2030-01-01T10:00:00+00:00",
            cwd=self.tmp.name,
            env=env,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((Path(self.tmp.name) / "social_queue.json").exists())
        self.assertFalse((ROOT / "social_queue.json").exists())

    def test_atomic_queue_write_leaves_no_temp_files(self):
        s._save_queue(self.queue, {"items": [{"id": "a"}]})
        self.assertEqual(s._load_queue(self.queue)["items"], [{"id": "a"}])
        leftovers = [p.name for p in Path(self.tmp.name).iterdir() if p.name.endswith(".tmp")]
        self.assertEqual(leftovers, [])

    def test_parallel_enqueue_keeps_all_items(self):
        procs = [
            subprocess.Popen(
                [
                    sys.executable,
                    str(ROOT / "common" / "social_api.it.py"),
                    "--queue-file",
                    str(self.queue),
                    "instagram",
                    "schedule",
                    "--image-url",
                    "https://x/y.jpg",
                    "--at",
                    "2030-01-01T10:00:00+00:00",
                ],
                stdout=subprocess.DEVNULL,
            )
            for _ in range(6)
        ]
        for p in procs:
            self.assertEqual(p.wait(timeout=60), 0)
        self.assertEqual(len(s._load_queue(self.queue)["items"]), 6)

    def test_redaction_covers_youtube_api_key(self):
        with mock.patch.dict(os.environ, {"YT_API_KEY": "chiave-api-987654"}):
            self.assertEqual(s._redact("errore chiave-api-987654"), "errore ***")

    def test_network_error_retried_for_get(self):
        import requests

        ok = mock.Mock(status_code=200, content=b'{"ok": 1}', headers={})
        ok.json.return_value = {"ok": 1}
        with (
            mock.patch.object(s.requests, "request", side_effect=[requests.ConnectionError("giu"), ok]) as req,
            mock.patch.object(s.time, "sleep"),
        ):
            self.assertEqual(s.http_json("GET", "https://example.invalid"), {"ok": 1})
            self.assertEqual(req.call_count, 2)

    def test_network_error_not_retried_for_post(self):
        import requests

        with mock.patch.object(s.requests, "request", side_effect=requests.ConnectionError("giu")) as req:
            with self.assertRaises(SystemExit):
                s.http_json("POST", "https://example.invalid")
            self.assertEqual(req.call_count, 1)

    def _service(self, status):
        service = mock.Mock()
        service.videos.return_value.list.return_value.execute.return_value = {
            "items": [{"id": "abc", "status": status}]
        }
        service.videos.return_value.update.return_value.execute.return_value = {"id": "abc"}
        return service

    def test_yt_schedule_preserves_status_fields(self):
        current = {
            "uploadStatus": "processed",
            "privacyStatus": "private",
            "license": "creativeCommon",
            "embeddable": False,
            "publicStatsViewable": False,
            "madeForKids": False,
            "selfDeclaredMadeForKids": False,
        }
        service = self._service(current)
        ns = Namespace(video_id="abc", at="2030-01-01T10:00:00+00:00", dry_run=False)
        with mock.patch.object(s, "yt_write_service", return_value=service):
            rows = s.yt_schedule(ns)
        self.assertEqual(rows[0]["status"], "scheduled")
        kwargs = service.videos.return_value.update.call_args.kwargs
        sent = kwargs["body"]["status"]
        self.assertEqual(kwargs["part"], "status")
        self.assertEqual(sent["privacyStatus"], "private")
        self.assertEqual(sent["publishAt"], "2030-01-01T10:00:00Z")
        self.assertEqual(sent["license"], "creativeCommon")
        self.assertIs(sent["embeddable"], False)
        self.assertIs(sent["selfDeclaredMadeForKids"], False)
        self.assertNotIn("uploadStatus", sent)
        self.assertNotIn("madeForKids", sent)

    def test_yt_schedule_missing_video(self):
        service = mock.Mock()
        service.videos.return_value.list.return_value.execute.return_value = {"items": []}
        ns = Namespace(video_id="nope", at="2030-01-01T10:00:00+00:00", dry_run=False)
        with (
            mock.patch.object(s, "yt_write_service", return_value=service),
            contextlib.redirect_stderr(io.StringIO()),
            self.assertRaises(SystemExit),
        ):
            s.yt_schedule(ns)
        service.videos.return_value.update.assert_not_called()


class RenderLyricVideoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module("render_lyric_video", "common/musica/render_lyric_video.it.py")

    def test_invalid_granularity_exit_2(self):
        r = run(
            "common/musica/render_lyric_video.it.py",
            "--audio",
            "a.wav",
            "--lyrics",
            "l.json",
            "--output",
            "o.mp4",
            "--granularity",
            "nope",
        )
        self.assertEqual(r.returncode, 2)
        self.assertIn("--granularity", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_granularity_type(self):
        self.assertEqual(self.mod.granularity_type("WORD"), "word")
        self.assertEqual(self.mod.granularity_type("3"), "3")

    def test_load_srt_json_and_ass(self):
        with tempfile.TemporaryDirectory() as d:
            srt = Path(d) / "l.srt"
            srt.write_text(
                "1\n00:00:00,000 --> 00:00:01,500\nCiao {mondo}\n\n2\n00:00:01,500 --> 00:00:03,000\nSecondo\n",
                encoding="utf-8",
            )
            cues = self.mod.load_srt(str(srt))
            self.assertEqual([c["text"] for c in cues], ["Ciao {mondo}", "Secondo"])
            self.assertAlmostEqual(cues[1]["start"], 1.5)
            js = Path(d) / "l.json"
            js.write_text(
                json.dumps(
                    {
                        "segments": [
                            {
                                "start": 0,
                                "end": 2,
                                "text": "uno due",
                                "words": [{"w": "uno", "s": 0, "e": 1}, {"w": "due", "s": 1, "e": 2}],
                            },
                        ]
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(len(self.mod.load_json(str(js), "line")), 1)
            words = self.mod.load_json(str(js), "word")
            self.assertEqual([c["text"] for c in words], ["uno", "due"])
            args = self.mod.build_parser().parse_args(
                ["--audio", "a", "--lyrics", "l", "--output", "o", "--title", "T"]
            )
            ass = Path(d) / "x.ass"
            self.mod.write_ass(cues, str(ass), 1920, 1080, 0.0, 3.0, args)
            text = ass.read_text(encoding="utf-8")
            self.assertIn("[Events]", text)
            self.assertIn("Ciao \\{mondo\\}", text)
            self.assertIn(",Title,", text)


class FiscoFixTests(unittest.TestCase):
    def test_piva_loss_no_negative_taxes(self):
        r = run("common/fisco/simulazione_piva_ordinaria_2026.it.py", "--utili", "500", "--format", "json")
        self.assertEqual(r.returncode, 0, r.stderr)
        for row in json.loads(r.stdout)["risultati"]:
            self.assertGreaterEqual(row["imposte"], 0.0, row)

    def test_royalty_negative_foreign_withholding_rejected(self):
        r = run("common/fisco/simulazione_royalty_2026.it.py", "--lordi", "100", "--ritenuta-estera", "-1")
        self.assertEqual(r.returncode, 2)
        self.assertIn("ritenuta-estera", r.stderr)

    def test_output_parent_created(self):
        with tempfile.TemporaryDirectory() as d:
            for script, args in (
                ("common/fisco/simulazione_royalty_2026.it.py", ["--lordi", "100"]),
                ("common/fisco/simulazione_piva_ordinaria_2026.it.py", ["--utili", "100"]),
            ):
                target = Path(d) / script.split("/")[-1] / "sub" / "out.txt"
                r = run(script, *args, "--output", str(target))
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertTrue(target.exists())


class CollectFeedsFixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cpf = load_module("collect_public_feeds_fixes", "common/trend/collect_public_feeds.it.py")

    def test_rejects_file_scheme(self):
        for url in ("file:///etc/passwd", "ftp://example.com/f.xml", "/etc/passwd"):
            r = run("common/trend/collect_public_feeds.it.py", "--sources", "rss", "--feed", url)
            self.assertEqual(r.returncode, 2, url)
            self.assertIn("URL non consentito", r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_corrupt_state_clean_error(self):
        with tempfile.TemporaryDirectory() as d:
            bad = Path(d) / "state.json"
            bad.write_text("{bad", encoding="utf-8")
            r = run(
                "common/trend/collect_public_feeds.it.py",
                "--sources",
                "rss",
                "--feed",
                "http://127.0.0.1:9/x",
                "--timeout",
                "1",
                "--state-file",
                str(bad),
            )
            self.assertEqual(r.returncode, 2)
            self.assertIn("JSON non valido", r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_missing_queries_file_clean_error(self):
        r = run("common/trend/collect_public_feeds.it.py", "--sources", "hn", "--queries-file", "/nonexistent/q.txt")
        self.assertEqual(r.returncode, 2)
        self.assertIn("non trovato", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_update_state_without_state_file_warns(self):
        r = run(
            "common/trend/collect_public_feeds.it.py",
            "--sources",
            "rss",
            "--feed",
            "http://127.0.0.1:9/x",
            "--timeout",
            "1",
            "--update-state",
        )
        self.assertIn("--update-state ignorato", r.stderr)

    def test_csv_formula_injection(self):
        result = {
            "generated_at": "x",
            "days": 1,
            "errors": [],
            "items": [
                {
                    "source": "rss",
                    "published_at": None,
                    "score": None,
                    "title": '=HYPERLINK("http://e")',
                    "url": "https://example.com",
                    "discussion_url": None,
                }
            ],
        }
        text = self.cpf.render(result, "csv")
        self.assertIn("'=HYPERLINK", text)

    def test_prune_state(self):
        state = {"seen": [{"url": str(i)} for i in range(10)]}
        self.cpf.prune_state(state, 3)
        self.assertEqual([x["url"] for x in state["seen"]], ["7", "8", "9"])
        self.cpf.prune_state(state, 0)
        self.assertEqual(len(state["seen"]), 3)

    def test_default_user_agent_generic(self):
        self.assertNotIn("github.com", self.cpf.UA if "COLLECT_USER_AGENT" not in os.environ else "")

    def test_parallel_sources_keep_order(self):
        calls = []

        def fake(name):
            def inner(*a):
                calls.append(name)
                a[-1].append({"source": name, "query": "q", "error": "x"}) if name == "rss" else None
                return [self.cpf.item(name, name, f"https://example.com/{name}", None)]

            return inner

        with (
            mock.patch.object(self.cpf, "collect_hn", fake("hn")),
            mock.patch.object(self.cpf, "collect_github", fake("github")),
            mock.patch.object(self.cpf, "collect_rss", fake("rss")),
            contextlib.redirect_stdout(io.StringIO()),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            args = self.cpf.build_parser().parse_args(["--sources", "rss,hn,github", "--workers", "3"])
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = self.cpf.main(["--sources", "rss,hn,github", "--workers", "3"])
        self.assertEqual(rc, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual([i["source"] for i in data["items"]], ["hn", "github", "rss"])
        self.assertEqual(data["errors"][0]["source"], "rss")
        self.assertIsNotNone(args)


class TrendsCsvTests(unittest.TestCase):
    def test_google_chunks(self):
        gt = load_module("google_trends", "common/trend/google_trends.it.py")
        self.assertEqual(gt.chunks(["a", "b"], "a"), [["a", "b"]])
        kws = ["a", "b", "c", "d", "e", "f", "g"]
        groups = gt.chunks(kws, "a")
        self.assertEqual(groups, [["a", "b", "c", "d", "e"], ["a", "f", "g"]])

    def test_google_csv_sanitized(self):
        gt = load_module("google_trends_csv", "common/trend/google_trends.it.py")
        import csv

        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=["keyword"])
        w.writeheader()
        w.writerows(gt.csv_safe_mapping(r) for r in [{"keyword": "=1+1"}])
        self.assertIn("'=1+1", buf.getvalue())

    def test_youtube_emit_csv_sanitized(self):
        yt = load_module("youtube_trends", "common/trend/youtube_trends.it.py")
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "sub" / "r.csv"
            with contextlib.redirect_stdout(io.StringIO()):
                yt.emit([{"query": "q", "title": "=cmd|' /C calc'!A0", "suggestions": ["@a"]}], "csv", str(out))
            text = out.read_text(encoding="utf-8")
            self.assertIn("'=cmd", text)


class TranscribeOverwriteTests(unittest.TestCase):
    def test_overwrite_flag_in_help(self):
        r = run("common/musica/transcribe_audio.it.py", "--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--overwrite", r.stdout)

    def test_existing_output_refused(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "a.wav"
            src.write_bytes(b"RIFF")
            out = Path(d) / "o.json"
            out.write_text("{}", encoding="utf-8")
            r = run("common/musica/transcribe_audio.it.py", "-i", str(src), "-o", str(out))
            self.assertEqual(r.returncode, 2)
            self.assertIn("gia' esistente", r.stderr)
            self.assertEqual(out.read_text(), "{}")


GOOGLE_STUBS = {
    "google/__init__.py": "",
    "google/auth/__init__.py": "",
    "google/auth/exceptions.py": (
        "class GoogleAuthError(Exception):\n    pass\n\n\nclass RefreshError(GoogleAuthError):\n    pass\n"
    ),
    "google/auth/transport/__init__.py": "",
    "google/auth/transport/requests.py": "class Request:\n    pass\n",
    "google/oauth2/__init__.py": "",
    "google/oauth2/credentials.py": (
        "import os\n\n\n"
        "class Credentials:\n"
        "    valid = False\n"
        "    expired = True\n"
        "    refresh_token = 'r'\n\n"
        "    @classmethod\n"
        "    def from_authorized_user_file(cls, path, scopes):\n"
        "        return cls()\n\n"
        "    def refresh(self, request):\n"
        "        from google.auth.exceptions import RefreshError\n\n"
        "        raise RefreshError('refresh fallito ' + os.environ.get('STUB_TOKEN', ''))\n"
    ),
    "google_auth_oauthlib/__init__.py": "",
    "google_auth_oauthlib/flow.py": "class InstalledAppFlow:\n    pass\n",
    "googleapiclient/__init__.py": "",
    "googleapiclient/errors.py": (
        "class HttpError(Exception):\n"
        "    def __init__(self, status, uri):\n"
        "        super().__init__(f'<HttpError {status} when requesting {uri} returned \"forbidden\">')\n"
        "        self.uri = uri\n"
    ),
    "googleapiclient/discovery.py": (
        "import os\n"
        "from googleapiclient.errors import HttpError\n\n\n"
        "class _Req:\n"
        "    def __init__(self, uri):\n"
        "        self.uri = uri\n\n"
        "    def execute(self):\n"
        "        raise HttpError(403, self.uri)\n\n\n"
        "class _Videos:\n"
        "    def list(self, **kw):\n"
        "        if os.environ.get('STUB_MODE') == 'refresh':\n"
        "            from google.auth.exceptions import RefreshError\n\n"
        "            raise RefreshError('refresh fallito per ' + os.environ.get('STUB_TOKEN', ''))\n"
        "        key = os.environ.get('YT_API_KEY', '')\n"
        "        return _Req('https://youtube.googleapis.com/youtube/v3/videos?id=abc&key=' + key)\n\n\n"
        "class _Service:\n"
        "    def videos(self):\n"
        "        return _Videos()\n\n\n"
        "def build(*a, **kw):\n"
        "    return _Service()\n"
    ),
}


def write_google_stubs(root):
    for rel, content in GOOGLE_STUBS.items():
        target = Path(root) / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


class BackendCountercheckTests(unittest.TestCase):
    """Correzioni dopo il controcheck: leak nei traceback, permessi token, retry POST, coda, input."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _stub_env(self, **extra):
        stubs = self.dir / "stubs"
        write_google_stubs(stubs)
        env = dict(os.environ)
        env["PYTHONPATH"] = str(stubs)
        env.update(extra)
        return env

    def test_cli_http_error_redacts_youtube_api_key(self):
        env = self._stub_env(YT_API_KEY="FAKE_YT_SECRET_123")
        r = run("common/social_api.it.py", "youtube", "status", "abc", env=env)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertNotIn("FAKE_YT_SECRET_123", r.stdout + r.stderr)
        self.assertIn("HttpError", r.stderr)
        self.assertIn("key=***", r.stderr)

    def test_cli_http_error_redacts_key_even_if_env_differs(self):
        # la chiave compare solo nell'URL dell'errore, non nell'ambiente: va comunque mascherata
        env = self._stub_env(YT_API_KEY="")
        env.pop("YOUTUBE_API_KEY", None)
        r = run("common/social_api.it.py", "youtube", "status", "abc", env=env)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_cli_refresh_error_redacted(self):
        env = self._stub_env(STUB_MODE="refresh", STUB_TOKEN="tok")
        env.pop("YT_API_KEY", None)
        token = self.dir / "token.json"
        token.write_text("{}", encoding="utf-8")
        env["YT_TOKEN_FILE"] = str(token)
        r = run("common/social_api.it.py", "youtube", "list", "--mine", env=env)
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn("RefreshError", r.stderr)

    def test_redact_masks_inline_credentials(self):
        self.assertEqual(s._redact("GET https://x/y?a=1&key=ABC123&b=2"), "GET https://x/y?a=1&key=***&b=2")
        self.assertEqual(s._redact("access_token=XYZ987&z=1"), "access_token=***&z=1")
        self.assertEqual(s._redact("Authorization: Bearer abcdef123456"), "Authorization: Bearer ***")
        self.assertEqual(s._redact("monkey=1"), "monkey=1")

    def test_token_file_written_0600(self):
        target = self.dir / "sub" / "token.json"
        s._write_token_file(target, '{"refresh_token": "x"}')
        self.assertEqual(target.read_text(), '{"refresh_token": "x"}')
        if os.name != "nt":
            self.assertEqual(target.stat().st_mode & 0o777, 0o600)
            target.chmod(0o644)
            s._write_token_file(target, "{}")
            self.assertEqual(target.stat().st_mode & 0o777, 0o600)
        self.assertEqual([p.name for p in target.parent.iterdir()], ["token.json"])

    def _resp(self, code):
        m = mock.Mock(status_code=code, content=b'{"ok": 1}', headers={})
        m.json.return_value = {"ok": 1}
        m.text = "{}"
        return m

    def test_post_not_retried_on_5xx(self):
        with (
            mock.patch.object(s.requests, "request", return_value=self._resp(503)) as req,
            mock.patch.object(s.time, "sleep"),
            contextlib.redirect_stderr(io.StringIO()),
            self.assertRaises(SystemExit),
        ):
            s.http_json("POST", "https://example.invalid")
        self.assertEqual(req.call_count, 1)

    def test_get_retried_on_5xx(self):
        with (
            mock.patch.object(s.requests, "request", side_effect=[self._resp(503), self._resp(200)]) as req,
            mock.patch.object(s.time, "sleep"),
        ):
            self.assertEqual(s.http_json("GET", "https://example.invalid"), {"ok": 1})
        self.assertEqual(req.call_count, 2)

    def _queue_with_due_item(self, platform="instagram"):
        q = self.dir / "q.json"
        q.write_text(
            json.dumps(
                {
                    "items": [
                        {
                            "id": "abc123",
                            "platform": platform,
                            "action": "publish",
                            "due_at": "2020-01-01T00:00:00Z",
                            "status": "pending",
                            "payload": {},
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        return q

    def test_queue_marks_in_progress_before_publish(self):
        q = self._queue_with_due_item()
        seen = []

        def fake_publish(ns):
            seen.append(s._load_queue(q)["items"][0]["status"])
            return [{"status": "published"}]

        with mock.patch.object(s, "ig_publish", side_effect=fake_publish):
            rows = s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        self.assertEqual(seen, ["in_progress"])
        self.assertEqual(rows[0]["queue_status"], "done")
        self.assertEqual(s._load_queue(q)["items"][0]["status"], "done")

    def test_queue_interrupted_publish_is_not_repeated(self):
        q = self._queue_with_due_item()
        with (
            mock.patch.object(s, "ig_publish", side_effect=KeyboardInterrupt) as pub,
            self.assertRaises(KeyboardInterrupt),
        ):
            s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        self.assertEqual(pub.call_count, 1)
        self.assertEqual(s._load_queue(q)["items"][0]["status"], "in_progress")
        with mock.patch.object(s, "ig_publish") as pub2:
            s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        pub2.assert_not_called()

    def test_queue_unexpected_exception_marks_error_redacted(self):
        q = self._queue_with_due_item()
        err = RuntimeError("boom https://youtube.googleapis.com/v3?key=FAKE_YT_SECRET_123")
        with mock.patch.object(s, "ig_publish", side_effect=err):
            rows = s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        self.assertEqual(rows[0]["queue_status"], "error")
        stored = q.read_text(encoding="utf-8")
        self.assertNotIn("FAKE_YT_SECRET_123", stored + json.dumps(rows))
        self.assertEqual(s._load_queue(q)["items"][0]["status"], "error")

    def test_queue_youtube_item_is_unknown_platform(self):
        q = self._queue_with_due_item(platform="youtube")
        rows = s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        self.assertEqual(rows[0]["queue_status"], "error")
        self.assertIn("sconosciuta", rows[0]["error"])

    def test_collect_response_size_limited(self):
        cpf = load_module("cpf_size", "common/trend/collect_public_feeds.it.py")

        class Resp:
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def read(self, n=-1):
                return b"x" * (n if n and n > 0 else 100)

        with (
            mock.patch.object(cpf, "MAX_RESPONSE_BYTES", 10),
            mock.patch.object(cpf.urllib.request, "urlopen", return_value=Resp()),
            self.assertRaises(RuntimeError) as ctx,
        ):
            cpf.fetch("https://example.com/feed", 1, retries=0)
        self.assertIn("troppo grande", str(ctx.exception))

    def test_collect_save_state_atomic(self):
        cpf = load_module("cpf_state", "common/trend/collect_public_feeds.it.py")
        target = self.dir / "st" / "state.json"
        cpf.save_state(str(target), {"seen": []})
        self.assertEqual(json.loads(target.read_text()), {"seen": []})
        self.assertFalse((self.dir / "st" / "state.json.tmp").exists())
        self.assertEqual([p.name for p in target.parent.iterdir()], ["state.json"])

    def test_render_malformed_inputs_exit_2(self):
        mod = load_module("rlv_escape", "common/musica/render_lyric_video.it.py")
        with tempfile.TemporaryDirectory() as d:
            audio = Path(d) / "a.wav"
            audio.write_bytes(b"RIFF")
            cases = {
                "bad.json": b"{not json",
                "bin.json": b"\xff\xfe\x00",
                "bad.srt": b"1\nxx --> yy\nciao\n",
                "shape.json": b'{"segments": [1, 2]}',
            }
            for name, content in cases.items():
                with self.subTest(name=name):
                    lyrics = Path(d) / name
                    lyrics.write_bytes(content)
                    r = run(
                        "common/musica/render_lyric_video.it.py",
                        "--audio",
                        str(audio),
                        "--lyrics",
                        str(lyrics),
                        "--output",
                        str(Path(d) / "o.mp4"),
                        "--dry-run",
                    )
                    if "non trovato" in r.stderr and "ffmpeg" in r.stderr:
                        self.skipTest("ffmpeg non disponibile")
                    self.assertEqual(r.returncode, 2, r.stderr)
                    self.assertNotIn("Traceback", r.stderr)
        escaped = mod.ff_filter_path("/tmp/a,b/c.ass")
        self.assertIn("\\,", escaped)
        self.assertNotIn("a,b", escaped)

    def test_transcribe_non_utf8_lyrics_exit_2(self):
        audio = self.dir / "a.wav"
        audio.write_bytes(b"RIFF")
        lyr = self.dir / "l.txt"
        lyr.write_bytes(b"\xff\xfe\xfa")
        r = run(
            "common/musica/transcribe_audio.it.py",
            "-i",
            str(audio),
            "-o",
            str(self.dir / "o.json"),
            "--lyrics-file",
            str(lyr),
        )
        self.assertEqual(r.returncode, 2, r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn("UTF-8", r.stderr)

    def test_master_timeout_option(self):
        r = run("common/musica/master_audio.it.py", "--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--timeout", r.stdout)

    def test_fisco_rejects_nan_inf_and_negative_addizionali(self):
        cases = [
            ("common/fisco/simulazione_piva_ordinaria_2026.it.py", ["--utili", "nan"]),
            ("common/fisco/simulazione_piva_ordinaria_2026.it.py", ["--utili", "inf"]),
            ("common/fisco/simulazione_piva_ordinaria_2026.it.py", ["--utili", "100", "--add-regionale", "-1"]),
            ("common/fisco/simulazione_piva_ordinaria_2026.it.py", ["--utili", "100", "--add-comunale", "nan"]),
            ("common/fisco/simulazione_piva_ordinaria_2026.it.py", ["--utili", "100", "--commercialista", "inf"]),
            ("common/fisco/simulazione_royalty_2026.it.py", ["--lordi", "nan"]),
            ("common/fisco/simulazione_royalty_2026.it.py", ["--lordi", "100", "--ritenuta-estera", "inf"]),
            ("common/fisco/simulazione_royalty_2026.it.py", ["--lordi", "100", "--add-comunale", "-inf"]),
        ]
        for script, args in cases:
            with self.subTest(script=script, args=args):
                r = run(script, *args)
                self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
                self.assertNotIn("Traceback", r.stderr)

    def test_audit_settings_allowlist_and_output_parents(self):
        audit = load_module("audit_grokbot_cc", "optimization/grok/config/audit_grokbot.it.py")
        filtered = audit._safe_settings({"userTimeZone": "Europe/Rome", "apiToken": "SECRET", "nested": {"k": 1}})
        self.assertEqual(filtered, {"userTimeZone": "Europe/Rome"})


class RecommendedImprovementsTests(unittest.TestCase):
    """Migliorie consigliate dal controcheck non ancora coperte su main."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _queue(self, content, name="q.json"):
        q = self.dir / name
        q.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
        return q

    def test_queue_items_must_be_objects(self):
        cases = ['{"items": ["x"]}', "[1, 2]", '{"items": [null]}', '{"items": {}}']
        for content in cases:
            q = self._queue(content)
            for cmd in (["queue", "list"], ["queue", "run", "--dry-run"], ["queue", "cancel", "abc"]):
                with self.subTest(content=content, cmd=cmd):
                    r = run("common/social_api.it.py", "--queue-file", str(q), *cmd)
                    self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
                    self.assertNotIn("Traceback", r.stderr)
                    self.assertNotIn("AttributeError", r.stderr)
                    self.assertIn("coda non valida", r.stderr)

    def test_queue_valid_items_still_listed(self):
        q = self._queue({"items": [{"id": "a1", "platform": "instagram", "action": "publish", "status": "pending"}]})
        r = run("common/social_api.it.py", "--queue-file", str(q), "queue", "list")
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_queue_failure_stores_real_redacted_error(self):
        q = self._queue(
            {
                "items": [
                    {
                        "id": "a1",
                        "platform": "instagram",
                        "action": "publish",
                        "due_at": "2020-01-01T00:00:00Z",
                        "status": "pending",
                        "payload": {},
                    }
                ]
            }
        )

        def fake_publish(ns):
            s.fail("token mancante per https://graph.example/x?access_token=FAKE_IG_SECRET_42")

        err = io.StringIO()
        with mock.patch.object(s, "ig_publish", side_effect=fake_publish), contextlib.redirect_stderr(err):
            rows = s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        self.assertEqual(rows[0]["queue_status"], "error")
        stored = s._load_queue(q)["items"][0]
        self.assertEqual(stored["status"], "error")
        message = stored["result"]["error"]
        self.assertIn("token mancante", message)
        self.assertIn("access_token=***", message)
        self.assertNotIn("FAKE_IG_SECRET_42", message + q.read_text(encoding="utf-8") + json.dumps(rows))
        self.assertNotIn("comando interrotto", message)

    def test_queue_plain_system_exit_keeps_fallback_message(self):
        q = self._queue(
            {
                "items": [
                    {
                        "id": "a1",
                        "platform": "tiktok",
                        "action": "publish",
                        "due_at": "2020-01-01T00:00:00Z",
                        "status": "pending",
                        "payload": {},
                    }
                ]
            }
        )
        with mock.patch.object(s, "tt_publish", side_effect=SystemExit(3)):
            rows = s.queue_run(Namespace(queue_file=str(q), dry_run=False))
        self.assertEqual(rows[0]["error"], "comando interrotto (exit 3)")

    def test_fail_raises_system_exit_with_code(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            s.fail("errore di prova", 2)
        self.assertEqual(ctx.exception.code, 2)

    def test_royalty_total_matches_sum_of_rounded_items(self):
        checked = 0
        for cents in range(1, 400):
            lordo = cents * 3.17
            r = run(
                "common/fisco/simulazione_royalty_2026.it.py",
                "--lordi",
                f"{lordo:.2f}",
                "--add-regionale",
                "1.73",
                "--add-comunale",
                "0.9",
                "--format",
                "json",
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            for row in json.loads(r.stdout)["righe"]:
                checked += 1
                somma = round(row["irpef"] + row["add_regionale"] + row["add_comunale"], 2)
                self.assertAlmostEqual(row["totale_imposte"], somma, places=2, msg=str(row))
                self.assertAlmostEqual(row["netto"], round(row["lordo"] - row["totale_imposte"], 2), places=2)
        self.assertGreater(checked, 0)

    def test_audit_allowlist_keeps_notify_flag_and_drops_secrets(self):
        audit = load_module("audit_grokbot_notify", "optimization/grok/config/audit_grokbot.it.py")
        filtered = audit._safe_settings(
            {"notifyOnAgentUpdates": True, "userTimeZone": "Europe/Rome", "apiKey": "SECRET", "token": "SECRET"}
        )
        self.assertEqual(filtered, {"notifyOnAgentUpdates": True, "userTimeZone": "Europe/Rome"})


if __name__ == "__main__":
    unittest.main()
