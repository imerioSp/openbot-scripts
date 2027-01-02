#!/usr/bin/env python3
"""Calls a free (or free-tier) LLM model from the command line.

Supported providers (--provider):
  openrouter  default model prime-intellect/intellect-4:free
              key read only from the OPENROUTER_API_KEY environment variable
              automatic fallback on HTTP 429/5xx or empty response:
              prime-intellect/intellect-4:free -> nvidia/nemotron-3.5-super-vl:free ->
              particle-ai/particle-1:free -> z-ai/glm-5.3:free ->
              google/gemma-4-31b-it:free -> nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free ->
              recursive/flint-v1.1:free -> nvidia/nemotron-3.5-lightning:free -> openrouter/free
              reasoning models: if --max-tokens is below 256 it is raised to 256, because with a
              low budget they consume tokens in reasoning and return empty content
  gemini      default model gemini-helium
              key read only from the GEMINI_API_KEY environment variable
  ovh         OVHcloud AI Endpoints, EU anonymous tier (France), no key required
              (2 requests/minute per IP and per model); default model Olala-v1.0-mini-7A1B
              (free); uses OVH_AI_ENDPOINTS_ACCESS_TOKEN only if set
  groq        default model openai/gpt-oss-120b, key GROQ_API_KEY
              optional fallback to qwen/qwen3.8-27b (HTTP 429/5xx)
  cloudflare  Cloudflare Workers AI, default model @cf/meta/llama-3.3-70b-instruct-fp8-fast
              keys CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID
  vercel      Vercel AI Gateway, default model google/gemini-2.5-flash-lite
              key AI_GATEWAY_API_KEY (or VERCEL_OIDC_TOKEN)

SECURITY AND PRIVACY:
  - API keys are read only from environment variables and are never printed
    to stdout, stderr or logs (any error messages are cleaned).
  - Free models (free tier) and free quotas must be used ONLY on non-private,
    non-sensitive data: never tax or personal data (in the free tier the provider may use the
    prompts to improve their own products). For confidential data use local scripts.
  - The script does not save prompts or responses to disk, unless --output is explicit.

Uses only the Python standard library (no external dependencies).

Examples:
  python llm/free_llm.py --provider openrouter --prompt "Answer only OK"
  python llm/free_llm.py --provider gemini --prompt-file request.txt --system "Answer in English"
  echo "Summarize: ..." | python llm/free_llm.py --provider openrouter --prompt - --json
  python llm/free_llm.py --provider ovh --prompt "Summarize the public text ..."
  python llm/free_llm.py --provider groq --prompt "test" --dry-run
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

OPENROUTER_FALLBACKS = [
    "prime-intellect/intellect-4:free",
    "nvidia/nemotron-3.5-super-vl:free",
    "particle-ai/particle-1:free",
    "z-ai/glm-5.3:free",
    "google/gemma-4-31b-it:free",
    "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    "recursive/flint-v1.1:free",
    "nvidia/nemotron-3.5-lightning:free",
    "openrouter/free",
]

# Reasoning models (even if they don't have 'reasoning' in the name): with a low max_tokens they consume the budget in reasoning and
# return empty content. For these the effective max_tokens is at least 256.
REASONING_MIN_MAX_TOKENS = 256
REASONING_MODELS = frozenset(
    {
        "nvidia/nemotron-3.5-super-vl:free",
        "nvidia/nemotron-3.5-lightning:free",
        "recursive/flint-v1.1:free",
        "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    }
)
REASONING_MARKERS = ("reasoning", "thinking")

PROVIDERS = {
    "openrouter": {
        "default_model": "prime-intellect/intellect-4:free",
        "env_keys": ["OPENROUTER_API_KEY"],
        "endpoint": "https://openrouter.ai/api/v1/chat/completions",
        "fallbacks": OPENROUTER_FALLBACKS,
    },
    "gemini": {
        "default_model": "gemini-helium",
        "env_keys": ["GEMINI_API_KEY"],
        "endpoint": "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        "fallbacks": [],
    },
    "ovh": {
        "default_model": "Olala-v1.0-mini-7A1B",
        "env_keys": [],  # anonymous tier; optional key
        "optional_env_key": "OVH_AI_ENDPOINTS_ACCESS_TOKEN",
        "endpoint": "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions",
        "fallbacks": [],
    },
    "groq": {
        "default_model": "openai/gpt-oss-120b",
        "env_keys": ["GROQ_API_KEY"],
        "endpoint": "https://api.groq.com/openai/v1/chat/completions",
        "fallbacks": ["qwen/qwen3.8-27b"],
    },
    "cloudflare": {
        "default_model": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
        "env_keys": ["CLOUDFLARE_API_TOKEN"],
        "account_env": "CLOUDFLARE_ACCOUNT_ID",
        "endpoint": "https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1/chat/completions",
        "fallbacks": [],
    },
    "vercel": {
        "default_model": "google/gemini-2.5-flash-lite",
        "env_keys": ["AI_GATEWAY_API_KEY", "VERCEL_OIDC_TOKEN"],
        "endpoint": "https://ai-gateway.vercel.sh/v1/chat/completions",
        "fallbacks": [],
    },
}

ALL_SECRET_ENVS = [
    "OPENROUTER_API_KEY",
    "GEMINI_API_KEY",
    "GROQ_API_KEY",
    "CLOUDFLARE_API_TOKEN",
    "AI_GATEWAY_API_KEY",
    "VERCEL_OIDC_TOKEN",
    "OVH_AI_ENDPOINTS_ACCESS_TOKEN",
]

PRIVACY_NOTE = (
    "Free models (free tier), including gemini-helium, must be used only on non-private "
    "and non-sensitive data (never tax or personal data)."
)
USER_AGENT = "openbot-scripts/free_llm"


class LLMError(Exception):
    """Handled error: message already cleaned of secrets."""

    def __init__(self, message, status=None, retryable=False):
        super().__init__(message)
        self.status = status
        self._retryable = retryable

    @property
    def retryable(self):
        return self._retryable or (self.status is not None and (self.status == 429 or 500 <= self.status <= 599))


def redact(text, secrets):
    text = str(text)
    for s in secrets:
        if s:
            text = text.replace(s, "[REDACTED]")
    return text


def env_secrets():
    return [os.environ.get(name) for name in ALL_SECRET_ENVS]


def read_prompt(args, stdin=None):
    stdin = sys.stdin if stdin is None else stdin
    if args.prompt_file:
        if args.prompt_file == "-":
            return stdin.read()
        try:
            with open(args.prompt_file, encoding="utf-8") as fh:
                return fh.read()
        except OSError as exc:
            raise LLMError(f"cannot read --prompt-file: {exc.strerror}") from exc
    if args.prompt is not None and args.prompt != "-":
        return args.prompt
    if args.prompt == "-" or not stdin.isatty():
        return stdin.read()
    raise LLMError("no prompt: use --prompt, --prompt-file or stdin (-)")


def resolve_endpoint(provider, model, account_id=None, dry_run=False):
    cfg = PROVIDERS[provider]
    if provider == "cloudflare":
        if not account_id:
            if dry_run:
                account_id = "{CLOUDFLARE_ACCOUNT_ID}"
            else:
                raise LLMError("CLOUDFLARE_ACCOUNT_ID environment variable not set")
        return cfg["endpoint"].replace("{account_id}", account_id)
    if provider == "gemini":
        return cfg["endpoint"].format(model=model)
    return cfg["endpoint"]


def is_reasoning_model(model):
    """True if the model is a known reasoning model or has 'reasoning'/'thinking' in the name."""
    name = (model or "").strip().lower()
    return name in REASONING_MODELS or any(marker in name for marker in REASONING_MARKERS)


def effective_max_tokens(model, max_tokens):
    """Effective max_tokens: for reasoning models it raises an explicit value below 256 to 256.

    If --max-tokens is not given (None) no limit is sent, as before.
    """
    if max_tokens is None:
        return None
    if is_reasoning_model(model) and max_tokens < REASONING_MIN_MAX_TOKENS:
        return REASONING_MIN_MAX_TOKENS
    return max_tokens


def build_request(
    provider, model, prompt, system=None, temperature=None, max_tokens=None, account_id=None, dry_run=False
):
    """Returns (endpoint, payload) without headers containing secrets."""
    max_tokens = effective_max_tokens(model, max_tokens)
    if provider == "gemini":
        payload = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
        if system:
            payload["systemInstruction"] = {"parts": [{"text": system}]}
        gen = {}
        if temperature is not None:
            gen["temperature"] = temperature
        if max_tokens is not None:
            gen["maxOutputTokens"] = max_tokens
        if gen:
            payload["generationConfig"] = gen
        return resolve_endpoint(provider, model), payload
    # all other providers are compatible with OpenAI chat/completions
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    payload = {"model": model, "messages": messages}
    if temperature is not None:
        payload["temperature"] = temperature
    if max_tokens is not None:
        payload["max_tokens"] = max_tokens
    return resolve_endpoint(provider, model, account_id, dry_run), payload


def _openai_text(data):
    if "error" in data and not data.get("choices"):
        err = data["error"]
        status = None
        if isinstance(err, dict):
            try:
                status = int(err.get("code"))
            except (TypeError, ValueError):
                status = None
        raise LLMError("API error: %s" % (err.get("message", err) if isinstance(err, dict) else err), status)
    content = data["choices"][0]["message"].get("content")
    if isinstance(content, list):  # part-based content
        content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
    if content is None or not str(content).strip():
        # some free reasoning models consume tokens in reasoning and return empty content:
        # treat it as a retryable error, so the fallback chain moves to the next model
        raise LLMError("empty response from the model (content null or empty)", retryable=True)
    return content


def extract_text(provider, data):
    try:
        if provider != "gemini":
            return _openai_text(data)
        if "error" in data and "candidates" not in data:
            err = data["error"]
            raise LLMError("API error: %s" % (err.get("message", err) if isinstance(err, dict) else err))
        cands = data.get("candidates") or []
        if not cands:
            reason = (data.get("promptFeedback") or {}).get("blockReason", "no response")
            raise LLMError(f"no candidate in the Gemini response ({reason})")
        parts = (cands[0].get("content") or {}).get("parts") or []
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text and cands[0].get("finishReason"):
            raise LLMError("empty Gemini response (finishReason={})".format(cands[0]["finishReason"]))
        return text
    except (KeyError, IndexError, TypeError, AttributeError):
        raise LLMError("unexpected response format from the provider") from None


def call_api(provider, endpoint, payload, api_key, timeout=120):
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if provider == "gemini":
        headers["x-goog-api-key"] = api_key  # never the key in the query string
    elif api_key:
        headers["Authorization"] = "Bearer " + api_key
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(endpoint, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            err_body = exc.read().decode("utf-8", "replace")[:2000]
            parsed = json.loads(err_body)
            if isinstance(parsed, list) and parsed:
                parsed = parsed[0]
            if isinstance(parsed, dict):
                err = parsed.get("error", parsed)
                if isinstance(parsed.get("errors"), list) and parsed["errors"] and not isinstance(err, dict):
                    err = parsed["errors"][0]  # Cloudflare format
            else:
                err = parsed
            detail = err.get("message", "") if isinstance(err, dict) else str(err)
            meta = err.get("metadata") if isinstance(err, dict) else None
            if isinstance(meta, dict) and meta.get("raw"):
                # OpenRouter: the real reason (e.g. upstream rate limit) is in metadata.raw
                detail = "{} - {}".format(detail, meta["raw"]) if detail else str(meta["raw"])
        except Exception:  # noqa: BLE001 - error body not JSON or unexpected: empty detail
            detail = ""
        hint = ""
        if exc.code == 429:
            hint = " (request/quota limit reached: retry later)"
        elif exc.code == 404:
            hint = " (model not found: check --model)"
        raise LLMError(
            redact(f"HTTP {exc.code}{hint}: {detail}", [api_key] + env_secrets()).strip(), exc.code
        ) from None
    except urllib.error.URLError as exc:
        raise LLMError(redact(f"network error: {exc.reason}", [api_key] + env_secrets())) from None
    except TimeoutError:
        raise LLMError(f"timeout after {timeout} s") from None
    try:
        return json.loads(raw)
    except ValueError:
        raise LLMError("non-JSON response from the provider") from None


def get_api_key(provider):
    """Returns the key. For ovh the key is optional (anonymous tier)."""
    cfg = PROVIDERS[provider]
    if provider == "ovh":
        return os.environ.get(cfg["optional_env_key"], "").strip()
    for name in cfg["env_keys"]:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    raise LLMError("environment variable {} not set".format(" or ".join(cfg["env_keys"])))


def model_chain(provider, model, no_fallback=False, fallback_models=None):
    """Ordered list of models to try: the requested model first, then the fallbacks."""
    chain = [model]
    if no_fallback:
        return chain
    if fallback_models is not None:
        extra = [m.strip() for m in fallback_models.split(",") if m.strip()]
    else:
        extra = list(PROVIDERS[provider].get("fallbacks") or [])
    for m in extra:
        if m not in chain:
            chain.append(m)
    return chain


def build_parser():
    p = argparse.ArgumentParser(
        prog="free_llm.py",
        description="Calls a free LLM model (OpenRouter, Gemini, OVHcloud, Groq, Cloudflare, Vercel) "
        "from the command line. API keys only from environment variables. WARNING: " + PRIVACY_NOTE,
        epilog=PRIVACY_NOTE,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "--provider", choices=sorted(PROVIDERS), default="openrouter", help="provider to use (default: openrouter)"
    )
    p.add_argument("--model", help="alternative model (default: the provider's)")
    src = p.add_mutually_exclusive_group()
    src.add_argument("--prompt", help="prompt text; '-' reads from stdin")
    src.add_argument("--prompt-file", help="UTF-8 file with the prompt; '-' reads from stdin")
    p.add_argument("--system", help="system instruction (optional)")
    p.add_argument("--temperature", type=float, help="sampling temperature")
    p.add_argument(
        "--max-tokens",
        type=int,
        help="maximum number of tokens in output (for reasoning models a value below 256 is raised to 256)",
    )
    p.add_argument("--timeout", type=float, default=120, help="HTTP timeout in seconds (default: 120)")
    p.add_argument("--json", action="store_true", help="print the raw JSON response from the provider")
    p.add_argument("--output", help="write the result to a file instead of stdout")
    p.add_argument(
        "--no-fallback", action="store_true", help="disable automatic fallback on HTTP 429/5xx or empty response"
    )
    p.add_argument(
        "--fallback-models",
        help="comma-separated list of fallback models, tried after --model (replaces the default one)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="show endpoint and payload without calling the API and without printing secrets",
    )
    return p


def main(argv=None, stdin=None, stdout=None, stderr=None):
    stdout = stdout or sys.stdout
    stderr = stderr or sys.stderr
    args = build_parser().parse_args(argv)
    cfg = PROVIDERS[args.provider]
    model = args.model or cfg["default_model"]
    try:
        prompt = read_prompt(args, stdin)
        if not prompt.strip():
            raise LLMError("the prompt is empty")
        chain = model_chain(args.provider, model, args.no_fallback, args.fallback_models)
        account_id = os.environ.get(cfg.get("account_env", ""), "").strip() if cfg.get("account_env") else None
        if args.dry_run:
            endpoint, payload = build_request(
                args.provider, model, prompt, args.system, args.temperature, args.max_tokens, account_id, dry_run=True
            )
            env_names = cfg["env_keys"] or [cfg.get("optional_env_key")]
            headers = {"Content-Type": "application/json"}
            if args.provider == "gemini":
                headers["x-goog-api-key"] = f"<from {env_names[0]}, not shown>"
            elif args.provider == "ovh":
                headers["Authorization"] = f"<optional, from {env_names[0]}, not shown>"
            else:
                headers["Authorization"] = "<from {}, not shown>".format(" or ".join(env_names))
            preview = {
                "provider": args.provider,
                "model": model,
                "method": "POST",
                "endpoint": endpoint,
                "headers": headers,
                "api_key_env": " or ".join(n for n in env_names if n) or None,
                "api_key_present": any(bool(os.environ.get(n)) for n in env_names if n),
                "payload": payload,
            }
            if cfg.get("account_env"):
                preview["account_id_env"] = cfg["account_env"]
                preview["account_id_present"] = bool(account_id)
            if len(chain) > 1:
                preview["fallback_chain"] = chain
            preview["privacy"] = PRIVACY_NOTE
            stdout.write(json.dumps(preview, ensure_ascii=False, indent=2) + "\n")
            return 0
        api_key = get_api_key(args.provider)
        if cfg.get("account_env") and not account_id:
            raise LLMError("environment variable {} not set".format(cfg["account_env"]))
        data = None
        used_model = model
        attempts = []
        last_error = None
        for idx, candidate in enumerate(chain):
            used_model = candidate
            endpoint, payload = build_request(
                args.provider, candidate, prompt, args.system, args.temperature, args.max_tokens, account_id
            )
            try:
                data = call_api(args.provider, endpoint, payload, api_key, args.timeout)
                extract_text(args.provider, data)  # validate the response (may contain a 429/5xx error in the body)
                last_error = None
                break
            except LLMError as exc:
                attempts.append({"model": candidate, "error": str(exc)})
                last_error = exc
                if not exc.retryable or idx == len(chain) - 1:
                    break
                stderr.write(f"fallback: {candidate} not available ({exc}); trying {chain[idx + 1]}\n")
        if last_error is not None:
            if len(attempts) > 1:
                tried = ", ".join(a["model"] for a in attempts)
                raise LLMError(f"{last_error}; fallback exhausted after {len(attempts)} models: {tried}")
            raise last_error
        fallback_used = used_model != model
        if fallback_used:
            stderr.write(f"model used: {used_model} (fallback from {model})\n")
        if args.json:
            if fallback_used and isinstance(data, dict):
                data = dict(data)
                data["_free_llm"] = {
                    "provider": args.provider,
                    "requested_model": model,
                    "used_model": used_model,
                    "fallback_used": True,
                    "attempts": attempts,
                }
            result = json.dumps(data, ensure_ascii=False, indent=2)
        else:
            result = extract_text(args.provider, data).rstrip() + "\n"
        result = redact(result, [api_key] + env_secrets())
        if args.output:
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(result)
        else:
            stdout.write(result)
        return 0
    except LLMError as exc:
        stderr.write(f"error: {redact(exc, env_secrets())}\n")
        return 1
    except OSError as exc:
        stderr.write(f"error: {redact(exc, env_secrets())}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
