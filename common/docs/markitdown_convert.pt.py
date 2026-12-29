#!/usr/bin/env python3
"""Converte documentos (PDF, DOCX, PPTX, XLSX, HTML, CSV, ...) em Markdown com `markitdown`.

Fontes: um ou mais arquivos locais, ou stdin (`-` ou nenhum arquivo). Com vários arquivos,
cada seção é precedida por um cabeçalho com o nome do arquivo. A conversão é local: as
opções cloud do markitdown (Document Intelligence, Content Understanding) não são usadas.

Código de saída: 0 ok; 1 erro de conversão; 2 argumentos, entrada ou binário inválidos;
124 timeout.

Exemplos:
  python3 docs/markitdown_convert.py documento.pdf --output documento.md
  python3 docs/markitdown_convert.py tabela.csv dados.xlsx
  cat pagina.html | python3 docs/markitdown_convert.py - --extension .html
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib.util

_cli_wrap_spec = importlib.util.spec_from_file_location(
    "cli_wrap", str(Path(__file__).resolve().parents[1]) + "/cli_wrap.pt.py"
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
    read_stdin_text,
    require_file,
    resolve_binary,
    run_tool,
    stdin_has_data,
    tail_lines,
)

PROG = "markitdown_convert.py"
TOOL = "markitdown"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog=PROG,
        description="Conversão local de documentos em Markdown com markitdown.",
        epilog="Código de saída: 0 ok, 1 erro de conversão, 2 entrada/binário inválidos, 124 timeout.",
    )
    p.add_argument("inputs", nargs="*", metavar="FILE", help="arquivos a converter; '-' ou nenhum = stdin")
    p.add_argument("--extension", "-x", help="extensão sugerida para stdin (ex. .pdf, .html)")
    p.add_argument("--mime-type", "-m", help="tipo MIME sugerido para stdin")
    p.add_argument("--charset", "-c", help="charset sugerido (ex. utf-8)")
    p.add_argument("--keep-data-uris", action="store_true", help="manter os data URI (imagens base64)")
    p.add_argument("--plugins", action="store_true", help="ativar plugins de terceiros instalados")
    p.add_argument("--format", choices=["markdown"], default="markdown", help="formato de saída (apenas markdown)")
    p.add_argument("--output", "-o", help="arquivo Markdown de saída (padrão stdout)")
    p.add_argument("--timeout", type=positive_float, default=120, help="timeout por arquivo em segundos (padrão 120)")
    p.add_argument("--bin", help="caminho (ou nome) do executável markitdown")
    p.add_argument("--dry-run", action="store_true", help="imprimir o comando resolvido sem executá-lo")
    return p


def build_command(binary: str, args: argparse.Namespace, source: str | None) -> list[str]:
    cmd = [binary]
    if source is not None:
        cmd.append(source)
    else:
        if args.extension:
            ext = args.extension if args.extension.startswith(".") else f".{args.extension}"
            cmd += ["--extension", ext]
        if args.mime_type:
            cmd += ["--mime-type", args.mime_type]
    if args.charset:
        cmd += ["--charset", args.charset]
    if args.keep_data_uris:
        cmd.append("--keep-data-uris")
    if args.plugins:
        cmd.append("--use-plugins")
    return cmd


def convert(binary: str, cmd: list[str], stdin_text: str | None, timeout: float, label: str) -> str:
    proc = run_tool(cmd, timeout=timeout, input_text=stdin_text, env=child_env())
    if proc.returncode != 0:
        detail = tail_lines(proc.stderr, limit=4) or tail_lines(proc.stdout)
        raise WrapperError(f"markitdown saiu com código {proc.returncode} em {label}\n{detail}".rstrip(), 1)
    return proc.stdout


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = build_parser().parse_args(argv)
    try:
        inputs = list(args.inputs)
        if inputs.count("-") > 1:
            raise WrapperError("stdin ('-') pode aparecer apenas uma vez")
        use_stdin = not inputs or inputs == ["-"] or "-" in inputs
        files = [i for i in inputs if i != "-"]
        if use_stdin and not inputs and not args.dry_run and not stdin_has_data():
            raise WrapperError("nenhuma entrada: indique um ou mais arquivos ou passe o documento via stdin")
        paths = [require_file(f).resolve() for f in files]
        binary = resolve_binary(TOOL, args.bin, extra_dirs=[Path(sys.executable).resolve().parent])
        if args.dry_run:
            sources: list[str | None] = [str(p) for p in paths] or [None]
            if "-" in inputs and paths:
                sources.append(None)
            for source in sources:
                print_dry_run(build_command(binary, args, source))
            return 0
        stdin_text = read_stdin_text() if use_stdin else None
        parts: list[str] = []
        multi = len(paths) + (1 if use_stdin else 0) > 1
        for path in paths:
            text = convert(binary, build_command(binary, args, str(path)), None, args.timeout, path.name)
            parts.append(f"# {path.name}\n\n{text.strip()}\n" if multi else text.strip() + "\n")
        if use_stdin:
            text = convert(binary, build_command(binary, args, None), stdin_text or "", args.timeout, "stdin")
            parts.append(f"# stdin\n\n{text.strip()}\n" if multi else text.strip() + "\n")
        emit("\n".join(parts).rstrip("\n"), args.output)
        return 0
    except WrapperError as exc:
        return fail(PROG, str(exc), exc.code)
    except OSError as exc:
        return fail(PROG, f"erro de E/S: {exc.strerror or exc}", EXIT_TOOL_ERROR)


if __name__ == "__main__":
    sys.exit(main())
