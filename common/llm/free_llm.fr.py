#!/usr/bin/env python3
"""Appelle un modèle LLM gratuit (ou avec quota gratuit) depuis la ligne de commande.

Providers supportés (--provider) :
  openrouter  modèle par défaut prime-intellect/intellect-4:free
              clé lue uniquement depuis la variable d'environnement OPENROUTER_API_KEY
              fallback automatique sur HTTP 429/5xx ou réponse vide :
              prime-intellect/intellect-4:free -> nvidia/nemotron-3.5-super-vl:free ->
              particle-ai/particle-1:free -> z-ai/glm-5.3:free ->
              google/gemma-4-31b-it:free -> nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free ->
              recursive/flint-v1.1:free -> nvidia/nemotron-3.5-lightning:free -> openrouter/free
              modèles reasoning : si --max-tokens est sous 256 il est relevé à 256, car avec un
              budget bas ils consomment les tokens dans le raisonnement et renvoient un content vide
  gemini      modèle par défaut gemini-helium
              clé lue uniquement depuis la variable d'environnement GEMINI_API_KEY
  ovh         OVHcloud AI Endpoints, tier anonyme UE (France), aucune clé requise
              (2 requêtes/minute par IP et par modèle) ; modèle par défaut Olala-v1.0-mini-7A1B
              (gratuit) ; utilise OVH_AI_ENDPOINTS_ACCESS_TOKEN seulement s'il est défini
  groq        modèle par défaut openai/gpt-oss-120b, clé GROQ_API_KEY
              fallback optionnel vers qwen/qwen3.8-27b (HTTP 429/5xx)
  cloudflare  Cloudflare Workers AI, modèle par défaut @cf/meta/llama-3.3-70b-instruct-fp8-fast
              clés CLOUDFLARE_API_TOKEN et CLOUDFLARE_ACCOUNT_ID
  vercel      Vercel AI Gateway, modèle par défaut google/gemini-2.5-flash-lite
              clé AI_GATEWAY_API_KEY (ou VERCEL_OIDC_TOKEN)

SÉCURITÉ ET CONFIDENTIALITÉ :
  - Les clés API sont lues uniquement depuis les variables d'environnement et ne sont jamais
    affichées sur stdout, stderr ou dans les logs (les éventuels messages d'erreur sont nettoyés).
  - Les modèles gratuits (free tier) et les quotas gratuits doivent être utilisés UNIQUEMENT sur des
    données non privées et non sensibles : jamais de données fiscales ou personnelles (dans le free
    tier le fournisseur peut utiliser les prompts pour améliorer ses propres produits). Pour des données
    confidentielles utilisez des scripts locaux.
  - Le script n'enregistre ni prompts ni réponses sur disque, sauf si --output est explicite.

N'utilise que la bibliothèque standard de Python (aucune dépendance externe).

Exemples :
  python llm/free_llm.py --provider openrouter --prompt "Réponds juste OK"
  python llm/free_llm.py --provider gemini --prompt-file requete.txt --system "Réponds en français"
  echo "Résume : ..." | python llm/free_llm.py --provider openrouter --prompt - --json
  python llm/free_llm.py --provider ovh --prompt "Résume le texte public ..."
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

# Modèles reasoning (même s'ils n'ont pas 'reasoning' dans le nom) : avec un max_tokens bas ils consomment le budget dans le
# raisonnement et renvoient un content vide. Pour ceux-ci le max_tokens effectif est d'au moins 256.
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
        "env_keys": [],  # tier anonyme ; clé facultative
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
    "Les modèles gratuits (free tier), y compris gemini-helium, doivent être utilisés uniquement sur des "
    "données non privées et non sensibles (jamais de données fiscales ou personnelles)."
)
USER_AGENT = "openbot-scripts/free_llm"


class LLMError(Exception):
    """Erreur gérée : message déjà nettoyé des secrets."""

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
            raise LLMError(f"impossible de lire --prompt-file : {exc.strerror}") from exc
    if args.prompt is not None and args.prompt != "-":
        return args.prompt
    if args.prompt == "-" or not stdin.isatty():
        return stdin.read()
    raise LLMError("aucun prompt : utilisez --prompt, --prompt-file ou stdin (-)")


def resolve_endpoint(provider, model, account_id=None, dry_run=False):
    cfg = PROVIDERS[provider]
    if provider == "cloudflare":
        if not account_id:
            if dry_run:
                account_id = "{CLOUDFLARE_ACCOUNT_ID}"
            else:
                raise LLMError("variable d'environnement CLOUDFLARE_ACCOUNT_ID non définie")
        return cfg["endpoint"].replace("{account_id}", account_id)
    if provider == "gemini":
        return cfg["endpoint"].format(model=model)
    return cfg["endpoint"]


def is_reasoning_model(model):
    """True si le modèle est un modèle reasoning connu ou a 'reasoning'/'thinking' dans le nom."""
    name = (model or "").strip().lower()
    return name in REASONING_MODELS or any(marker in name for marker in REASONING_MARKERS)


def effective_max_tokens(model, max_tokens):
    """max_tokens effectif : pour les modèles reasoning il relève une valeur explicite sous 256 à 256.

    Si --max-tokens n'est pas indiqué (None) aucune limite n'est envoyée, comme avant.
    """
    if max_tokens is None:
        return None
    if is_reasoning_model(model) and max_tokens < REASONING_MIN_MAX_TOKENS:
        return REASONING_MIN_MAX_TOKENS
    return max_tokens


def build_request(
    provider, model, prompt, system=None, temperature=None, max_tokens=None, account_id=None, dry_run=False
):
    """Renvoie (endpoint, payload) sans en-têtes contenant des secrets."""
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
    # tous les autres providers sont compatibles avec OpenAI chat/completions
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
        raise LLMError("erreur API : %s" % (err.get("message", err) if isinstance(err, dict) else err), status)
    content = data["choices"][0]["message"].get("content")
    if isinstance(content, list):  # contenu en parties
        content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
    if content is None or not str(content).strip():
        # certains modèles reasoning gratuits consomment les tokens dans le raisonnement et renvoient un content vide :
        # traite-le comme une erreur réutilisable, ainsi la chaîne de fallback passe au modèle suivant
        raise LLMError("réponse vide du modèle (content nul ou vide)", retryable=True)
    return content


def extract_text(provider, data):
    try:
        if provider != "gemini":
            return _openai_text(data)
        if "error" in data and "candidates" not in data:
            err = data["error"]
            raise LLMError("erreur API : %s" % (err.get("message", err) if isinstance(err, dict) else err))
        cands = data.get("candidates") or []
        if not cands:
            reason = (data.get("promptFeedback") or {}).get("blockReason", "aucune réponse")
            raise LLMError(f"aucun candidat dans la réponse Gemini ({reason})")
        parts = (cands[0].get("content") or {}).get("parts") or []
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text and cands[0].get("finishReason"):
            raise LLMError("réponse Gemini vide (finishReason={})".format(cands[0]["finishReason"]))
        return text
    except (KeyError, IndexError, TypeError, AttributeError):
        raise LLMError("format de réponse inattendu du provider") from None


def call_api(provider, endpoint, payload, api_key, timeout=120):
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if provider == "gemini":
        headers["x-goog-api-key"] = api_key  # jamais la clé dans la query string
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
                    err = parsed["errors"][0]  # format Cloudflare
            else:
                err = parsed
            detail = err.get("message", "") if isinstance(err, dict) else str(err)
            meta = err.get("metadata") if isinstance(err, dict) else None
            if isinstance(meta, dict) and meta.get("raw"):
                # OpenRouter : la vraie raison (ex. rate limit upstream) est dans metadata.raw
                detail = "{} - {}".format(detail, meta["raw"]) if detail else str(meta["raw"])
        except Exception:  # noqa: BLE001 - corps d'erreur non JSON ou inattendu : détail vide
            detail = ""
        hint = ""
        if exc.code == 429:
            hint = " (limite de requêtes/quota atteinte : réessayez plus tard)"
        elif exc.code == 404:
            hint = " (modèle introuvable : vérifiez --model)"
        raise LLMError(
            redact(f"HTTP {exc.code}{hint} : {detail}", [api_key] + env_secrets()).strip(), exc.code
        ) from None
    except urllib.error.URLError as exc:
        raise LLMError(redact(f"erreur réseau : {exc.reason}", [api_key] + env_secrets())) from None
    except TimeoutError:
        raise LLMError(f"timeout après {timeout} s") from None
    try:
        return json.loads(raw)
    except ValueError:
        raise LLMError("réponse non JSON du provider") from None


def get_api_key(provider):
    """Renvoie la clé. Pour ovh la clé est facultative (tier anonyme)."""
    cfg = PROVIDERS[provider]
    if provider == "ovh":
        return os.environ.get(cfg["optional_env_key"], "").strip()
    for name in cfg["env_keys"]:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    raise LLMError("variable d'environnement {} non définie".format(" ou ".join(cfg["env_keys"])))


def model_chain(provider, model, no_fallback=False, fallback_models=None):
    """Liste ordonnée de modèles à essayer : le modèle demandé d'abord, puis les fallbacks."""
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
        description="Appelle un modèle LLM gratuit (OpenRouter, Gemini, OVHcloud, Groq, Cloudflare, Vercel) "
        "depuis la ligne de commande. Clés API uniquement depuis les variables d'environnement. ATTENTION : "
        + PRIVACY_NOTE,
        epilog=PRIVACY_NOTE,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "--provider", choices=sorted(PROVIDERS), default="openrouter", help="provider à utiliser (défaut : openrouter)"
    )
    p.add_argument("--model", help="modèle alternatif (défaut : celui du provider)")
    src = p.add_mutually_exclusive_group()
    src.add_argument("--prompt", help="texte du prompt ; '-' lit depuis stdin")
    src.add_argument("--prompt-file", help="fichier UTF-8 avec le prompt ; '-' lit depuis stdin")
    p.add_argument("--system", help="instruction système (facultative)")
    p.add_argument("--temperature", type=float, help="température d'échantillonnage")
    p.add_argument(
        "--max-tokens",
        type=int,
        help="nombre maximal de tokens en sortie (pour les modèles reasoning une valeur sous 256 est relevée à 256)",
    )
    p.add_argument("--timeout", type=float, default=120, help="timeout HTTP en secondes (défaut : 120)")
    p.add_argument("--json", action="store_true", help="affiche la réponse JSON brute du provider")
    p.add_argument("--output", help="écrit le résultat dans un fichier au lieu de stdout")
    p.add_argument(
        "--no-fallback", action="store_true", help="désactive le fallback automatique sur HTTP 429/5xx ou réponse vide"
    )
    p.add_argument(
        "--fallback-models",
        help="liste de modèles de fallback séparés par des virgules, essayés après --model (remplace celle par défaut)",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="affiche endpoint et payload sans appeler l'API et sans afficher les secrets",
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
            raise LLMError("le prompt est vide")
        chain = model_chain(args.provider, model, args.no_fallback, args.fallback_models)
        account_id = os.environ.get(cfg.get("account_env", ""), "").strip() if cfg.get("account_env") else None
        if args.dry_run:
            endpoint, payload = build_request(
                args.provider, model, prompt, args.system, args.temperature, args.max_tokens, account_id, dry_run=True
            )
            env_names = cfg["env_keys"] or [cfg.get("optional_env_key")]
            headers = {"Content-Type": "application/json"}
            if args.provider == "gemini":
                headers["x-goog-api-key"] = f"<depuis {env_names[0]}, non affiché>"
            elif args.provider == "ovh":
                headers["Authorization"] = f"<facultatif, depuis {env_names[0]}, non affiché>"
            else:
                headers["Authorization"] = "<depuis {}, non affiché>".format(" ou ".join(env_names))
            preview = {
                "provider": args.provider,
                "model": model,
                "method": "POST",
                "endpoint": endpoint,
                "headers": headers,
                "api_key_env": " ou ".join(n for n in env_names if n) or None,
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
            raise LLMError("variable d'environnement {} non définie".format(cfg["account_env"]))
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
                extract_text(args.provider, data)  # valide la réponse (peut contenir une erreur 429/5xx dans le corps)
                last_error = None
                break
            except LLMError as exc:
                attempts.append({"model": candidate, "error": str(exc)})
                last_error = exc
                if not exc.retryable or idx == len(chain) - 1:
                    break
                stderr.write(f"fallback : {candidate} non disponible ({exc}) ; j'essaie {chain[idx + 1]}\n")
        if last_error is not None:
            if len(attempts) > 1:
                tried = ", ".join(a["model"] for a in attempts)
                raise LLMError(f"{last_error} ; fallback épuisé après {len(attempts)} modèles : {tried}")
            raise last_error
        fallback_used = used_model != model
        if fallback_used:
            stderr.write(f"modèle utilisé : {used_model} (fallback depuis {model})\n")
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
        stderr.write(f"erreur : {redact(exc, env_secrets())}\n")
        return 1
    except OSError as exc:
        stderr.write(f"erreur : {redact(exc, env_secrets())}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
