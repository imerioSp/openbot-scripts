"""Test offline di llm/free_llm.it.py: dry-run, costruzione payload, parsing risposte (mock), segreti."""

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
SCRIPT = ROOT / "common" / "llm" / "free_llm.it.py"

spec = importlib.util.spec_from_file_location("free_llm", SCRIPT)
assert spec is not None and spec.loader is not None
free_llm = importlib.util.module_from_spec(spec)
assert spec is not None
assert spec.loader is not None
spec.loader.exec_module(free_llm)

FAKE_OR = "fake-openrouter-key-123"
FAKE_GEM = "fake-gemini-key-456"


class FakeResponse(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def run_cli(*args, env=None, stdin_text=None):
    e = dict(os.environ)
    e.pop("OPENROUTER_API_KEY", None)
    e.pop("GEMINI_API_KEY", None)
    if env:
        e.update(env)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=60,
        env=e,
        check=False,
    )


def call_main(args, response=None, env=None, stdin_text=""):
    out, err = io.StringIO(), io.StringIO()
    stdin = io.StringIO(stdin_text)
    stdin.isatty = lambda: not stdin_text
    patch_env = mock.patch.dict(os.environ, env or {}, clear=False)
    with patch_env:
        if response is None:
            rc = free_llm.main(args, stdin=stdin, stdout=out, stderr=err)
        else:
            with mock.patch("urllib.request.urlopen", side_effect=response) as m:
                rc = free_llm.main(args, stdin=stdin, stdout=out, stderr=err)
                call_main.last_request = m.call_args[0][0] if m.call_args else None
    return rc, out.getvalue(), err.getvalue()


