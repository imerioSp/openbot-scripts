#!/usr/bin/env python3
"""Chiama un modello LLM gratuito (o con quota gratuita) da riga di comando.

Provider supportati (--provider):
  openrouter  modello predefinito prime-intellect/intellect-4:free
              chiave letta solo dalla variabile d'ambiente OPENROUTER_API_KEY
              fallback automatico su HTTP 429/5xx o risposta vuota:
              prime-intellect/intellect-4:free -> nvidia/nemotron-3.5-super-vl:free ->
              particle-ai/particle-1:free -> z-ai/glm-5.3:free ->
              google/gemma-4-31b-it:free -> nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free ->
              recursive/flint-v1.1:free -> nvidia/nemotron-3.5-lightning:free -> openrouter/free
              modelli reasoning: se --max-tokens e' sotto 256 viene alzato a 256, perche' con un
              budget basso consumano i token nel ragionamento e restituiscono content vuoto
  gemini      modello predefinito gemini-helium
              chiave letta solo dalla variabile d'ambiente GEMINI_API_KEY
  ovh         OVHcloud AI Endpoints, tier anonimo UE (Francia), nessuna chiave richiesta
              (2 richieste/minuto per IP e per modello); modello predefinito Olala-v1.0-mini-7A1B
              (gratuito); usa OVH_AI_ENDPOINTS_ACCESS_TOKEN solo se impostata
  groq        modello predefinito openai/gpt-oss-120b, chiave GROQ_API_KEY
              fallback opzionale su qwen/qwen3.8-27b (HTTP 429/5xx)
  cloudflare  Cloudflare Workers AI, modello predefinito @cf/meta/llama-3.3-70b-instruct-fp8-fast
              chiavi CLOUDFLARE_API_TOKEN e CLOUDFLARE_ACCOUNT_ID
  vercel      Vercel AI Gateway, modello predefinito google/gemini-2.5-flash-lite
              chiave AI_GATEWAY_API_KEY (oppure VERCEL_OIDC_TOKEN)

SICUREZZA E PRIVACY:
  - Le chiavi API vengono lette solo dalle variabili d'ambiente e non vengono mai
    stampate su stdout, stderr o nei log (gli eventuali messaggi di errore vengono ripuliti).
  - I modelli gratuiti (free tier) e le quote gratuite vanno usati SOLO su dati non privati
    e non sensibili: mai dati fiscali o personali (nel free tier il fornitore puo' usare i
    prompt per migliorare i propri prodotti). Per dati riservati usa script locali.
  - Lo script non salva prompt ne' risposte su disco, salvo --output esplicito.

Usa solo la libreria standard di Python (nessuna dipendenza esterna).

Esempi:
  python llm/free_llm.py --provider openrouter --prompt "Rispondi solo OK"
  python llm/free_llm.py --provider gemini --prompt-file richiesta.txt --system "Rispondi in italiano"
  echo "Riassumi: ..." | python llm/free_llm.py --provider openrouter --prompt - --json
  python llm/free_llm.py --provider ovh --prompt "Riassumi il testo pubblico ..."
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

# Modelli reasoning (anche se non hanno 'reasoning' nel nome): con un max_tokens basso consumano il budget nel ragionamento e
# restituiscono content vuoto. Per questi il max_tokens effettivo e' almeno 256.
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
        "env_keys": [],  # tier anonimo; chiave facoltativa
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
    "I modelli gratuiti (free tier), incluso gemini-helium, vanno usati solo su dati non privati "
    "e non sensibili (mai dati fiscali o personali)."
)
USER_AGENT = "openbot-scripts/free_llm"


class LLMError(Exception):
    """Errore gestito: messaggio gia' ripulito dai segreti."""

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
            raise LLMError(f"impossibile leggere --prompt-file: {exc.strerror}") from exc
    if args.prompt is not None and args.prompt != "-":
        return args.prompt
    if args.prompt == "-" or not stdin.isatty():
        return stdin.read()
    raise LLMError("nessun prompt: usa --prompt, --prompt-file oppure stdin (-)")


def resolve_endpoint(provider, model, account_id=None, dry_run=False):
    cfg = PROVIDERS[provider]
    if provider == "cloudflare":
        if not account_id:
            if dry_run:
                account_id = "{CLOUDFLARE_ACCOUNT_ID}"
            else:
                raise LLMError("variabile d'ambiente CLOUDFLARE_ACCOUNT_ID non impostata")
        return cfg["endpoint"].replace("{account_id}", account_id)
    if provider == "gemini":
        return cfg["endpoint"].format(model=model)
    return cfg["endpoint"]


