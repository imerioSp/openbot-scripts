#!/usr/bin/env python3
"""Extrae el texto principal de una página con la herramienta externa `trafilatura`.

Fuentes: `--url` (descargado por trafilatura), `--input FILE` (HTML local) u HTML desde
stdin. Trafilatura no tiene una opción para un archivo HTML: el archivo se pasa por stdin.
Salida: texto (predeterminado), markdown, json (con metadatos) u html/xml.

Código de salida: 0 ok; 1 error de la herramienta, descarga fallida o sin contenido extraído;
2 argumentos, entrada o binario no válidos; 124 timeout.

Ejemplos:
  python3 docs/trafilatura_extract.py --url https://example.com/articulo --format markdown
  cat pagina.html | python3 docs/trafilatura_extract.py
  python3 docs/trafilatura_extract.py --input pagina.html --format json --output texto.json
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.es.py"
)
assert _cli_wrap_spec is not None
cli_wrap = importlib.util.module_from_spec(_cli_wrap_spec)
sys.modules["cli_wrap"] = cli_wrap
assert _cli_wrap_spec is not None
assert _cli_wrap_spec.loader is not None
_cli_wrap_spec.loader.exec_module(cli_wrap)
from cli_wrap import (
    EXIT_TOOL_ERROR,
    WrapperError,
    child_env,
    configure_stdio,
    emit,
    fail,
    positive_float,
    print_dry_run,
    require_file,
    resolve_binary,
    run_tool,
    stdin_has_data,
    tail_lines,
    validate_url,
)

PROG = "trafilatura_extract.py"
TOOL = "trafilatura"
FORMATS = {"text": "txt", "markdown": "markdown", "json": "json", "html": "html", "xml": "xml"}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Extracción del texto principal (desde URL, archivo HTML o stdin) con trafilatura.",
        epilog="Código de salida: 0 ok, 1 error de la herramienta o sin contenido, 2 entrada/binario no válidos, 124 timeout.",
    )
    source = p.add_mutually_exclusive_group()
    source.add_argument("--url", "-u", help="URL de la página a descargar y extraer")
    source.add_argument("--input", "-i", help="archivo HTML local (u HTML desde stdin si se omite)")
    p.add_argument("--format", choices=list(FORMATS), default="text", help="formato de salida (predeterminado text)")
    p.add_argument("--metadata", action="store_true", help="incluir los metadatos (título, autor, fecha...)")
    p.add_argument("--precision", action="store_true", help="preferir precisión (menos ruido)")
    p.add_argument("--recall", action="store_true", help="preferir recall (más texto)")
    p.add_argument("--links", action="store_true", help="conservar los enlaces")
    p.add_argument("--no-tables", action="store_true", help="excluir las tablas")
    p.add_argument("--no-comments", action="store_true", help="excluir los comentarios")
    p.add_argument("--target-language", help="idioma de destino (código ISO 639-1, p. ej. es)")
    p.add_argument("--output", "-o", help="archivo de salida (predeterminado stdout)")
    p.add_argument("--timeout", type=positive_float, default=60, help="timeout en segundos (predeterminado 60)")
    p.add_argument("--bin", help="ruta (o nombre) del ejecutable trafilatura")
    p.add_argument("--dry-run", action="store_true", help="imprime el comando resuelto sin ejecutarlo")
    return p


def build_command(binary: str, args: argparse.Namespace) -> list[str]:
    cmd = [binary, "--output-format", FORMATS[args.format]]
    if args.url:
        cmd += ["--URL", args.url]
    if args.metadata or args.format == "json":
        cmd.append("--with-metadata")
    if args.precision:
        cmd.append("--precision")
    if args.recall:
        cmd.append("--recall")
    if args.links:
        cmd.append("--links")
    if args.no_tables:
        cmd.append("--no-tables")
    if args.no_comments:
        cmd.append("--no-comments")
    if args.target_language:
        cmd += ["--target-language", args.target_language]
    return cmd


def clean_stderr(stderr: str) -> str:
    skip = ("DependencyWarning", "warnings.warn(", "PySocks")
    return "\n".join(line for line in stderr.splitlines() if not any(s in line for s in skip))


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        if args.precision and args.recall:
            raise WrapperError("--precision y --recall son mutuamente excluyentes")
        html: str | None = None
        if args.url:
            args.url = validate_url(args.url)
        elif args.input:
            path = require_file(args.input, "archivo HTML")
            html = path.read_bytes().decode("utf-8", errors="replace")
        elif stdin_has_data():
            if not args.dry_run:
                from cli_wrap import read_stdin_text

                html = read_stdin_text()
        else:
            raise WrapperError("sin entrada: usa --url, --input FILE u HTML desde stdin")
        if html is not None and not html.strip():
            raise WrapperError("entrada HTML vacía")
        binary = resolve_binary(TOOL, args.bin)
        cmd = build_command(binary, args)
        if args.dry_run:
            source = "--url" if args.url else ("archivo en stdin" if args.input else "stdin")
            print_dry_run(cmd, notes=[f"entrada: {source}"])
            return 0
        proc = run_tool(cmd, timeout=args.timeout, input_text=None if args.url else (html or ""), env=child_env())
        stderr = clean_stderr(proc.stderr)
        if proc.returncode != 0:
            detail = tail_lines(stderr) or tail_lines(proc.stdout)
            return fail(PROG, f"trafilatura salió con código {proc.returncode}\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        if not proc.stdout.strip():
            detail = tail_lines(stderr)
            return fail(PROG, f"no se extrajo contenido\n{detail}".rstrip(), EXIT_TOOL_ERROR)
        emit(proc.stdout.rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"error de E/S: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