class DryRunTests(unittest.TestCase):
    def test_help_has_privacy_warning(self):
        r = run_cli("--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("non privati e non sensibili", r.stdout)
        self.assertIn("dati fiscali o personali", r.stdout)

    def test_dry_run_openrouter_defaults(self):
        r = run_cli("--prompt", "Rispondi solo OK", "--dry-run", env={"OPENROUTER_API_KEY": FAKE_OR})
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(d["model"], "prime-intellect/intellect-4:free")
        self.assertEqual(d["endpoint"], "https://openrouter.ai/api/v1/chat/completions")
        self.assertEqual(d["payload"]["messages"][-1]["content"], "Rispondi solo OK")
        self.assertTrue(d["api_key_present"])
        self.assertNotIn(FAKE_OR, r.stdout + r.stderr)

    def test_dry_run_gemini_defaults_with_options(self):
        r = run_cli(
            "--provider",
            "gemini",
            "--prompt",
            "ciao",
            "--system",
            "breve",
            "--temperature",
            "0.2",
            "--max-tokens",
            "50",
            "--dry-run",
            env={"GEMINI_API_KEY": FAKE_GEM},
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(
            d["endpoint"], "https://generativelanguage.googleapis.com/v1beta/models/gemini-helium:generateContent"
        )
        self.assertEqual(d["payload"]["systemInstruction"]["parts"][0]["text"], "breve")
        self.assertEqual(d["payload"]["generationConfig"], {"temperature": 0.2, "maxOutputTokens": 50})
        self.assertIn("non sensibili", d["privacy"])
        self.assertNotIn(FAKE_GEM, r.stdout + r.stderr)
        self.assertNotIn("key=", d["endpoint"])

    def test_model_override_and_prompt_file(self):
        import tempfile

        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh:
            fh.write("dal file")
            path = fh.name
        try:
            r = run_cli("--prompt-file", path, "--model", "altro/modello:free", "--dry-run")
        finally:
            os.unlink(path)
        d = json.loads(r.stdout)
        self.assertEqual(d["model"], "altro/modello:free")
        self.assertEqual(d["payload"]["messages"][0]["content"], "dal file")

    def test_stdin_dash(self):
        r = run_cli("--prompt", "-", "--dry-run", stdin_text="da stdin")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["payload"]["messages"][0]["content"], "da stdin")

    def test_missing_prompt_file(self):
        r = run_cli("--prompt-file", "/non/esiste.txt", "--dry-run")
        self.assertEqual(r.returncode, 1)
        self.assertIn("prompt-file", r.stderr)

    def test_missing_key(self):
        r = run_cli("--prompt", "x")
        self.assertEqual(r.returncode, 1)
        self.assertIn("OPENROUTER_API_KEY", r.stderr)


class MockedCallTests(unittest.TestCase):
    def test_openrouter_text_and_header(self):
        body = {"choices": [{"message": {"content": "OK"}}]}
        rc, out, err = call_main(
            ["--prompt", "Rispondi solo OK"],
            response=lambda req, timeout=None: FakeResponse(json.dumps(body).encode()),
            env={"OPENROUTER_API_KEY": FAKE_OR},
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, "OK\n")
        req = call_main.last_request
        self.assertEqual(req.get_header("Authorization"), "Bearer " + FAKE_OR)
        self.assertEqual(json.loads(req.data)["model"], "prime-intellect/intellect-4:free")

    def test_openrouter_json_output(self):
        body = {"choices": [{"message": {"content": "OK"}}], "model": "x"}
        rc, out, err = call_main(
            ["--prompt", "p", "--json"],
            response=lambda req, timeout=None: FakeResponse(json.dumps(body).encode()),
            env={"OPENROUTER_API_KEY": FAKE_OR},
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(json.loads(out), body)

    def test_gemini_text_header_and_thought_skipped(self):
        body = {"candidates": [{"content": {"parts": [{"text": "ragiono", "thought": True}, {"text": "OK"}]}}]}
        rc, out, err = call_main(
            ["--provider", "gemini", "--prompt", "p", "--system", "s"],
            response=lambda req, timeout=None: FakeResponse(json.dumps(body).encode()),
            env={"GEMINI_API_KEY": FAKE_GEM},
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, "OK\n")
        req = call_main.last_request
        self.assertEqual(req.get_header("X-goog-api-key"), FAKE_GEM)
        self.assertNotIn(FAKE_GEM, req.full_url)
        self.assertTrue(req.full_url.endswith("/models/gemini-helium:generateContent"))

    def test_http_error_redacts_key_and_shows_upstream_reason(self):
        err_body = json.dumps(
            {
                "error": {
                    "message": "Provider returned error",
                    "code": 429,
                    "metadata": {"raw": "rate-limited upstream " + FAKE_OR},
                }
            }
        ).encode()

        def boom(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, 429, "Too Many", {}, io.BytesIO(err_body))

        rc, out, err = call_main(["--prompt", "p"], response=boom, env={"OPENROUTER_API_KEY": FAKE_OR})
        self.assertEqual(rc, 1)
        self.assertIn("HTTP 429", err)
        self.assertIn("rate-limited upstream", err)
        self.assertNotIn(FAKE_OR, out + err)

    def test_gemini_error_message(self):
        err_body = json.dumps({"error": {"code": 402, "message": "credits depleted"}}).encode()

        def boom(req, timeout=None):
            raise urllib.error.HTTPError(req.full_url, 402, "Payment", {}, io.BytesIO(err_body))

        rc, out, err = call_main(
            ["--provider", "gemini", "--prompt", "p"], response=boom, env={"GEMINI_API_KEY": FAKE_GEM}
        )
        self.assertEqual(rc, 1)
        self.assertIn("HTTP 402", err)
        self.assertIn("credits depleted", err)
        self.assertNotIn(FAKE_GEM, out + err)

    def test_unexpected_format(self):
        rc, _out, err = call_main(
            ["--prompt", "p"],
            response=lambda req, timeout=None: FakeResponse(b"{}"),
            env={"OPENROUTER_API_KEY": FAKE_OR},
        )
        self.assertEqual(rc, 1)
        self.assertIn("inatteso", err)


class ExtractTests(unittest.TestCase):
    def test_gemini_blocked(self):
        with self.assertRaises(free_llm.LLMError):
            free_llm.extract_text("gemini", {"promptFeedback": {"blockReason": "SAFETY"}})

    def test_redact(self):
        self.assertEqual(free_llm.redact("x abc y", ["abc"]), "x [REDACTED] y")


FAKE_GROQ = "fake-groq-key-789"
FAKE_CF = "fake-cloudflare-token-abc"
FAKE_CF_ACCOUNT = "fakeaccount123"
FAKE_VERCEL = "fake-vercel-key-def"
FAKE_OIDC = "fake-oidc-token-ghi"
ALL_KEY_ENVS = [
    "OPENROUTER_API_KEY",
    "GEMINI_API_KEY",
    "GROQ_API_KEY",
    "CLOUDFLARE_API_TOKEN",
    "CLOUDFLARE_ACCOUNT_ID",
    "AI_GATEWAY_API_KEY",
    "VERCEL_OIDC_TOKEN",
    "OVH_AI_ENDPOINTS_ACCESS_TOKEN",
]


def run_cli_clean(*args, env=None):
    e = dict(os.environ)
    for k in ALL_KEY_ENVS:
        e.pop(k, None)
    if env:
        e.update(env)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, timeout=60, env=e, check=False
    )


def http_error(code, message="errore"):
    body = json.dumps({"error": {"message": message, "code": code}}).encode()
    return urllib.error.HTTPError("https://example.invalid", code, "err", {}, io.BytesIO(body))


def ok_response(text="OK", model=None):
    body = {"choices": [{"message": {"content": text}}]}
    if model:
        body["model"] = model
    return FakeResponse(json.dumps(body).encode())


def call_main_seq(args, responses, env=None):
    """Come call_main ma con una sequenza di risposte/eccezioni; registra tutte le richieste."""
    out, err = io.StringIO(), io.StringIO()
    stdin = io.StringIO("")
    stdin.isatty = lambda: True
    requests = []
    it = iter(responses)

    def fake(req, timeout=None):
        requests.append(req)
        item = next(it)
        if isinstance(item, Exception):
            raise item
        return item

    with mock.patch.dict(os.environ, env or {}, clear=False), mock.patch("urllib.request.urlopen", side_effect=fake):
        rc = free_llm.main(args, stdin=stdin, stdout=out, stderr=err)
    return rc, out.getvalue(), err.getvalue(), requests


class NewProviderTests(unittest.TestCase):
    def test_dry_run_all_providers_without_keys(self):
        expected = {
            "ovh": ("Olala-v1.0-mini-7A1B", "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions"),
            "groq": ("openai/gpt-oss-120b", "https://api.groq.com/openai/v1/chat/completions"),
            "cloudflare": (
                "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
                "https://api.cloudflare.com/client/v4/accounts/{CLOUDFLARE_ACCOUNT_ID}/ai/v1/chat/completions",
            ),
            "vercel": ("google/gemini-2.5-flash-lite", "https://ai-gateway.vercel.sh/v1/chat/completions"),
        }
        for provider, (model, endpoint) in expected.items():
            with self.subTest(provider=provider):
                r = run_cli_clean("--provider", provider, "--prompt", "x", "--dry-run")
                self.assertEqual(r.returncode, 0, r.stderr)
                d = json.loads(r.stdout)
                self.assertEqual(d["model"], model)
                self.assertEqual(d["endpoint"], endpoint)
                self.assertEqual(d["payload"]["messages"][-1]["content"], "x")
                self.assertIn("dati fiscali o personali", d["privacy"])

    def test_dry_run_openrouter_shows_fallback_chain(self):
        r = run_cli_clean("--prompt", "x", "--dry-run")
        d = json.loads(r.stdout)
        self.assertEqual(
            d["fallback_chain"],
            [
                "prime-intellect/intellect-4:free",
                "nvidia/nemotron-3.5-super-vl:free",
                "particle-ai/particle-1:free",
                "z-ai/glm-5.3:free",
                "google/gemma-4-31b-it:free",
                "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
                "recursive/flint-v1.1:free",
                "nvidia/nemotron-3.5-lightning:free",
                "openrouter/free",
            ],
        )
        r = run_cli_clean("--prompt", "x", "--dry-run", "--no-fallback")
        self.assertNotIn("fallback_chain", json.loads(r.stdout))

    def test_missing_keys_messages(self):
        for provider, name in [
            ("groq", "GROQ_API_KEY"),
            ("vercel", "AI_GATEWAY_API_KEY"),
            ("cloudflare", "CLOUDFLARE"),
        ]:
            with self.subTest(provider=provider):
                r = run_cli_clean("--provider", provider, "--prompt", "x")
                self.assertEqual(r.returncode, 1)
                self.assertIn(name, r.stderr)

    def test_ovh_anonymous_no_auth_header(self):
        rc, out, err, reqs = call_main_seq(["--provider", "ovh", "--prompt", "p"], [ok_response()])
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, "OK\n")
        self.assertIsNone(reqs[0].get_header("Authorization"))
        self.assertEqual(json.loads(reqs[0].data)["model"], "Olala-v1.0-mini-7A1B")

    def test_groq_header_and_fallback(self):
        rc, out, err, reqs = call_main_seq(
            ["--provider", "groq", "--prompt", "p"],
            [http_error(429), ok_response("OK", "qwen/qwen3.8-27b")],
            env={"GROQ_API_KEY": FAKE_GROQ},
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual([json.loads(r.data)["model"] for r in reqs], ["openai/gpt-oss-120b", "qwen/qwen3.8-27b"])
        self.assertEqual(reqs[0].get_header("Authorization"), "Bearer " + FAKE_GROQ)
        self.assertIn("modello usato: qwen/qwen3.8-27b", err)
        self.assertNotIn(FAKE_GROQ, out + err)

    def test_cloudflare_endpoint_and_header(self):
        rc, _out, err, reqs = call_main_seq(
            ["--provider", "cloudflare", "--prompt", "p"],
            [ok_response()],
            env={"CLOUDFLARE_API_TOKEN": FAKE_CF, "CLOUDFLARE_ACCOUNT_ID": FAKE_CF_ACCOUNT},
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(
            reqs[0].full_url,
            f"https://api.cloudflare.com/client/v4/accounts/{FAKE_CF_ACCOUNT}/ai/v1/chat/completions",
        )
        self.assertEqual(reqs[0].get_header("Authorization"), "Bearer " + FAKE_CF)
        self.assertEqual(json.loads(reqs[0].data)["model"], "@cf/meta/llama-3.3-70b-instruct-fp8-fast")

    def test_cloudflare_missing_account(self):
        with mock.patch.dict(os.environ, {"CLOUDFLARE_API_TOKEN": FAKE_CF}):
            os.environ.pop("CLOUDFLARE_ACCOUNT_ID", None)
            out, err = io.StringIO(), io.StringIO()
            stdin = io.StringIO("")
            stdin.isatty = lambda: True
            rc = free_llm.main(["--provider", "cloudflare", "--prompt", "p"], stdin=stdin, stdout=out, stderr=err)
        self.assertEqual(rc, 1)
        self.assertIn("CLOUDFLARE_ACCOUNT_ID", err.getvalue())

    def test_vercel_oidc_fallback_key(self):
        with mock.patch.dict(os.environ, {"VERCEL_OIDC_TOKEN": FAKE_OIDC}):
            os.environ.pop("AI_GATEWAY_API_KEY", None)
            rc, out, err, reqs = call_main_seq(["--provider", "vercel", "--prompt", "p"], [ok_response()])
        self.assertEqual(rc, 0, err)
        self.assertEqual(reqs[0].get_header("Authorization"), "Bearer " + FAKE_OIDC)
        self.assertEqual(reqs[0].full_url, "https://ai-gateway.vercel.sh/v1/chat/completions")
        self.assertNotIn(FAKE_OIDC, out + err)

    def test_vercel_prefers_gateway_key(self):
        rc, _out, err, reqs = call_main_seq(
            ["--provider", "vercel", "--prompt", "p"],
            [ok_response()],
            env={"AI_GATEWAY_API_KEY": FAKE_VERCEL, "VERCEL_OIDC_TOKEN": FAKE_OIDC},
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(reqs[0].get_header("Authorization"), "Bearer " + FAKE_VERCEL)


OR_ENV = {"OPENROUTER_API_KEY": FAKE_OR}


class OpenRouterFallbackTests(unittest.TestCase):
    def test_fallback_on_429_text_reports_model_on_stderr(self):
        rc, out, err, reqs = call_main_seq(
            ["--prompt", "p"], [http_error(429, "rate-limited " + FAKE_OR), ok_response()], env=OR_ENV
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, "OK\n")
        self.assertEqual(
            [json.loads(r.data)["model"] for r in reqs],
            ["prime-intellect/intellect-4:free", "nvidia/nemotron-3.5-super-vl:free"],
        )
        self.assertIn("modello usato: nvidia/nemotron-3.5-super-vl:free", err)
        self.assertNotIn(FAKE_OR, out + err)

    def test_fallback_chain_until_success_json_reports_model(self):
        rc, out, err, reqs = call_main_seq(
            ["--prompt", "p", "--json"],
            [http_error(429), http_error(503), http_error(500), ok_response("OK", "google/gemma-4-31b-it:free")],
            env=OR_ENV,
        )
        self.assertEqual(rc, 0, err)
        d = json.loads(out)
        self.assertEqual(d["_free_llm"]["used_model"], "z-ai/glm-5.3:free")
        self.assertEqual(d["_free_llm"]["requested_model"], "prime-intellect/intellect-4:free")
        self.assertTrue(d["_free_llm"]["fallback_used"])
        self.assertEqual(len(d["_free_llm"]["attempts"]), 3)
        self.assertEqual(len(reqs), 4)

    def test_error_in_200_body_with_429_code_triggers_fallback(self):
        body = {"error": {"message": "rate limited", "code": 429}}
        rc, out, _err, reqs = call_main_seq(
            ["--prompt", "p"], [FakeResponse(json.dumps(body).encode()), ok_response()], env=OR_ENV
        )
        self.assertEqual(rc, 0)
        self.assertEqual(out, "OK\n")
        self.assertEqual(len(reqs), 2)

    def test_no_fallback_flag(self):
        rc, _out, err, reqs = call_main_seq(["--prompt", "p", "--no-fallback"], [http_error(429)], env=OR_ENV)
        self.assertEqual(rc, 1)
        self.assertEqual(len(reqs), 1)
        self.assertIn("HTTP 429", err)

    def test_custom_fallback_models(self):
        rc, _out, err, reqs = call_main_seq(
            ["--prompt", "p", "--fallback-models", "a/b:free, c/d:free"],
            [http_error(429), http_error(502), ok_response()],
            env=OR_ENV,
        )
        self.assertEqual(rc, 0, err)
        self.assertEqual(
            [json.loads(r.data)["model"] for r in reqs], ["prime-intellect/intellect-4:free", "a/b:free", "c/d:free"]
        )

    def test_non_retryable_error_does_not_fallback(self):
        rc, _out, err, reqs = call_main_seq(["--prompt", "p"], [http_error(401, "bad key " + FAKE_OR)], env=OR_ENV)
        self.assertEqual(rc, 1)
        self.assertEqual(len(reqs), 1)
        self.assertNotIn(FAKE_OR, err)

    def test_all_models_fail(self):
        n = len(free_llm.OPENROUTER_FALLBACKS)
        rc, _out, err, reqs = call_main_seq(["--prompt", "p"], [http_error(429) for _ in range(n)], env=OR_ENV)
        self.assertEqual(rc, 1)
        self.assertEqual(len(reqs), n)
        self.assertIn("fallback esaurito", err)
        self.assertIn("openrouter/free", err)

    def test_custom_model_then_default_chain(self):
        chain = free_llm.model_chain("openrouter", "altro/modello:free")
        self.assertEqual(chain[0], "altro/modello:free")
        self.assertIn("openrouter/free", chain)
        self.assertEqual(free_llm.model_chain("gemini", "gemini-helium"), ["gemini-helium"])


class EmptyContentFallbackTests(unittest.TestCase):
    @staticmethod
    def empty_response(content):
        body = {"choices": [{"message": {"content": content, "reasoning": "..."}, "finish_reason": "length"}]}
        return FakeResponse(json.dumps(body).encode())

    def _check(self, content):
        rc, out, err, reqs = call_main_seq(["--prompt", "p"], [self.empty_response(content), ok_response()], env=OR_ENV)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, "OK\n")
        self.assertEqual(
            [json.loads(r.data)["model"] for r in reqs],
            ["prime-intellect/intellect-4:free", "nvidia/nemotron-3.5-super-vl:free"],
        )
        self.assertIn("risposta vuota", err)

    def test_fallback_on_content_none(self):
        self._check(None)

    def test_fallback_on_content_whitespace(self):
        self._check("   ")

    def test_fallback_on_empty_parts_list(self):
        self._check([])

    def test_empty_content_all_models_fails(self):
        n = len(free_llm.OPENROUTER_FALLBACKS)
        rc, out, err, reqs = call_main_seq(["--prompt", "p"], [self.empty_response(None) for _ in range(n)], env=OR_ENV)
        self.assertEqual(rc, 1)
        self.assertEqual(out, "")
        self.assertEqual(len(reqs), n)
        self.assertIn("fallback esaurito", err)

    def test_empty_content_no_fallback_flag(self):
        rc, _out, _err, reqs = call_main_seq(["--prompt", "p", "--no-fallback"], [self.empty_response("")], env=OR_ENV)
        self.assertEqual(rc, 1)
        self.assertEqual(len(reqs), 1)

    def test_default_chain_includes_nemotron_before_router(self):
        chain = free_llm.OPENROUTER_FALLBACKS
        self.assertEqual(
            chain,
            [
                "prime-intellect/intellect-4:free",
                "nvidia/nemotron-3.5-super-vl:free",
                "particle-ai/particle-1:free",
                "z-ai/glm-5.3:free",
                "google/gemma-4-31b-it:free",
                "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
                "recursive/flint-v1.1:free",
                "nvidia/nemotron-3.5-lightning:free",
                "openrouter/free",
            ],
        )


class NemotronAndReasoningFloorTests(unittest.TestCase):
    SUPER = "nvidia/nemotron-3.5-super-vl:free"
    LIGHTNING = "nvidia/nemotron-3.5-lightning:free"

    def test_new_models_in_chain_positions(self):
        chain = free_llm.OPENROUTER_FALLBACKS
        self.assertEqual(chain[1], self.SUPER)  # primo fallback dopo intellect-4
        self.assertIn(self.LIGHTNING, chain)
        self.assertLess(chain.index(self.LIGHTNING), chain.index("openrouter/free"))
        self.assertEqual(chain[-1], "openrouter/free")
        self.assertNotIn("kilo", " ".join(chain).lower())

    def test_fallback_from_default_goes_to_super_vl(self):
        rc, out, err, reqs = call_main_seq(["--prompt", "p"], [http_error(429), ok_response()], env=OR_ENV)
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, "OK\n")
        self.assertEqual(json.loads(reqs[1].data)["model"], self.SUPER)

    def test_lightning_reached_in_chain(self):
        chain = free_llm.OPENROUTER_FALLBACKS
        idx = chain.index(self.LIGHTNING)
        responses = [http_error(429) for _ in range(idx)] + [ok_response()]
        rc, _out, err, reqs = call_main_seq(["--prompt", "p"], responses, env=OR_ENV)
        self.assertEqual(rc, 0, err)
        self.assertEqual(json.loads(reqs[-1].data)["model"], self.LIGHTNING)
        self.assertIn("modello usato: " + self.LIGHTNING, err)

    def _sent_max_tokens(self, model, max_tokens=None):
        args = ["--model", model, "--prompt", "p", "--no-fallback"]
        if max_tokens is not None:
            args += ["--max-tokens", str(max_tokens)]
        rc, _out, err, reqs = call_main_seq(args, [ok_response()], env=OR_ENV)
        self.assertEqual(rc, 0, err)
        return json.loads(reqs[0].data).get("max_tokens")

    def test_reasoning_models_floor_256(self):
        for model in [
            self.SUPER,
            self.LIGHTNING,
            "recursive/flint-v1.1:free",
            "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
            "qualcuno/altro-thinking:free",
        ]:
            with self.subTest(model=model):
                self.assertEqual(self._sent_max_tokens(model, 32), 256)

    def test_reasoning_model_keeps_higher_max_tokens(self):
        self.assertEqual(self._sent_max_tokens(self.LIGHTNING, 1000), 1000)
        self.assertEqual(self._sent_max_tokens(self.LIGHTNING, 256), 256)

    def test_reasoning_model_without_max_tokens_sends_none(self):
        self.assertIsNone(self._sent_max_tokens(self.LIGHTNING))

    def test_non_reasoning_models_not_raised(self):
        for model in ["prime-intellect/intellect-4:free", "particle-ai/particle-1:free"]:
            with self.subTest(model=model):
                self.assertEqual(self._sent_max_tokens(model, 32), 32)

    def test_floor_applies_per_candidate_in_fallback(self):
        chain = free_llm.OPENROUTER_FALLBACKS
        idx = chain.index(self.LIGHTNING)
        responses = [http_error(429) for _ in range(idx)] + [ok_response()]
        rc, _out, err, reqs = call_main_seq(["--prompt", "p", "--max-tokens", "32"], responses, env=OR_ENV)
        self.assertEqual(rc, 0, err)
        sent = {json.loads(r.data)["model"]: json.loads(r.data).get("max_tokens") for r in reqs}
        self.assertEqual(sent["prime-intellect/intellect-4:free"], 32)
        self.assertEqual(sent[self.SUPER], 256)
        self.assertEqual(sent["recursive/flint-v1.1:free"], 256)
        self.assertEqual(sent["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"], 256)
        self.assertEqual(sent[self.LIGHTNING], 256)

    def test_dry_run_shows_floor_for_reasoning_model(self):
        r = run_cli_clean("--model", self.LIGHTNING, "--prompt", "x", "--max-tokens", "32", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["payload"]["max_tokens"], 256)

    def test_effective_max_tokens_helper(self):
        self.assertEqual(free_llm.effective_max_tokens(self.LIGHTNING, 1), 256)
        self.assertEqual(free_llm.effective_max_tokens(self.SUPER, 1), 256)
        self.assertEqual(free_llm.effective_max_tokens("particle-ai/particle-1:free", 1), 1)
        self.assertIsNone(free_llm.effective_max_tokens(self.LIGHTNING, None))
        self.assertTrue(free_llm.is_reasoning_model("NVIDIA/Nemotron-3.5-Lightning:free"))
        self.assertTrue(free_llm.is_reasoning_model(self.SUPER))
        self.assertFalse(free_llm.is_reasoning_model("particle-ai/particle-1:free"))

    def test_privacy_note_unchanged(self):
        r = run_cli_clean("--help")
        self.assertIn("non privati e non sensibili", r.stdout)
        self.assertIn("dati fiscali o personali", r.stdout)


if __name__ == "__main__":
    unittest.main()
