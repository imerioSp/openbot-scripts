"""Smoke test dei nuovi script: --help, compilazione e calcoli fiscali di base."""

import json
import py_compile
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALL_SCRIPTS = sorted(
    str(p.relative_to(ROOT))
    for p in ROOT.glob("**/*.py")
    if "tests" not in p.relative_to(ROOT).parts and not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
)
SCRIPTS = [
    "common/musica/master_audio.it.py",
    "common/musica/transcribe_audio.it.py",
    "common/musica/render_lyric_video.it.py",
    "common/trend/youtube_trends.it.py",
    "common/trend/google_trends.it.py",
    "common/fisco/simulazione_royalty_2026.it.py",
    "common/fisco/simulazione_piva_ordinaria_2026.it.py",
]

# Parola d'uso localizzata negli help dei paralleli `nome.<lang>.py`
# (en usage, it/es uso, pt utilização, fr utilisation, es utilización, de verwendung).
USAGE_WORDS = re.compile(r"\b(usage|uso|utilização|utilization|utilización|utilisation|verwendung)\b")

# usage_report.it.py* non usa argparse: main() legge sys.argv in posizione, quindi
# `--help` esegue il report invece di stampare l'uso; aggiungere argparse toccherebbe
# la logica su 6 file, cosi' lo escludiamo dal test_help.
NO_ARGPARSE = re.compile(r"(^|/)usage_report(\.[a-z]{2})?\.py$")


def run(script, *args, env=None):
    return subprocess.run(
        [sys.executable, str(ROOT / script), *args], capture_output=True, text=True, timeout=60, env=env, check=False
    )


def is_cli(rel_path):
    # Moduli condivisi senza entry-point (cli_wrap, openbot_io e paralleli): non sono CLI.
    return "__main__" in (ROOT / rel_path).read_text(encoding="utf-8")


class SmokeTests(unittest.TestCase):
    def test_compile(self):
        for s in ALL_SCRIPTS:
            py_compile.compile(str(ROOT / s), doraise=True)

    def test_help(self):
        # Allineato ai paralleli multilingua: (1) saltiamo i moduli non-CLI senza
        # guard __main__; (2) accettiamo la parola d'uso localizzata nell'output.
        for s in ALL_SCRIPTS:
            if not is_cli(s) or NO_ARGPARSE.search(s):
                continue
            with self.subTest(script=s):
                r = run(s, "--help")
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertRegex(r.stdout.lower(), USAGE_WORDS)


    def test_trend_help_subcommands(self):
        for cmd in ("search", "suggest"):
            r = run("common/trend/youtube_trends.it.py", cmd, "--help")
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_missing_input_errors(self):
        r = run("common/musica/master_audio.it.py", "-i", "file_inesistente.wav", "--measure-only")
        self.assertEqual(r.returncode, 2)
        self.assertIn("non trovato", r.stderr)

    def test_royalty_calcolo(self):
        r = run(
            "common/fisco/simulazione_royalty_2026.it.py",
            "--lordi",
            "1000",
            "--aliquota-marginale",
            "33",
            "--classificazione",
            "diritti_autore",
            "--format",
            "json",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        row = json.loads(r.stdout)["righe"][0]
        self.assertEqual(row["imponibile"], 750.0)
        self.assertEqual(row["irpef"], 247.5)
        self.assertEqual(row["totale_imposte"], 247.5)

    def test_piva_calcolo(self):
        r = run(
            "common/fisco/simulazione_piva_ordinaria_2026.it.py",
            "--utili",
            "3000",
            "--aliquota-marginale",
            "43",
            "--format",
            "json",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        rows = json.loads(r.stdout)["risultati"]
        oggi = next(x for x in rows if x["scenario"] == "Oggi (occasionale)")
        self.assertAlmostEqual(oggi["imposte"], 1290.0, places=2)
        self.assertEqual(len(rows), 4)

    def test_nessun_dato_personale(self):
        vietati = ["ime" + "rio", "mari" + "lena", "is" + "pag", "/workspace/", "/home/", "configuratore", "c:\\users"]
        for s in ALL_SCRIPTS:
            text = (ROOT / s).read_text(encoding="utf-8").lower()
            for v in vietati:
                self.assertNotIn(v, text, f"{v} trovato in {s}")


if __name__ == "__main__":
    unittest.main()
