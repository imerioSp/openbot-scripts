#!/usr/bin/env python3
"""Ruft ein kostenloses (oder mit Gratis-Kontingent) LLM-Modell von der Kommandozeile auf.

Unterstützte Provider (--provider):
  openrouter  Standardmodell prime-intellect/intellect-4:free
              Schlüssel wird nur aus der Umgebungsvariable OPENROUTER_API_KEY gelesen
              automatischer Fallback bei HTTP 429/5xx oder leerer Antwort:
              prime-intellect/intellect-4:free -> nvidia/nemotron-3.5-super-vl:free ->
              particle-ai/particle-1:free -> z-ai/glm-5.3:free ->
              google/gemma-4-31b-it:free -> nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free ->
              recursive/flint-v1.1:free -> nvidia/nemotron-3.5-lightning:free -> openrouter/free
              Reasoning-Modelle: wenn --max-tokens unter 256 liegt, wird auf 256 erhöht, weil sie bei
              niedrigem Budget die Tokens im Denken verbrauchen und leeren content zurückgeben
  gemini      Standardmodell gemini-helium
              Schlüssel wird nur aus der Umgebungsvariable GEMINI_API_KEY gelesen
  ovh         OVHcloud AI Endpoints, anonyme EU-Stufe (Frankreich), kein Schlüssel erforderlich
              (2 Anfragen/Minute pro IP und pro Modell); Standardmodell Olala-v1.0-mini-7A1B
              (kostenlos); nutzt OVH_AI_ENDPOINTS_ACCESS_TOKEN nur wenn gesetzt
  groq        Standardmodell openai/gpt-oss-120b, Schlüssel GROQ_API_KEY
              optionaler Fallback auf qwen/qwen3.8-27b (HTTP 429/5xx)
  cloudflare  Cloudflare Workers AI, Standardmodell @cf/meta/llama-3.3-70b-instruct-fp8-fast
              Schlüssel CLOUDFLARE_API_TOKEN und CLOUDFLARE_ACCOUNT_ID
  vercel      Vercel AI Gateway, Standardmodell google/gemini-2.5-flash-lite
              Schlüssel AI_GATEWAY_API_KEY (oder VERCEL_OIDC_TOKEN)

SICHERHEIT UND DATENSCHUTZ:
  - API-Schlüssel werden nur aus Umgebungsvariablen gelesen und niemals auf
    stdout, stderr oder in Logs ausgegeben (etwaige Fehlermeldungen werden bereinigt).
  - Kostenlose Modelle (free tier) und Gratis-Kontingente dürfen NUR für nicht private
    und nicht sensible Daten verwendet werden: niemals Steuer- oder Personendaten (im free tier
    kann der Anbieter die Prompts nutzen, um eigene Produkte zu verbessern). Für vertrauliche
    Daten lokale Scripts verwenden.
  - Das Script speichert keine Prompts oder Antworten auf der Festplatte, außer bei explizitem --output.

Verwendet nur die Python-Standardbibliothek (keine externen Abhängigkeiten).

Beispiele:
  python llm/free_llm.py --provider openrouter --prompt "Antworte nur OK"
  python llm/free_llm.py --provider gemini --prompt-file anfrage.txt --system "Antworte auf Deutsch"
  echo "Fasse zusammen: ..." | python llm/free_llm.py --provider openrouter --prompt - --json
  python llm/free_llm.py --provider ovh --prompt "Fasse den öffentlichen Text zusammen ..."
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

# Reasoning-Modelle (auch ohne 'reasoning' im Namen): bei niedrigem max_tokens verbrauchen sie das Budget im Denken und
# geben leeren content zurück. Für diese ist das effektive max_tokens mindestens 256.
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
        "env_keys": [],  # anonyme Stufe; optionaler Schlüssel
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
    "Kostenlose Modelle (free tier), einschließlich gemini-helium, dürfen nur für nicht private "
    "und nicht sensible Daten verwendet werden (niemals Steuer- oder Personendaten)."
)
USER_AGENT = "openbot-scripts/free_llm"


class LLMError(Exception):
    """Behandelter Fehler: Meldung bereits von Secrets bereinigt."""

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
            raise LLMError(f"--prompt-file nicht lesbar: {exc.strerror}") from exc
    if args.prompt is not None and args.prompt != "-":
        return args.prompt
    if args.prompt == "-" or not stdin.isatty():
        return stdin.read()
    raise LLMError("kein Prompt: verwenden Sie --prompt, --prompt-file oder stdin (-)")


def resolve_endpoint(provider, model, account_id=None, dry_run=False):
    cfg = PROVIDERS[provider]
    if provider == "cloudflare":
        if not account_id:
            if dry_run:
                account_id = "{CLOUDFLARE_ACCOUNT_ID}"
            else:
                raise LLMError("Umgebungsvariable CLOUDFLARE_ACCOUNT_ID nicht gesetzt")
        return cfg["endpoint"].replace("{account_id}", account_id)
    if provider == "gemini":
        return cfg["endpoint"].format(model=model)
    return cfg["endpoint"]


def is_reasoning_model(model):
    """True, wenn das Modell ein bekanntes Reasoning-Modell ist oder 'reasoning'/'thinking' im Namen hat."""
    name = (model or "").strip().lower()
    return name in REASONING_MODELS or any(marker in name for marker in REASONING_MARKERS)


def effective_max_tokens(model, max_tokens):
    """Effektives max_tokens: für Reasoning-Modelle wird ein expliziter Wert unter 256 auf 256 erhöht.

    Wenn --max-tokens nicht angegeben ist (None), wird wie bisher kein Limit gesendet.
    """
    if max_tokens is None:
        return None
    if is_reasoning_model(model) and max_tokens < REASONING_MIN_MAX_TOKENS:
        return REASONING_MIN_MAX_TOKENS
    return max_tokens


def build_request(
    provider, model, prompt, system=None, temperature=None, max_tokens=None, account_id=None, dry_run=False
):
    """Gibt (endpoint, payload) ohne Header mit Secrets zurück."""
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
    # alle anderen Provider sind kompatibel mit OpenAI chat/completions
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
        raise LLMError("API-Fehler: %s" % (err.get("message", err) if isinstance(err, dict) else err), status)
    content = data["choices"][0]["message"].get("content")
    if isinstance(content, list):  # content aus Teilen
        content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
    if content is None or not str(content).strip():
        # manche kostenlose Reasoning-Modelle verbrauchen die Tokens im Denken und geben leeren content zurück:
        # als wiederholbaren Fehler behandeln, damit die Fallback-Kette zum nächsten Modell wechselt
        raise LLMError("leere Antwort des Modells (content null oder leer)", retryable=True)
    return content


def extract_text(provider, data):
    try:
        if provider != "gemini":
            return _openai_text(data)
        if "error" in data and "candidates" not in data:
            err = data["error"]
            raise LLMError("API-Fehler: %s" % (err.get("message", err) if isinstance(err, dict) else err))
        cands = data.get("candidates") or []
        if not cands:
            reason = (data.get("promptFeedback") or {}).get("blockReason", "keine Antwort")
            raise LLMError(f"kein Kandidat in der Gemini-Antwort ({reason})")
        parts = (cands[0].get("content") or {}).get("parts") or []
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text and cands[0].get("finishReason"):
            raise LLMError("leere Gemini-Antwort (finishReason={})".format(cands[0]["finishReason"]))
        return text
    except (KeyError, IndexError, TypeError, AttributeError):
        raise LLMError("unerwartetes Antwortformat des Providers") from None


def call_api(provider, endpoint, payload, api_key, timeout=120):
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if provider == "gemini":
        headers["x-goog-api-key"] = api_key  # Schlüssel nie in der Query String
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
                    err = parsed["errors"][0]  # Cloudflare-Format
            else:
                err = parsed
            detail = err.get("message", "") if isinstance(err, dict) else str(err)
            meta = err.get("metadata") if isinstance(err, dict) else None
            if isinstance(meta, dict) and meta.get("raw"):
                # OpenRouter: der eigentliche Grund (z. B. Upstream-Rate-Limit) steht in metadata.raw
                detail = "{} - {}".format(detail, meta["raw"]) if detail else str(meta["raw"])
        except Exception:  # noqa: BLE001 - Fehlerkörper kein JSON oder unerwartet: leerer Detail
            detail = ""
        hint = ""
        if exc.code == 429:
            hint = " (Anfragelimit/Kontingent erreicht: später erneut versuchen)"
        elif exc.code == 404:
            hint = " (Modell nicht gefunden: --model prüfen)"
        raise LLMError(
            redact(f"HTTP {exc.code}{hint}: {detail}", [api_key] + env_secrets()).strip(), exc.code
        ) from None
    except urllib.error.URLError as exc:
        raise LLMError(redact(f"Netzwerkfehler: {exc.reason}", [api_key] + env_secrets())) from None
    except TimeoutError:
        raise LLMError(f"Timeout nach {timeout} s") from None
    try:
        return json.loads(raw)
    except ValueError:
        raise LLMError("keine-JSON-Antwort vom Provider") from None


def get_api_key(provider):
    """Gibt den Schlüssel zurück. Bei ovh ist der Schlüssel optional (anonyme Stufe)."""
    cfg = PROVIDERS[provider]
    if provider == "ovh":
        return os.environ.get(cfg["optional_env_key"], "").strip()
    for name in cfg["env_keys"]:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    raise LLMError("Umgebungsvariable {} nicht gesetzt".format(" oder ".join(cfg["env_keys"])))


def model_chain(provider, model, no_fallback=False, fallback_models=None):
    """Sortierte Liste der auszuprobierenden Modelle: das angeforderte Modell zuerst, dann die Fallbacks."""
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
        description="Ruft ein kostenloses LLM-Modell (OpenRouter, Gemini, OVHcloud, Groq, Cloudflare, Vercel) "
        "von der Kommandozeile auf. API-Schlüssel nur aus Umgebungsvariablen. ACHTUNG: " + PRIVACY_NOTE,
        epilog=PRIVACY_NOTE,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "--provider",
        choices=sorted(PROVIDERS),
        default="openrouter",
        help="zu verwendender Provider (Standard: openrouter)",
    )
    p.add_argument("--model", help="alternatives Modell (Standard: das des Providers)")
    src = p.add_mutually_exclusive_group()
    src.add_argument("--prompt", help="Prompt-Text; '-' liest von stdin")
    src.add_argument("--prompt-file", help="UTF-8-Datei mit dem Prompt; '-' liest von stdin")
    p.add_argument("--system", help="System-Anweisung (optional)")
    p.add_argument("--temperature", type=float, help="Sampling-Temperatur")
    p.add_argument(
        "--max-tokens",
        type=int,
        help="maximale Anzahl an Tokens in der Ausgabe (bei Reasoning-Modellen wird ein Wert unter 256 auf 256 erhöht)",
    )
    p.add_argument("--timeout", type=float, default=120, help="HTTP-Timeout in Sekunden (Standard: 120)")
    p.add_argument("--json", action="store_true", help="gibt die rohe JSON-Antwort des Providers aus")
    p.add_argument("--output", help="schreibt das Ergebnis in eine Datei statt auf stdout")
    p.add_argument(
        "--no-fallback",
        action="store_true",
        help="deaktiviert den automatischen Fallback bei HTTP 429/5xx oder leerer Antwort",
    )
    p.add_argument(
        "--fallback-models",
        help="kommagetrennte Liste von Fallback-Modellen, nach --model ausprobiert (ersetzt die Standardliste)",
    )
    p.add_argument("--dry-run", action="store_true", help="zeigt Endpoint und Payload ohne API-Aufruf und ohne Secrets")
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
            raise LLMError("der Prompt ist leer")
        chain = model_chain(args.provider, model, args.no_fallback, args.fallback_models)
        account_id = os.environ.get(cfg.get("account_env", ""), "").strip() if cfg.get("account_env") else None
        if args.dry_run:
            endpoint, payload = build_request(
                args.provider, model, prompt, args.system, args.temperature, args.max_tokens, account_id, dry_run=True
            )
            env_names = cfg["env_keys"] or [cfg.get("optional_env_key")]
            headers = {"Content-Type": "application/json"}
            if args.provider == "gemini":
                headers["x-goog-api-key"] = f"<aus {env_names[0]}, nicht angezeigt>"
            elif args.provider == "ovh":
                headers["Authorization"] = f"<optional, aus {env_names[0]}, nicht angezeigt>"
            else:
                headers["Authorization"] = "<aus {}, nicht angezeigt>".format(" oder ".join(env_names))
            preview = {
                "provider": args.provider,
                "model": model,
                "method": "POST",
                "endpoint": endpoint,
                "headers": headers,
                "api_key_env": " oder ".join(n for n in env_names if n) or None,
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
            raise LLMError("Umgebungsvariable {} nicht gesetzt".format(cfg["account_env"]))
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
                extract_text(args.provider, data)  # validiert die Antwort (kann einen 429/5xx-Fehler im Body enthalten)
                last_error = None
                break
            except LLMError as exc:
                attempts.append({"model": candidate, "error": str(exc)})
                last_error = exc
                if not exc.retryable or idx == len(chain) - 1:
                    break
                stderr.write(f"Fallback: {candidate} nicht verfügbar ({exc}); versuche {chain[idx + 1]}\n")
        if last_error is not None:
            if len(attempts) > 1:
                tried = ", ".join(a["model"] for a in attempts)
                raise LLMError(f"{last_error}; Fallback erschöpft nach {len(attempts)} Modellen: {tried}")
            raise last_error
        fallback_used = used_model != model
        if fallback_used:
            stderr.write(f"verwendetes Modell: {used_model} (Fallback von {model})\n")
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
        stderr.write(f"Fehler: {redact(exc, env_secrets())}\n")
        return 1
    except OSError as exc:
        stderr.write(f"Fehler: {redact(exc, env_secrets())}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