def is_reasoning_model(model):
    """True se il modello e' un modello reasoning noto o ha 'reasoning'/'thinking' nel nome."""
    name = (model or "").strip().lower()
    return name in REASONING_MODELS or any(marker in name for marker in REASONING_MARKERS)


def effective_max_tokens(model, max_tokens):
    """max_tokens effettivo: per i modelli reasoning alza un valore esplicito sotto 256 a 256.

    Se --max-tokens non e' indicato (None) non viene inviato alcun limite, come prima.
    """
    if max_tokens is None:
        return None
    if is_reasoning_model(model) and max_tokens < REASONING_MIN_MAX_TOKENS:
        return REASONING_MIN_MAX_TOKENS
    return max_tokens


def build_request(
    provider, model, prompt, system=None, temperature=None, max_tokens=None, account_id=None, dry_run=False
):
    """Restituisce (endpoint, payload) senza intestazioni con segreti."""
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
    # tutti gli altri provider sono compatibili con OpenAI chat/completions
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
        raise LLMError("errore API: %s" % (err.get("message", err) if isinstance(err, dict) else err), status)
    content = data["choices"][0]["message"].get("content")
    if isinstance(content, list):  # contenuto a parti
        content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
    if content is None or not str(content).strip():
        # alcuni modelli reasoning free consumano i token nel ragionamento e restituiscono content vuoto:
        # trattalo come errore retriabile, cosi' la catena di fallback passa al modello successivo
        raise LLMError("risposta vuota dal modello (content nullo o vuoto)", retryable=True)
    return content


def extract_text(provider, data):
    try:
        if provider != "gemini":
            return _openai_text(data)
        if "error" in data and "candidates" not in data:
            err = data["error"]
            raise LLMError("errore API: %s" % (err.get("message", err) if isinstance(err, dict) else err))
        cands = data.get("candidates") or []
        if not cands:
            reason = (data.get("promptFeedback") or {}).get("blockReason", "nessuna risposta")
            raise LLMError(f"nessun candidato nella risposta Gemini ({reason})")
        parts = (cands[0].get("content") or {}).get("parts") or []
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text and cands[0].get("finishReason"):
            raise LLMError("risposta Gemini vuota (finishReason={})".format(cands[0]["finishReason"]))
        return text
    except (KeyError, IndexError, TypeError, AttributeError):
        raise LLMError("formato di risposta inatteso dal provider") from None


def call_api(provider, endpoint, payload, api_key, timeout=120):
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if provider == "gemini":
        headers["x-goog-api-key"] = api_key  # mai la chiave nella query string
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
                    err = parsed["errors"][0]  # formato Cloudflare
            else:
                err = parsed
            detail = err.get("message", "") if isinstance(err, dict) else str(err)
            meta = err.get("metadata") if isinstance(err, dict) else None
            if isinstance(meta, dict) and meta.get("raw"):
                # OpenRouter: il motivo reale (es. rate limit upstream) sta in metadata.raw
                detail = "{} - {}".format(detail, meta["raw"]) if detail else str(meta["raw"])
        except Exception:  # noqa: BLE001 - corpo errore non JSON o inatteso: dettaglio vuoto
            detail = ""
        hint = ""
        if exc.code == 429:
            hint = " (limite di richieste/quota raggiunto: riprova piu' tardi)"
        elif exc.code == 404:
            hint = " (modello non trovato: controlla --model)"
        raise LLMError(
            redact(f"HTTP {exc.code}{hint}: {detail}", [api_key] + env_secrets()).strip(), exc.code
        ) from None
    except urllib.error.URLError as exc:
        raise LLMError(redact(f"errore di rete: {exc.reason}", [api_key] + env_secrets())) from None
    except TimeoutError:
        raise LLMError(f"timeout dopo {timeout} s") from None
    try:
        return json.loads(raw)
    except ValueError:
        raise LLMError("risposta non JSON dal provider") from None


def get_api_key(provider):
    """Restituisce la chiave. Per ovh la chiave e' facoltativa (tier anonimo)."""
    cfg = PROVIDERS[provider]
    if provider == "ovh":
        return os.environ.get(cfg["optional_env_key"], "").strip()
    for name in cfg["env_keys"]:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    raise LLMError("variabile d'ambiente {} non impostata".format(" o ".join(cfg["env_keys"])))


