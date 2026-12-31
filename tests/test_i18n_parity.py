"""Test di parita' CLI tra le 6 lingue (it/en/de/es/fr/pt), exit code tavily_search e shim legacy."""

from __future__ import annotations

import ast
import collections
import importlib.util
import io
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("it", "en", "de", "es", "fr", "pt")
I18N_PATTERN = re.compile(r"^(.+)\.(it|en|de|es|fr|pt)\.py$")

LEGACY_CLI_SHIMS = [
    "llm/free_llm.py",
    "trend/tavily_search.py",
    "docs/context7_docs.py",
    "data/duckdb_query.py",
    "musica/master_audio.py",
    "config/audit_grokbot.py",
]


def discover_i18n_groups() -> dict[str, dict[str, Path]]:
    groups: dict[str, dict[str, Path]] = collections.defaultdict(dict)
    for path in sorted(ROOT.rglob("*.py")):
        if any(part.startswith(".") or part == "tests" for part in path.parts):
            continue
        match = I18N_PATTERN.match(path.name)
        if match:
            rel_key = str((path.parent / match.group(1)).relative_to(ROOT))
            groups[rel_key][match.group(2)] = path
    return dict(groups)


def extract_ast_flags(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    flags: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            name = fn.attr if isinstance(fn, ast.Attribute) else (fn.id if isinstance(fn, ast.Name) else "")
            if name == "add_argument":
                for arg in node.args:
                    if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and arg.value.startswith("-"):
                        flags.add(arg.value)
    return flags


class I18nParityTests(unittest.TestCase):
    def test_all_groups_have_six_languages(self) -> None:
        groups = discover_i18n_groups()
        self.assertGreater(len(groups), 0)
        for key, lang_map in groups.items():
            with self.subTest(script=key):
                self.assertEqual(set(lang_map.keys()), set(LANGS), f"Lingue mancanti o extra per {key}")

    def test_cli_flags_parity_across_all_languages(self) -> None:
        groups = discover_i18n_groups()
        for key, lang_map in groups.items():
            it_flags = extract_ast_flags(lang_map["it"])
            for lang in LANGS:
                if lang == "it":
                    continue
                with self.subTest(script=key, lang=lang):
                    other_flags = extract_ast_flags(lang_map[lang])
                    self.assertEqual(
                        other_flags,
                        it_flags,
                        f"Drift flag CLI in {key}.{lang}.py: "
                        f"mancanti={sorted(it_flags - other_flags)}, extra={sorted(other_flags - it_flags)}",
                    )

    def test_tavily_search_exit_codes_all_languages(self) -> None:
        env = {k: v for k, v in os.environ.items() if k != "TAVILY_API_KEY"}
        for lang in LANGS:
            script = ROOT / "common" / "trend" / f"tavily_search.{lang}.py"
            with self.subTest(lang=lang, case="missing_query"):
                r = subprocess.run(
                    [sys.executable, str(script), "--mode", "search", "--dry-run"],
                    capture_output=True,
                    text=True,
                    env=env,
                    timeout=30,
                    check=False,
                )
                self.assertEqual(
                    r.returncode, 2, f"{script.name}: atteso exit 2 su --query mancante, stderr={r.stderr}"
                )
            with self.subTest(lang=lang, case="missing_api_key"):
                r = subprocess.run(
                    [sys.executable, str(script), "--mode", "search", "--query", "test"],
                    capture_output=True,
                    text=True,
                    env=env,
                    timeout=30,
                    check=False,
                )
                self.assertEqual(r.returncode, 2, f"{script.name}: atteso exit 2 su TAVILY_API_KEY mancante")
                self.assertIn("TAVILY_API_KEY", r.stderr)
            with self.subTest(lang=lang, case="fetch_error_exit_1"):
                spec = importlib.util.spec_from_file_location(f"tavily_test_{lang}", script)
                assert spec is not None and spec.loader is not None
                mod: Any = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                orig_call = mod.call_api
                try:

                    def _boom(*_args: Any, _err: type[Exception] = mod.TavilyError, **_kwargs: Any) -> Any:
                        raise _err("simulated fetch error")

                    mod.call_api = _boom
                    old_key = os.environ.get("TAVILY_API_KEY")
                    os.environ["TAVILY_API_KEY"] = "tvly-dummy-test-key"
                    try:
                        out, err = io.StringIO(), io.StringIO()
                        rc = mod.main(["--mode", "search", "--query", "test"], stdout=out, stderr=err)
                    finally:
                        if old_key is None:
                            os.environ.pop("TAVILY_API_KEY", None)
                        else:
                            os.environ["TAVILY_API_KEY"] = old_key
                finally:
                    mod.call_api = orig_call
                self.assertEqual(rc, 1, f"{script.name}: atteso exit 1 su errore fetch/API")
                self.assertIn("simulated fetch error", err.getvalue())


class LegacyShimTests(unittest.TestCase):
    def test_cli_wrap_shim_importable(self) -> None:
        shim = ROOT / "cli_wrap.py"
        self.assertTrue(shim.is_file())
        spec = importlib.util.spec_from_file_location("test_legacy_cli_wrap", shim)
        assert spec is not None and spec.loader is not None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertEqual(mod.EXIT_OK, 0)
        self.assertTrue(callable(mod.run_tool))

    def test_legacy_cli_shims_help_and_import_from_other_cwd(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            for rel in LEGACY_CLI_SHIMS:
                shim = ROOT / rel
                with self.subTest(shim=rel):
                    self.assertTrue(shim.is_file(), f"Shim mancante: {rel}")
                    r = subprocess.run(
                        [sys.executable, str(shim), "--help"],
                        cwd=tmpdir,
                        capture_output=True,
                        text=True,
                        timeout=30,
                        check=False,
                    )
                    self.assertEqual(r.returncode, 0, f"{rel} --help fallito: {r.stderr}")
                    self.assertTrue(r.stdout.strip())
                    spec = importlib.util.spec_from_file_location(f"test_shim_{shim.stem}", shim)
                    assert spec is not None and spec.loader is not None
                    mod = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(mod)
                    self.assertTrue(callable(getattr(mod, "main", None)))


if __name__ == "__main__":
    unittest.main()
