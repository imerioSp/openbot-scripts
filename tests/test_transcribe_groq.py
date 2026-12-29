"""Test offline del backend Groq di musica/transcribe_audio.it.py (mock HTTP, nessuna rete)."""

import importlib.util
import io
import json
import os
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "common" / "musica" / "transcribe_audio.it.py"

spec = importlib.util.spec_from_file_location("transcribe_audio", SCRIPT)
assert spec is not None and spec.loader is not None
ta = importlib.util.module_from_spec(spec)
assert spec is not None
assert spec.loader is not None
spec.loader.exec_module(ta)

FAKE = "gsk-fake-groq-key-111"

GROQ_RESPONSE = {
    "task": "transcribe",
    "language": "it",
    "duration": 4.2,
    "text": "ciao mondo bella",
    "segments": [
        {"id": 0, "start": 0.0, "end": 2.0, "text": " ciao mondo"},
        {"id": 1, "start": 2.0, "end": 4.2, "text": " bella"},
    ],
    "words": [
        {"word": "ciao", "start": 0.1, "end": 0.5},
        {"word": "mondo", "start": 0.6, "end": 1.2},
        {"word": "bella", "start": 2.1, "end": 2.8},
    ],
}


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class GroqBackendTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.audio = self.dir / "brano.mp3"
        self.audio.write_bytes(b"ID3fake-audio-bytes")

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, *extra, response=None, env=None):
        out = self.dir / "t.json"
        argv = ["-i", str(self.audio), "-o", str(out), "--backend", "groq", *extra]
        with mock.patch.dict(os.environ, env or {}, clear=False):
            if env is not None and "GROQ_API_KEY" not in env:
                os.environ.pop("GROQ_API_KEY", None)
            with mock.patch("urllib.request.urlopen", side_effect=response) as m:
                rc = ta.main(argv)
        return rc, out, (m.call_args[0][0] if m.call_args else None)

    def test_default_backend_is_local(self):
        args = ta.build_parser().parse_args(["-i", "a", "-o", "b"])
        self.assertEqual(args.backend, "local")
        self.assertEqual(args.groq_model, "whisper-large-v3-turbo")

    def test_groq_outputs_json_srt_txt(self):
        srt, txt = self.dir / "t.srt", self.dir / "t.txt"
        rc, out, req = self.run_main(
            "--srt", str(srt), "--txt", str(txt), "--language", "it",
            response=lambda req, timeout=None: FakeResponse(json.dumps(GROQ_RESPONSE).encode()),
            env={"GROQ_API_KEY": FAKE},
        )  # fmt: skip
        self.assertEqual(rc, 0)
        data = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(data["source"], "brano.mp3")
        self.assertEqual(data["backend"], "groq")
        self.assertEqual(data["model"], "whisper-large-v3-turbo")
        self.assertEqual(data["language"], "it")
        self.assertEqual(len(data["segments"]), 2)
        self.assertEqual(data["segments"][0]["text"], "ciao mondo")
        self.assertEqual([w["w"] for w in data["segments"][0]["words"]], ["ciao", "mondo"])
        self.assertEqual(data["segments"][1]["words"][0], {"w": "bella", "s": 2.1, "e": 2.8})
        self.assertIn("00:00:00,000 --> 00:00:02,000", srt.read_text(encoding="utf-8"))
        self.assertEqual(txt.read_text(encoding="utf-8"), "ciao mondo\nbella\n")
        # richiesta multipart
        self.assertEqual(req.full_url, "https://api.groq.com/openai/v1/audio/transcriptions")
        self.assertEqual(req.get_header("Authorization"), "Bearer " + FAKE)
        self.assertTrue(req.get_header("Content-type").startswith("multipart/form-data; boundary="))
        body = req.data
        self.assertIn(b'name="file"; filename="brano.mp3"', body)
        self.assertIn(b"ID3fake-audio-bytes", body)
        self.assertIn(b'name="model"\r\n\r\nwhisper-large-v3-turbo', body)
        self.assertIn(b'name="response_format"\r\n\r\nverbose_json', body)
        self.assertIn(b'name="timestamp_granularities[]"\r\n\r\nword', body)
        self.assertIn(b'name="language"\r\n\r\nit', body)
        self.assertNotIn(FAKE.encode(), body)

    def test_groq_model_override_and_no_word_timestamps(self):
        rc, out, req = self.run_main(
            "--groq-model", "whisper-large-v3", "--no-word-timestamps",
            response=lambda req, timeout=None: FakeResponse(json.dumps(GROQ_RESPONSE).encode()),
            env={"GROQ_API_KEY": FAKE},
        )  # fmt: skip
        self.assertEqual(rc, 0)
        self.assertIn(b'name="model"\r\n\r\nwhisper-large-v3\r\n', req.data)
        self.assertNotIn(b"\r\n\r\nword\r\n", req.data)
        data = json.loads(out.read_text(encoding="utf-8"))
        self.assertNotIn("words", data["segments"][0])

    def test_missing_key(self):
        rc, out, req = self.run_main(response=lambda req, timeout=None: None, env={})
        self.assertEqual(rc, 2)
        self.assertIsNone(req)
        self.assertFalse(out.exists())

    def test_http_error_redacts_key(self):
        err_body = json.dumps({"error": {"message": "Invalid API Key " + FAKE}}).encode()

        def boom(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, 401, "Unauthorized", {}, io.BytesIO(err_body))

        stderr = io.StringIO()
        with mock.patch("sys.stderr", stderr):
            rc, out, _req = self.run_main(response=boom, env={"GROQ_API_KEY": FAKE})
        self.assertEqual(rc, 2)
        self.assertIn("Groq HTTP 401", stderr.getvalue())
        self.assertNotIn(FAKE, stderr.getvalue())
        self.assertFalse(out.exists())

    def test_overwrite_rule_still_applies(self):
        out = self.dir / "t.json"
        out.write_text("{}", encoding="utf-8")
        rc, _out, req = self.run_main(response=lambda req, timeout=None: None, env={"GROQ_API_KEY": FAKE})
        self.assertEqual(rc, 2)
        self.assertIsNone(req)
        self.assertEqual(out.read_text(encoding="utf-8"), "{}")


if __name__ == "__main__":
    unittest.main()
