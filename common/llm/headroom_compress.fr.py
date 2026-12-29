#!/usr/bin/env python3
"""Compresse les logs, JSON ou texte pour réduire les tokens, avec la bibliothèque Headroom.

Headroom 0.46.0 n'a pas de sous-commande CLI pour compresser un fichier : la compression est
disponible uniquement comme fonction Python `headroom.compress`. Ce wrapper trouve
l'exécutable `headroom` (`--bin`, PATH, `~/.local/bin`), extrait de son shebang
l'interpréteur Python de l'environnement où il est installé, et y exécute la compression.
Alternativement, `--python` indique directement un interpréteur avec le paquet headroom.

Entrée : fichier ou stdin. Si l'entrée est une liste JSON de messages (objets avec `role` et
`content`) ou un objet avec la clé `messages`, elle est compressée comme une conversation ;
sinon le texte est traité comme un seul message.

Modes :
- défaut : compression déterministe, sans modèles ML (`kompress_model=disabled`),
  hors ligne ; les logs répétitifs sont réduits en gardant les erreurs/avertissements et les dernières lignes ;
- `--lossless` : mode agent de Headroom, densifie sans supprimer le contenu.

L'état de Headroom (CCR store) est écrit dans un dossier temporaire puis supprimé.

Exit code : 0 ok ; 1 erreur Headroom; 2 arguments, entrée ou installation non valides ;
124 timeout.

Exemples :
  python3 llm/headroom_compress.py esecuzione.log
  cat dati.json | python3 llm/headroom_compress.py --format json
  python3 llm/headroom_compress.py log.txt --lossless --output log.compresso.txt
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.fr.py"
)
assert _cli_wrap_spec is not None
cli_wrap = importlib.util.module_from_spec(_cli_wrap_spec)
sys.modules["cli_wrap"] = cli_wrap
assert _cli_wrap_spec is not None
assert _cli_wrap_spec.loader is not None
_cli_wrap_spec.loader.exec_module(cli_wrap)
from cli_wrap import (
    EXIT_TOOL_ERROR,
    EXIT_USAGE,
    WrapperError,
    child_env,
    configure_stdio,
    emit,
    fail,
    parse_json_output,
    positive_float,
    print_dry_run,
    python_for_script,
    read_stdin_text,
    require_file,
    resolve_binary,
    run_tool,
    stdin_has_data,
    tail_lines,
    temp_dir,
)

PROG = "headroom_compress.py"
TOOL = "headroom"
RESULT_MARKER = "@@HEADROOM_RESULT@@"

# Exécuté avec l'interpréteur de l'environnement headroom. Lit {"content": ...} depuis stdin et
# écrit le résultat JSON sur stdout après RESULT_MARKER.
CHILD_CODE = r"""
import json, sys
payload = json.load(sys.stdin)
try:
    import headroom
except Exception as exc:
    print(json.dumps({"error": "import headroom fallito: %s" % exc}))
    sys.exit(3)
messages = payload["messages"]
kwargs = dict(compress_user_messages=True, compress_system_messages=True, protect_recent=0)
if payload.get("lossless"):
    kwargs["mode"] = "agent"
else:
    kwargs["kompress_model"] = "disabled"
if payload.get("model"):
    kwargs["model"] = payload["model"]
try:
    result = headroom.compress(messages, **kwargs)
except Exception as exc:
    print(json.dumps({"error": "compressione fallita: %s: %s" % (type(exc).__name__, exc)}))
    sys.exit(4)
