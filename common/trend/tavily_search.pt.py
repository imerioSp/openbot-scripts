#!/usr/bin/env python3
"""Pesquisas web e extração de texto com a Tavily API (apenas biblioteca padrão).

Modos (--mode):
  search   Tavily Search API  (POST https://api.tavily.com/search)  --query "..."
  extract  Tavily Extract API (POST https://api.tavily.com/extract) --urls URL [URL ...]

SEGURANÇA:
  - A chave é lida apenas da variável de ambiente TAVILY_API_KEY e nunca é
    impressa em stdout, stderr ou nos logs (os erros são limpos).
  - Envia à Tavily apenas consultas e URLs públicas: nada de dados pessoais, fiscais ou reservados.
  - --dry-run mostra endpoint e payload sem chamar a API e sem precisar da chave.

Exemplos:
  python3 trend/tavily_search.py --mode search --query "free tier LLM dicembre" --topic news --max-results 5
  python3 trend/tavily_search.py --mode search --query "promo banche" --depth advanced --json --output ris.json
  python3 trend/tavily_search.py --mode extract --urls https://example.com/regolamento --depth advanced
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINTS = {
    "search": "https://api.tavily.com/search",
    "extract": "https://api.tavily.com/extract",
}
ENV_KEY = "TAVILY_API_KEY"
USER_AGENT = "openbot-scripts/tavily_search"


class TavilyError(Exception):
    """Erro tratado: mensagem já limpa da chave."""


class ConfigError(TavilyError):
    """Erro de uso/configuração (exit 2)."""


def redact(text, secret):
    text = str(text)
    return text.replace(secret, "[REDACTED]") if secret else text


def build_payload(args):
    if args.mode == "search":
        if not args.query or not args.query.strip():
            raise ConfigError("--query é obrigatório no modo search")
        if args.max_results is not None and not 0 <= args.max_results <= 20:
            raise ConfigError("--max-results deve estar entre 0 e 20")
        payload = {
            "query": args.query.strip(),
            "search_depth": args.depth,
            "topic": args.topic,
            "max_results": 5 if args.max_results is None else args.max_results,
        }
        if args.include_answer:
            payload["include_answer"] = True
        return payload
    urls = []
    for item in args.urls or []:
        urls.extend(u.strip() for u in item.split(",") if u.strip())
    if not urls:
        raise ConfigError("--urls é obrigatório no modo extract")
    if len(urls) > 20:
        raise ConfigError("--urls aceita no máximo 20 URLs por solicitação")
    bad = [u for u in urls if not u.startswith(("http://", "https://"))]
    if bad:
        raise ConfigError("URLs inválidas (requer http:// ou https://): " + ", ".join(bad))
    return {"urls": urls, "extract_depth": args.depth}


def call_api(endpoint, payload, api_key, timeout=60):
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + api_key,
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            parsed = json.loads(exc.read().decode("utf-8", "replace")[:2000])
            if isinstance(parsed, dict):
                d = parsed.get("detail", parsed.get("error", ""))
                detail = d.get("error", "") if isinstance(d, dict) else str(d)
        except Exception:  # noqa: BLE001 - corpo do erro não JSON
            detail = ""
        hints = {
            401: " (chave Tavily ausente ou inválida)",
            429: " (limite de solicitações atingido)",
            432: " (limite do plano Tavily atingido)",
            433: " (limite pay-as-you-go da Tavily atingido)",
        }
        raise TavilyError(redact(f"HTTP {exc.code}{hints.get(exc.code, '')}: {detail}".strip(), api_key)) from None
    except urllib.error.URLError as exc:
        raise TavilyError(redact(f"erro de rede: {exc.reason}", api_key)) from None
    except TimeoutError:
        raise TavilyError(f"timeout após {timeout} s") from None
    try:
        return json.loads(raw)
    except ValueError:
        raise TavilyError("resposta não JSON da Tavily") from None


def format_text(mode, data):
    lines = []
    if mode == "search":
        if data.get("answer"):
            lines.append("Resposta: " + str(data["answer"]).strip())
            lines.append("")
        for i, r in enumerate(data.get("results") or [], 1):
            lines.append(f"{i}. {str(r.get('title', '')).strip()}")
            lines.append(f"   {r.get('url', '')}")
            content = " ".join(str(r.get("content", "")).split())
            if content:
                lines.append(f"   {content}")
    else:
        for r in data.get("results") or []:
            lines.append(f"# {r.get('url', '')}")
            lines.append(str(r.get("raw_content", "")).strip())
            lines.append("")
        for r in data.get("failed_results") or []:
            lines.append(f"FALHOU {r.get('url', '')}: {r.get('error', '')}")
    return "\n".join(lines).rstrip() + "\n"


def build_parser():
    p = argparse.ArgumentParser(
        prog="tavily_search.py",
        description="Pesquisa web (Tavily Search) ou extração de texto de URLs (Tavily Extract). "
        "Chave apenas de TAVILY_API_KEY. Envia apenas consultas e URLs públicas.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("--mode", choices=["search", "extract"], default="search", help="modo (default: search)")
    p.add_argument("--query", help="consulta de pesquisa (modo search)")
    p.add_argument("--urls", nargs="+", help="uma ou mais URLs (modo extract), também separadas por vírgulas")
    p.add_argument("--depth", choices=["basic", "advanced"], default="basic", help="profundidade (default: basic)")
    p.add_argument("--max-results", type=int, help="número máximo de resultados de search, 0-20 (default: 5)")
    p.add_argument(
        "--topic", choices=["general", "news"], default="general", help="categoria de search (default: general)"
    )
    p.add_argument("--include-answer", action="store_true", help="incluir a resposta sintética da Tavily (search)")
    p.add_argument("--timeout", type=float, default=60, help="timeout HTTP em segundos (default: 60)")
    p.add_argument("--json", action="store_true", help="imprimir a resposta JSON bruta")
    p.add_argument("--output", help="escrever o resultado num arquivo em vez de stdout")
    p.add_argument("--dry-run", action="store_true", help="mostrar endpoint e payload sem chamar a API")
    return p


def main(argv=None, stdout=None, stderr=None):
    stdout = stdout or sys.stdout
    stderr = stderr or sys.stderr
    args = build_parser().parse_args(argv)
    secret = os.environ.get(ENV_KEY, "").strip()
    try:
        payload = build_payload(args)
        endpoint = ENDPOINTS[args.mode]
        if args.dry_run:
            preview = {
                "mode": args.mode,
                "method": "POST",
                "endpoint": endpoint,
                "headers": {
                    "Content-Type": "application/json",
                    "Authorization": f"<Bearer de {ENV_KEY}, não mostrado>",
                },
                "api_key_env": ENV_KEY,
                "api_key_present": bool(secret),
                "payload": payload,
            }
            stdout.write(json.dumps(preview, ensure_ascii=False, indent=2) + "\n")
            return 0
        if not secret:
            raise ConfigError(f"variável de ambiente {ENV_KEY} não definida")
        data = call_api(endpoint, payload, secret, args.timeout)
        result = json.dumps(data, ensure_ascii=False, indent=2) + "\n" if args.json else format_text(args.mode, data)
        result = redact(result, secret)
        if args.output:
            parent = os.path.dirname(os.path.abspath(args.output))
            os.makedirs(parent, exist_ok=True)
            with open(args.output, "w", encoding="utf-8") as fh:
                fh.write(result)
        else:
            stdout.write(result)
        return 0
    except ConfigError as exc:
        stderr.write(f"erro: {redact(exc, secret)}\n")
        return 2

    except TavilyError as exc:
        stderr.write(f"erro: {redact(exc, secret)}\n")
        return 1
    except OSError as exc:
        stderr.write(f"erro: {redact(exc, secret)}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
