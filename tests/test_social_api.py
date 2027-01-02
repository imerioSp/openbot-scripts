import os
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))

import importlib.util

_s_spec = importlib.util.spec_from_file_location(
    "social_api", Path(__file__).resolve().parents[1] / "common" / "social_api.it.py"
)
assert _s_spec is not None
s = importlib.util.module_from_spec(_s_spec)
sys.modules["social_api"] = s
assert _s_spec is not None
assert _s_spec.loader is not None
_s_spec.loader.exec_module(s)


class ParserTests(unittest.TestCase):
    def setUp(self):
        self.parser = s.build_parser()

    def test_youtube_status(self):
        ns = self.parser.parse_args(["youtube", "status", "abc123"])
        self.assertIs(ns.func, s.yt_status)
        self.assertEqual(ns.video_id, "abc123")

    def test_instagram_schedule_enqueues(self):
        ns = self.parser.parse_args(
            [
                "instagram",
                "schedule",
                "--image-url",
                "https://x/y.jpg",
                "--caption",
                "ciao",
                "--at",
                "2030-01-01T10:00:00+00:00",
            ]
        )
        self.assertEqual(ns.platform, "instagram")
        self.assertEqual(ns.at, "2030-01-01T10:00:00+00:00")

    def test_tiktok_publish_defaults(self):
        ns = self.parser.parse_args(["tiktok", "publish", "--file", "v.mp4"])
        self.assertIsNone(ns.privacy)
        self.assertFalse(ns.disable_comment)

    def test_global_format_and_notion(self):
        ns = self.parser.parse_args(["--format", "table", "--notion", "queue", "list"])
        self.assertEqual(ns.format, "table")
        self.assertTrue(ns.notion)


class OutputTests(unittest.TestCase):
    def test_notion_mapping(self):
        rec = s.record(
            "youtube",
            title="Titolo",
            description="Desc",
            tags=["a", "b"],
            language="it",
            channel="DemoChannel",
            url="https://youtu.be/x",
            scheduled_at="2030-01-01T00:00:00Z",
        )
        fields = s.notion_fields(rec)
        self.assertEqual(fields["Name"], "Titolo")
        self.assertEqual(fields["Titolo YouTube"], "Titolo")
        self.assertEqual(fields["Tag"], "a, b")
        self.assertEqual(fields["Lingua"], "IT")
        self.assertEqual(fields["Link YouTube"], "https://youtu.be/x")
        self.assertEqual(fields["Stato Monetizzazione"], "Da verificare")

    def test_redaction(self):
        os.environ["IG_ACCESS_TOKEN"] = "segreto-123456"
        try:
            self.assertEqual(s._redact("token segreto-123456 qui"), "token *** qui")
        finally:
            del os.environ["IG_ACCESS_TOKEN"]

    def test_record_drops_none(self):
        rec = s.record("tiktok", id="1")
        self.assertNotIn("title", rec)
        self.assertEqual(rec["platform"], "tiktok")


class DryRunTests(unittest.TestCase):
    def test_instagram_publish_dry_run(self):
        ns = Namespace(
            caption="ciao",
            caption_file=None,
            image_url="https://x/y.jpg",
            video_url=None,
            media_type=None,
            wait_timeout=1,
            dry_run=True,
        )
        rows = s.ig_publish(ns)
        self.assertEqual(rows[0]["status"], "dry-run")
        self.assertIn("create_container", rows[0]["note"])

    def test_tiktok_publish_dry_run(self):
        ns = Namespace(
            title="t",
            privacy="SELF_ONLY",
            disable_comment=False,
            disable_duet=False,
            disable_stitch=False,
            video_cover_timestamp_ms=None,
            video_url="https://x/v.mp4",
            file=None,
            dry_run=True,
        )
        rows = s.tt_publish(ns)
        self.assertEqual(rows[0]["status"], "dry-run")
        self.assertIn("PULL_FROM_URL", rows[0]["note"])

    def test_youtube_schedule_dry_run(self):
        ns = Namespace(video_id="abc", at="2030-01-01T10:00:00+00:00", dry_run=True)
        rows = s.yt_schedule(ns)
        self.assertEqual(rows[0]["status"], "dry-run")
        self.assertEqual(rows[0]["scheduled_at"], "2030-01-01T10:00:00Z")


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.queue_file = str(Path(self.tmp.name) / "queue.json")

    def tearDown(self):
        self.tmp.cleanup()

    def _ns(self, **extra):
        base = {
            "queue_file": self.queue_file,
            "at": "2030-01-01T10:00:00+00:00",
            "format": "json",
            "notion": False,
            "title": "t",
            "caption": "ciao",
            "caption_file": None,
            "image_url": "https://x/y.jpg",
            "video_url": None,
            "media_type": None,
            "wait_timeout": 1,
            "dry_run": False,
        }
        base.update(extra)
        return Namespace(**base)

    def test_enqueue_list_cancel(self):
        ns = self._ns()
        result = s.enqueue(ns, "instagram", "publish")
        self.assertEqual(result[0]["status"], "queued")
        items = s._load_queue(Path(self.queue_file))["items"]
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["platform"], "instagram")
        self.assertNotIn("func", items[0]["payload"])

        listed = s.queue_list(ns)
        self.assertEqual(listed[0]["id"], items[0]["id"])

        ns.queue_id = items[0]["id"]
        cancelled = s.queue_cancel(ns)
        self.assertEqual(cancelled[0]["status"], "cancelled")
        self.assertEqual(s._load_queue(Path(self.queue_file))["items"][0]["status"], "cancelled")

    def test_enqueue_rejects_past_date(self):
        ns = self._ns(at="2000-01-01T00:00:00+00:00")
        with self.assertRaises(SystemExit):
            s.enqueue(ns, "instagram", "publish")

    def test_run_empty_queue(self):
        ns = self._ns()
        rows = s.queue_run(ns)
        self.assertEqual(rows[0]["status"], "empty")


if __name__ == "__main__":
    unittest.main()
