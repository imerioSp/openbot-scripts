#!/usr/bin/env python3
"""Compresses logs, JSON or text to reduce tokens, using the Headroom library.

Headroom 0.46.0 has no CLI subcommand to compress a file: compression is
available only as the Python function `headroom.compress`. This wrapper finds the
`headroom` executable (`--bin`, PATH, `~/.local/bin`), extracts from its shebang
the Python interpreter of the environment where it is installed, and runs the compression there.
Alternatively `--python` directly indicates an interpreter with the headroom package.

Input: file or stdin. If the input is a JSON list of messages (objects with `role` and
`content`) or an object with a `messages` key, it is compressed as a conversation;
otherwise the text is treated as a single message.

Modes:
- default: deterministic compression, without ML models (`kompress_model=disabled`),
  offline; repetitive logs are reduced keeping errors/warnings and the last lines;
- `--lossless`: Headroom agent mode, densifies without removing content.

Headroom state (CCR store) is written to a temporary folder then removed.

Exit code: 0 ok; 1 Headroom error; 2 invalid arguments, input or installation;
124 timeout.

Examples:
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
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.en.py"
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

# Run with the interpreter of the headroom environment. Reads {"content": ...} from stdin and
# writes the JSON result to stdout after RESULT_MARKER.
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
        description="Compression of logs/JSON/text with Headroom (headroom.compress library).",
        epilog="Exit code: 0 ok, 1 Headroom error, 2 invalid input/installation, 124 timeout.",
    )
    p.add_argument("input", nargs="?", help="file to compress (default: stdin)")
    p.add_argument("--lossless", action="store_true", help="agent mode: densifies without removing content")
    p.add_argument("--model", help="model name used by Headroom to count tokens")
    p.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="text = compressed content only (default); json = content + statistics",
    )
    p.add_argument("--stats", action="store_true", help="with --format text prints the statistics to stderr")
    p.add_argument("--output", "-o", help="output file (default stdout)")
    p.add_argument("--timeout", type=positive_float, default=180, help="timeout in seconds (default 180)")
    p.add_argument("--bin", help="path (or name) of the headroom executable")
    p.add_argument("--python", help="Python interpreter with the headroom package (instead of headroom's own)")
    p.add_argument("--dry-run", action="store_true", help="prints the resolved command without running it")
    return p


def resolve_python(args: argparse.Namespace) -> tuple[str, str | None]:
    if args.python:
        path = Path(args.python).expanduser()
        if path.is_file():
            return str(path), None

        found = shutil.which(args.python)
        if found:
            return found, None
        raise WrapperError(f"interpreter indicated with --python not found: {args.python}")
    binary = resolve_binary(TOOL, args.bin)
    interpreter = python_for_script(binary)
    if not interpreter:
        raise WrapperError(
            "cannot find headroom's Python interpreter; indicate --python PATH",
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
            raise WrapperError("no input: indicate a file or pass the text via stdin")
        if not args.dry_run and not text.strip():
            raise WrapperError("empty input")
        interpreter, _binary = resolve_python(args)
        cmd = [interpreter, "-c", CHILD_CODE]
        if args.dry_run:
            shown = [interpreter, "-c", "<code that calls headroom.compress>"]
            print_dry_run(
                shown,
                notes=[
                    "HEADROOM_WORKSPACE_DIR=<temporary folder>, HEADROOM_STATELESS=1",
                    "mode: " + ("lossless (agent)" if args.lossless else "deterministic (kompress disabled)"),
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
            return fail(PROG, f"Headroom: {detail}", code)
        line = proc.stdout.split(RESULT_MARKER, 1)[1].strip().splitlines()[0]
        try:
            result = json.loads(line)
        except ValueError as exc:
            return fail(PROG, f"unreadable Headroom result: {exc}", EXIT_TOOL_ERROR)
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
                    f"headroom: tokens {before} -> {after} (saved {stats['saved_percent']}%), mode {stats['mode']}",
                    file=sys.stderr,
                )
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"I/O error: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