def model_chain(provider, model, no_fallback=False, fallback_models=None):
    """Lista ordinata di modelli da provare: il modello richiesto per primo, poi i fallback."""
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
        description="Chiama un modello LLM gratuito (OpenRouter, Gemini, OVHcloud, Groq, Cloudflare, Vercel) "
        "da riga di comando. Chiavi API solo da variabili d'ambiente. ATTENZIONE: " + PRIVACY_NOTE,
        epilog=PRIVACY_NOTE,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "--provider", choices=sorted(PROVIDERS), default="openrouter", help="provider da usare (default: openrouter)"
    )
    p.add_argument("--model", help="modello alternativo (default: quello del provider)")
    src = p.add_mutually_exclusive_group()
    src.add_argument("--prompt", help="testo del prompt; '-' legge da stdin")
    src.add_argument("--prompt-file", help="file UTF-8 con il prompt; '-' legge da stdin")
    p.add_argument("--system", help="istruzione di sistema (facoltativa)")
    p.add_argument("--temperature", type=float, help="temperatura di campionamento")
    p.add_argument(
        "--max-tokens",
        type=int,
        help="numero massimo di token in output (per i modelli reasoning un valore sotto 256 viene alzato a 256)",
    )
    p.add_argument("--timeout", type=float, default=120, help="timeout HTTP in secondi (default: 120)")
    p.add_argument("--json", action="store_true", help="stampa la risposta JSON grezza del provider")
    p.add_argument("--output", help="scrive il risultato su file invece che su stdout")
    p.add_argument(
        "--no-fallback", action="store_true", help="disattiva il fallback automatico su HTTP 429/5xx o risposta vuota"
    )
    p.add_argument(
        "--fallback-models",
        help="lista di modelli di fallback separati da virgola, provati dopo --model (sostituisce quella predefinita)",
    )
    p.add_argument(
        "--dry-run", action="store_true", help="mostra endpoint e payload senza chiamare l'API e senza stampare segreti"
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
            raise LLMError("il prompt e' vuoto")
        chain = model_chain(args.provider, model, args.no_fallback, args.fallback_models)
        account_id = os.environ.get(cfg.get("account_env", ""), "").strip() if cfg.get("account_env") else None
        if args.dry_run:
            endpoint, payload = build_request(
                args.provider, model, prompt, args.system, args.temperature, args.max_tokens, account_id, dry_run=True
            )
            env_names = cfg["env_keys"] or [cfg.get("optional_env_key")]
            headers = {"Content-Type": "application/json"}
            if args.provider == "gemini":
                headers["x-goog-api-key"] = f"<da {env_names[0]}, non mostrata>"
            elif args.provider == "ovh":
                headers["Authorization"] = f"<facoltativa, da {env_names[0]}, non mostrata>"
            else:
                headers["Authorization"] = "<da {}, non mostrata>".format(" o ".join(env_names))
            preview = {
                "provider": args.provider,
                "model": model,
                "method": "POST",
                "endpoint": endpoint,
                "headers": headers,
                "api_key_env": " o ".join(n for n in env_names if n) or None,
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
            raise LLMError("variabile d'ambiente {} non impostata".format(cfg["account_env"]))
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
                extract_text(args.provider, data)  # valida la risposta (puo' contenere un errore 429/5xx nel corpo)
                last_error = None
                break
            except LLMError as exc:
                attempts.append({"model": candidate, "error": str(exc)})
                last_error = exc
                if not exc.retryable or idx == len(chain) - 1:
                    break
                stderr.write(f"fallback: {candidate} non disponibile ({exc}); provo {chain[idx + 1]}\n")
        if last_error is not None:
            if len(attempts) > 1:
                tried = ", ".join(a["model"] for a in attempts)
                raise LLMError(f"{last_error}; fallback esaurito dopo {len(attempts)} modelli: {tried}")
            raise last_error
        fallback_used = used_model != model
        if fallback_used:
            stderr.write(f"modello usato: {used_model} (fallback da {model})\n")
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
        stderr.write(f"errore: {redact(exc, env_secrets())}\n")
        return 1
    except OSError as exc:
        stderr.write(f"errore: {redact(exc, env_secrets())}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
