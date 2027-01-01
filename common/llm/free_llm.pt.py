#!/usr/bin/env python3
"""Chama um modelo LLM gratuito (ou com cota gratuita) a partir da linha de comandos.

Providers suportados (--provider):
  openrouter  modelo predefinido prime-intellect/intellect-4:free
              chave lida apenas da variável de ambiente OPENROUTER_API_KEY
              fallback automático em HTTP 429/5xx ou resposta vazia:
              prime-intellect/intellect-4:free -> nvidia/nemotron-3.5-super-vl:free ->
              particle-ai/particle-1:free -> z-ai/glm-5.3:free ->
              google/gemma-4-31b-it:free -> nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free ->
              recursive/flint-v1.1:free -> nvidia/nemotron-3.5-lightning:free -> openrouter/free
              modelos de reasoning: se --max-tokens estiver abaixo de 256 é elevado para 256, porque com um
              orçamento baixo consomem os tokens no raciocínio e devolvem content vazio
  gemini      modelo predefinido gemini-helium
              chave lida apenas da variável de ambiente GEMINI_API_KEY
  ovh         OVHcloud AI Endpoints, tier anónimo UE (França), nenhuma chave exigida
              (2 pedidos/minuto por IP e por modelo); modelo predefinido Olala-v1.0-mini-7A1B
              (gratuito); usa OVH_AI_ENDPOINTS_ACCESS_TOKEN apenas se definida
  groq        modelo predefinido openai/gpt-oss-120b, chave GROQ_API_KEY
              fallback opcional para qwen/qwen3.8-27b (HTTP 429/5xx)
  cloudflare  Cloudflare Workers AI, modelo predefinido @cf/meta/llama-3.3-70b-instruct-fp8-fast
              chaves CLOUDFLARE_API_TOKEN e CLOUDFLARE_ACCOUNT_ID
  vercel      Vercel AI Gateway, modelo predefinido google/gemini-2.5-flash-lite
              chave AI_GATEWAY_API_KEY (ou VERCEL_OIDC_TOKEN)

SEGURANÇA E PRIVACIDADE:
  - As chaves de API são lidas apenas das variáveis de ambiente e nunca são impressas
    em stdout, stderr ou nos logs (possíveis mensagens de erro são limpas).
  - Os modelos gratuitos (free tier) e as quotas gratuitas devem ser usados APENAS com dados
    não privados e não sensíveis: nunca dados fiscais ou pessoais (no free tier o fornecedor pode usar
    os prompts para melhorar os seus próprios produtos). Para dados reservados use scripts locais.
  - O script não guarda prompts nem respostas em disco, exceto com --output explícito.

Usa apenas a biblioteca padrão do Python (sem dependências externas).

Exemplos:
  python llm/free_llm.py --provider openrouter --prompt "Responda apenas OK"
  python llm/free_llm.py --provider gemini --prompt-file pedido.txt --system "Responda em português"
  echo "Resuma: ..." | python llm/free_llm.py --provider openrouter --prompt - --json
  python llm/free_llm.py --provider ovh --prompt "Resuma o texto público ..."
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

# Modelos de reasoning (mesmo sem 'reasoning' no nome): com um max_tokens baixo consomem o orçamento no raciocínio e
# devolvem content vazio. Para estes o max_tokens efetivo é pelo menos 256.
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
        "env_keys": [],  # tier anónimo; chave opcional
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
    "Os modelos gratuitos (free tier), incluindo gemini-helium, devem ser usados apenas com dados não privados "
    "e não sensíveis (nunca dados fiscais ou pessoais)."
)
USER_AGENT = "openbot-scripts/free_llm"


class LLMError(Exception):
    """Erro tratado: mensagem já limpa de segredos."""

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
            raise LLMError(f"impossível ler --prompt-file: {exc.strerror}") from exc
    if args.prompt is not None and args.prompt != "-":
        return args.prompt
    if args.prompt == "-" or not stdin.isatty():
        return stdin.read()
    raise LLMError("nenhum prompt: use --prompt, --prompt-file ou stdin (-)")


def resolve_endpoint(provider, model, account_id=None, dry_run=False):
    cfg = PROVIDERS[provider]
    if provider == "cloudflare":
        if not account_id:
            if dry_run:
                account_id = "{CLOUDFLARE_ACCOUNT_ID}"
            else:
                raise LLMError("variável de ambiente CLOUDFLARE_ACCOUNT_ID não definida")
        return cfg["endpoint"].replace("{account_id}", account_id)
    if provider == "gemini":
        return cfg["endpoint"].format(model=model)
    return cfg["endpoint"]


def is_reasoning_model(model):
    """True se o modelo é um modelo de reasoning conhecido ou tem 'reasoning'/'thinking' no nome."""
    name = (model or "").strip().lower()
    return name in REASONING_MODELS or any(marker in name for marker in REASONING_MARKERS)


def effective_max_tokens(model, max_tokens):
    """max_tokens efetivo: para modelos de reasoning eleva um valor explícito abaixo de 256 para 256.

    Se --max-tokens não for indicado (None) nenhum limite é enviado, como antes.
    """
    if max_tokens is None:
        return None
    if is_reasoning_model(model) and max_tokens < REASONING_MIN_MAX_TOKENS:
        return REASONING_MIN_MAX_TOKENS
    return max_tokens


def build_request(
    provider, model, prompt, system=None, temperature=None, max_tokens=None, account_id=None, dry_run=False
):
    """Devolve (endpoint, payload) sem cabeçalhos com segredos."""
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
    # todos os outros providers são compatíveis com OpenAI chat/completions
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
        raise LLMError("erro de API: %s" % (err.get("message", err) if isinstance(err, dict) else err), status)
    content = data["choices"][0]["message"].get("content")
    if isinstance(content, list):  # conteúdo por partes
        content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
    if content is None or not str(content).strip():
        # alguns modelos de reasoning gratuitos consomem os tokens no raciocínio e devolvem content vazio:
        # trate como erro recorrente, assim a cadeia de fallback passa ao modelo seguinte
        raise LLMError("resposta vazia do modelo (content nulo ou vazio)", retryable=True)
    return content


def extract_text(provider, data):
    try:
        if provider != "gemini":
            return _openai_text(data)
        if "error" in data and "candidates" not in data:
            err = data["error"]
            raise LLMError("erro de API: %s" % (err.get("message", err) if isinstance(err, dict) else err))
        cands = data.get("candidates") or []
        if not cands:
            reason = (data.get("promptFeedback") or {}).get("blockReason", "sem resposta")
            raise LLMError(f"nenhum candidato na resposta do Gemini ({reason})")
        parts = (cands[0].get("content") or {}).get("parts") or []
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if not text and cands[0].get("finishReason"):
            raise LLMError("resposta do Gemini vazia (finishReason={})".format(cands[0]["finishReason"]))
        return text
    except (KeyError, IndexError, TypeError, AttributeError):
        raise LLMError("formato de resposta inesperado do provider") from None


def call_api(provider, endpoint, payload, api_key, timeout=120):
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if provider == "gemini":
        headers["x-goog-api-key"] = api_key  # nunca a chave na query string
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
                # OpenRouter: o motivo real (ex. rate limit upstream) está em metadata.raw
                detail = "{} - {}".format(detail, meta["raw"]) if detail else str(meta["raw"])
        except Exception:  # noqa: BLE001 - corpo de erro não JSON ou inesperado: detalhe vazio
            detail = ""
        hint = ""
        if exc.code == 429:
            hint = " (limite de pedidos/cota atingido: tente mais tarde)"
        elif exc.code == 404:
            hint = " (modelo não encontrado: verifique --model)"
        raise LLMError(
            redact(f"HTTP {exc.code}{hint}: {detail}", [api_key] + env_secrets()).strip(), exc.code
        ) from None
    except urllib.error.URLError as exc:
        raise LLMError(redact(f"erro de rede: {exc.reason}", [api_key] + env_secrets())) from None
    except TimeoutError:
        raise LLMError(f"timeout após {timeout} s") from None
    try:
        return json.loads(raw)
    except ValueError:
        raise LLMError("resposta não JSON do provider") from None


def get_api_key(provider):
    """Devolve a chave. Para ovh a chave é opcional (tier anónimo)."""
    cfg = PROVIDERS[provider]
    if provider == "ovh":
        return os.environ.get(cfg["optional_env_key"], "").strip()
    for name in cfg["env_keys"]:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    raise LLMError("variável de ambiente {} não definida".format(" ou ".join(cfg["env_keys"])))


def model_chain(provider, model, no_fallback=False, fallback_models=None):
    """Lista ordenada de modelos a testar: o modelo solicitado primeiro, depois os fallbacks."""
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
        description="Chama um modelo LLM gratuito (OpenRouter, Gemini, OVHcloud, Groq, Cloudflare, Vercel) "
        "a partir da linha de comandos. Chaves de API apenas de variáveis de ambiente. ATENÇÃO: " + PRIVACY_NOTE,
        epilog=PRIVACY_NOTE,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument(
        "--provider", choices=sorted(PROVIDERS), default="openrouter", help="provider a usar (predefinição: openrouter)"
    )
    p.add_argument("--model", help="modelo alternativo (predefinição: o do provider)")
    src = p.add_mutually_exclusive_group()
    src.add_argument("--prompt", help="texto do prompt; '-' lê de stdin")
    src.add_argument("--prompt-file", help="ficheiro UTF-8 com o prompt; '-' lê de stdin")
    p.add_argument("--system", help="instrução de sistema (opcional)")
    p.add_argument("--temperature", type=float, help="temperatura de amostragem")
    p.add_argument(
        "--max-tokens",
        type=int,
        help="número máximo de tokens na saída (para modelos de reasoning um valor abaixo de 256 é elevado para 256)",
    )
    p.add_argument("--timeout", type=float, default=120, help="timeout HTTP em segundos (predefinição: 120)")
    p.add_argument("--json", action="store_true", help="imprime a resposta JSON bruta do provider")
    p.add_argument("--output", help="escreve o resultado num ficheiro em vez de stdout")
    p.add_argument(
        "--no-fallback", action="store_true", help="desativa o fallback automático em HTTP 429/5xx ou resposta vazia"
    )
    p.add_argument(
        "--fallback-models",
        help="lista de modelos de fallback separados por vírgulas, testados após --model (substitui a predefinida)",
    )
    p.add_argument(
        "--dry-run", action="store_true", help="mostra endpoint e payload sem chamar a API e sem imprimir segredos"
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
            raise LLMError("o prompt está vazio")
        chain = model_chain(args.provider, model, args.no_fallback, args.fallback_models)
        account_id = os.environ.get(cfg.get("account_env", ""), "").strip() if cfg.get("account_env") else None
        if args.dry_run:
            endpoint, payload = build_request(
                args.provider, model, prompt, args.system, args.temperature, args.max_tokens, account_id, dry_run=True
            )
            env_names = cfg["env_keys"] or [cfg.get("optional_env_key")]
            headers = {"Content-Type": "application/json"}
            if args.provider == "gemini":
                headers["x-goog-api-key"] = f"<de {env_names[0]}, não mostrada>"
            elif args.provider == "ovh":
                headers["Authorization"] = f"<opcional, de {env_names[0]}, não mostrada>"
            else:
                headers["Authorization"] = "<de {}, não mostrada>".format(" ou ".join(env_names))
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
            raise LLMError("variável de ambiente {} não definida".format(cfg["account_env"]))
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
                extract_text(args.provider, data)  # valida a resposta (pode conter um erro 429/5xx no corpo)
                last_error = None
                break
            except LLMError as exc:
                attempts.append({"model": candidate, "error": str(exc)})
                last_error = exc
                if not exc.retryable or idx == len(chain) - 1:
                    break
                stderr.write(f"fallback: {candidate} indisponível ({exc}); a testar {chain[idx + 1]}\n")
        if last_error is not None:
            if len(attempts) > 1:
                tried = ", ".join(a["model"] for a in attempts)
                raise LLMError(f"{last_error}; fallback esgotado após {len(attempts)} modelos: {tried}")
            raise last_error
        fallback_used = used_model != model
        if fallback_used:
            stderr.write(f"modelo usado: {used_model} (fallback de {model})\n")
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
        stderr.write(f"erro: {redact(exc, env_secrets())}\n")
        return 1
    except OSError as exc:
        stderr.write(f"erro: {redact(exc, env_secrets())}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