out = {
    "messages": result.messages,
    "tokens_before": result.tokens_before,
    "tokens_after": result.tokens_after,
    "tokens_saved": result.tokens_saved,
    "compression_ratio": result.compression_ratio,
    "transforms_applied": list(result.transforms_applied or []),
    "lossless": getattr(result, "lossless", None),
    "version": getattr(headroom, "__version__", None),
}
sys.stdout.write("\n" + payload["marker"] + json.dumps(out, ensure_ascii=False) + "\n")
"""


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Compression de logs/JSON/texte avec Headroom (bibliothèque headroom.compress).",
        epilog="Exit code : 0 ok, 1 erreur Headroom, 2 entrée/installation non valides, 124 timeout.",
    )
    p.add_argument("input", nargs="?", help="fichier à compresser (défaut : stdin)")
    p.add_argument("--lossless", action="store_true", help="mode agent : densifie sans supprimer le contenu")
    p.add_argument("--model", help="nom du modèle utilisé par Headroom pour compter les tokens")
    p.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="text = contenu compressé seul (défaut) ; json = contenu + statistiques",
    )
    p.add_argument("--stats", action="store_true", help="avec --format text affiche les statistiques sur stderr")
    p.add_argument("--output", "-o", help="fichier de sortie (défaut stdout)")
    p.add_argument("--timeout", type=positive_float, default=180, help="timeout en secondes (défaut 180)")
    p.add_argument("--bin", help="chemin (ou nom) de l'exécutable headroom")
    p.add_argument("--python", help="interpréteur Python avec le paquet headroom (au lieu de celui de headroom)")
    p.add_argument("--dry-run", action="store_true", help="affiche la commande résolue sans l'exécuter")
    return p


def resolve_python(args: argparse.Namespace) -> tuple[str, str | None]:
    if args.python:
        path = Path(args.python).expanduser()
        if path.is_file():
            return str(path), None

        found = shutil.which(args.python)
        if found:
            return found, None
        raise WrapperError(f"interpréteur indiqué avec --python introuvable : {args.python}")
    binary = resolve_binary(TOOL, args.bin)
    interpreter = python_for_script(binary)
    if not interpreter:
        raise WrapperError(
            "impossible de trouver l'interpréteur Python de headroom ; indiquez --python CHEMIN",
        )
    return interpreter, binary


def to_messages(text: str) -> tuple[list[dict[str, Any]], bool]:
    stripped = text.strip()
    if stripped[:1] in "[{":
        try:
            data = json.loads(stripped)
        except ValueError:
            data = None
        if isinstance(data, dict) and isinstance(data.get("messages"), list):
            data = data["messages"]
        if isinstance(data, list) and data and all(isinstance(m, dict) and "role" in m for m in data):
            return data, True
    return [{"role": "user", "content": text}], False


def content_to_text(content: Any) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and isinstance(block.get("text"), str):
                parts.append(block["text"])
            else:
                parts.append(json.dumps(block, ensure_ascii=False))
        return "\n".join(parts)
    return json.dumps(content, ensure_ascii=False)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        if args.input and args.input != "-":
            path = require_file(args.input)
            text = path.read_bytes().decode("utf-8", errors="replace") if not args.dry_run else ""
        elif args.dry_run:
            text = ""
        elif args.input == "-" or stdin_has_data():
            text = read_stdin_text()
        else:
            raise WrapperError("aucune entrée : indiquez un fichier ou passez le texte via stdin")
        if not args.dry_run and not text.strip():
            raise WrapperError("entrée vide")
        interpreter, _binary = resolve_python(args)
        cmd = [interpreter, "-c", CHILD_CODE]
        if args.dry_run:
            shown = [interpreter, "-c", "<code qui appelle headroom.compress>"]
            print_dry_run(
                shown,
                notes=[
                    "HEADROOM_WORKSPACE_DIR=<dossier temporaire>, HEADROOM_STATELESS=1",
                    "mode : " + ("lossless (agent)" if args.lossless else "déterministe (kompress désactivé)"),
                ],
            )
            return 0
        messages, is_conversation = to_messages(text)
        payload = json.dumps(
            {"messages": messages, "lossless": args.lossless, "model": args.model, "marker": RESULT_MARKER},
            ensure_ascii=False,
        )
        with temp_dir("headroom-") as tmp:
            env = child_env(
                {
                    "HEADROOM_WORKSPACE_DIR": str(tmp),
                    "HEADROOM_CONFIG_DIR": str(tmp / "config"),
                    "HEADROOM_STATELESS": "1",
                    "HF_HUB_DISABLE_TELEMETRY": "1",
                }
            )
            proc = run_tool(cmd, timeout=args.timeout, input_text=payload, env=env)
        if RESULT_MARKER not in proc.stdout:
            detail = ""
            try:
                parsed = parse_json_output(proc.stdout)
                if isinstance(parsed, dict) and parsed.get("error"):
                    detail = str(parsed["error"])
            except ValueError:
                pass
            detail = detail or tail_lines(proc.stderr) or f"code {proc.returncode}"
            code = EXIT_USAGE if "import headroom fallito" in detail else EXIT_TOOL_ERROR
            return fail(PROG, f"Headroom : {detail}", code)
        line = proc.stdout.split(RESULT_MARKER, 1)[1].strip().splitlines()[0]
        try:
            result = json.loads(line)
        except ValueError as exc:
            return fail(PROG, f"résultat Headroom illisible : {exc}", EXIT_TOOL_ERROR)
        out_messages = result.get("messages") or []
        before = result.get("tokens_before") or 0
        after = result.get("tokens_after") or 0
        stats = {
            "tool": TOOL,
            "version": result.get("version"),
            "mode": "lossless" if args.lossless else "deterministic",
            "tokens_before": before,
            "tokens_after": after,
            "tokens_saved": result.get("tokens_saved"),
            "saved_percent": round(100 * (before - after) / before, 1) if before else 0.0,
            "transforms_applied": result.get("transforms_applied"),
        }
        if is_conversation:
            content: Any = out_messages
            body = json.dumps(out_messages, ensure_ascii=False, indent=2)
        else:
            content = content_to_text(out_messages[0].get("content")) if out_messages else ""
            body = content
        if args.format == "json":
            emit(json.dumps({**stats, "content": content}, ensure_ascii=False, indent=2), args.output)
        else:
            emit(body, args.output)
            if args.stats:
                print(
                    f"headroom : tokens {before} -> {after} (économie {stats['saved_percent']}%), mode {stats['mode']}",
                    file=sys.stderr,
                )
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erreur d'E/S : {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
