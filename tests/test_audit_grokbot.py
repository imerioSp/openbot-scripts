"""Test minimi per config/audit_grokbot.it.py (solo libreria standard, nessuna rete)."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "optimization" / "grok" / "config" / "audit_grokbot.it.py"


def run(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=120, check=False
    )


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.agents = base / "agents"
        self.skills = base / "workflows"
        good = (
            "Assistente per test (parla sempre in italiano, fuso Europe/Rome; disponibile dopo le 18:00). "
            "Usa script-python-condivisi e modelli free. Niente catene tra bot. " + "x" * 40
        )
        profiles = {
            "aaaa": {"name": "BuonoBot", "description": good, "title": ""},
            "bbbb": {
                "name": "VecchioBot",
                "description": "UNITO A BuonoBot: non prendo lavori nuovi. " + good,
                "title": "",
            },
            "cccc": {"name": "VuotoBot", "description": "VuotoBot", "title": ""},
        }
        for aid, prof in profiles.items():
            d = self.agents / aid
            d.mkdir(parents=True)
            (d / "profile.json").write_text(json.dumps(prof), encoding="utf-8")
            (d / "settings.json").write_text("{}", encoding="utf-8")
        self.settings = base / "settings.json"
        self.settings.write_text(
            json.dumps(
                {
                    "userTimeZone": "Europe/Rome",
                    "sidebarSections": [{"name": "Team", "agentIds": ["aaaa", "zzzz-mancante"]}],
                    "pinnedAgentIds": [],
                }
            ),
            encoding="utf-8",
        )
        s = self.skills / "skill-uno"
        s.mkdir(parents=True)
        (s / "SKILL.md").write_text(
            "---\nname: skill-uno\ndescription: prova\n---\nVedi skill skill-inesistente.\n", encoding="utf-8"
        )
        (self.skills / "skill-rotta").mkdir()
        self.workspace = base / "ws"
        self.workspace.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def args(self, *extra):
        return [
            "--agents-dir",
            str(self.agents),
            "--workflows-dir",
            str(self.skills),
            "--settings-file",
            str(self.settings),
            "--workspace",
            str(self.workspace),
            "--skip-gh-auth",
            *extra,
        ]

    def test_help(self):
        r = run("--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("--agents-dir", r.stdout)

    def test_json_report(self):
        r = run(*self.args("--json"))
        self.assertEqual(r.returncode, 0, r.stderr)
        rep = json.loads(r.stdout)
        self.assertEqual(len(rep["agents"]["bots"]), 3)
        msgs = " | ".join(i["msg"] for i in rep["issues"])
        self.assertIn("descrizione troppo corta", msgs)
        self.assertIn("obsoleto", msgs)
        self.assertIn("zzzz-mancante", msgs)
        self.assertIn("SKILL.md mancante", msgs)
        self.assertIn("skill-inesistente", msgs)
        buono = next(b for b in rep["agents"]["bots"] if b["name"] == "BuonoBot")
        self.assertTrue(
            all(buono["flags"][k] for k in ("lingua_italiana", "fuso", "disponibilita", "script_condivisi"))
        )
        # il report non deve contenere le descrizioni complete
        self.assertNotIn("Assistente per test", r.stdout)

    def test_strict_exit_code(self):
        r = run(*self.args("--strict"))
        self.assertEqual(r.returncode, 1)

    def test_missing_dirs(self):
        r = run(
            "--agents-dir",
            str(self.workspace / "nope"),
            "--workflows-dir",
            str(self.workspace / "nope"),
            "--settings-file",
            str(self.workspace / "nope.json"),
            "--workspace",
            str(self.workspace),
            "--skip-gh-auth",
            "--json",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["summary"]["error"], 1)

    def test_nessun_dato_personale(self):
        text = SCRIPT.read_text(encoding="utf-8").lower()
        for v in ["ime" + "rio", "mari" + "lena", "@gmail"]:
            self.assertNotIn(v, text)


if __name__ == "__main__":
    unittest.main()
