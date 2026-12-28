"""Utilitários partilhados pelos wrappers CLI de ferramentas externas (seo/, qa/, docs/, llm/).

Apenas biblioteca padrão. Os scripts nas subpastas importam este módulo adicionando a raiz
do repo ao ``sys.path``, tal como com ``openbot_io``.

Convenções comuns dos wrappers:
- resolução do binário: ``--bin`` > ``PATH`` (``shutil.which``) > ``~/.local/bin`` > pastas conhecidas;
- códigos de saída: 0 ok, 1 erro da ferramenta ou resultado inválido, 2 argumentos/entrada/binário
  inválidos, 124 timeout (como o comando ``timeout``);
- ``--dry-run`` imprime o comando resolvido sem o executar;
- os processos filhos correm numa nova sessão, assim o timeout também fecha os processos
  filhos (por exemplo Chrome iniciado pelo Lighthouse ou pelo axe);
- saída UTF-8 segura, ficheiros temporários sempre removidos.
"""

from __future__ import annotations

import contextlib
import json
import math
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
from collections.abc import Iterator, Mapping, Sequence
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

EXIT_OK = 0
EXIT_TOOL_ERROR = 1
EXIT_USAGE = 2
EXIT_TIMEOUT = 124

_ENV_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


class WrapperError(Exception):
    """Erro tratado pelo wrapper, com código de saída associado."""

    def __init__(self, message: str, code: int = EXIT_USAGE) -> None:
        super().__init__(message)
        self.code = code


def configure_stdio() -> None:
    """Torna stdout/stderr tolerantes a caracteres não representáveis (UTF-8 seguro)."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            with contextlib.suppress(Exception):
                reconfigure(encoding="utf-8", errors="replace")


def fail(prog: str, message: str, code: int = EXIT_USAGE) -> int:
    """Imprime um erro claro em stderr e devolve o código de saída."""
    print(f"{prog}: erro: {message}", file=sys.stderr)
    return code


def _arg_error(message: str) -> Exception:
    import argparse

    return argparse.ArgumentTypeError(message)


def positive_float(value: str) -> float:
    try:
        number = float(value)
    except ValueError as exc:
        raise _arg_error(f"valor numérico inválido: {value!r}") from exc
    if not math.isfinite(number) or number <= 0:
        raise _arg_error(f"é preciso um número positivo e finito, recebido {value!r}")
    return number


def positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise _arg_error(f"inteiro inválido: {value!r}") from exc
    if number <= 0:
        raise _arg_error(f"é preciso um inteiro positivo, recebido {value!r}")
    return number


def non_negative_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise _arg_error(f"inteiro inválido: {value!r}") from exc
    if number < 0:
        raise _arg_error(f"é preciso um inteiro >= 0, recebido {value!r}")
    return number


def _is_executable(path: Path) -> bool:
    return path.is_file() and os.access(path, os.X_OK)


def resolve_binary(
    name: str,
    override: str | None = None,
    *,
    env_var: str | None = None,
    extra_dirs: Sequence[Path] = (),
) -> str:
    """Encontra o executável de uma ferramenta externa.

    Ordem: ``override`` (``--bin``: caminho ou nome no PATH), a variável de ambiente
    ``env_var``, ``PATH``, ``~/.local/bin``, e depois ``extra_dirs``. Lança ``WrapperError``
    (exit 2) com uma mensagem clara se não o encontrar.
    """
    candidates: list[tuple[str, str]] = []
    if override:
        candidates.append(("--bin", override))
    elif env_var and os.environ.get(env_var):
        candidates.append((env_var, os.environ[env_var]))
    for source, value in candidates:
        expanded = Path(value).expanduser()
        if _is_executable(expanded):
            return str(expanded.resolve())
        found = shutil.which(value)
        if found:
            return found
        raise WrapperError(f"executável indicado com {source} não encontrado ou não executável: {value}")

    found = shutil.which(name)
    if found:
        return found
    search = [Path.home() / ".local" / "bin", *extra_dirs]
    suffixes = [""]
    if os.name == "nt":
        suffixes += [".exe", ".cmd", ".bat"]
    for directory in search:
        for suffix in suffixes:
            candidate = directory / f"{name}{suffix}"
            if _is_executable(candidate):
                return str(candidate)
    hint = ", --bin CAMINHO" + (f" ou {env_var}" if env_var else "")
    raise WrapperError(f"ferramenta '{name}' não encontrada no PATH nem em ~/.local/bin (use{hint})")


def python_for_script(binary: str) -> str | None:
    """Devolve o interpretador Python indicado no shebang de ``binary`` (ou ao lado dele).

    Útil para ferramentas instaladas com ``uv tool``: o ambiente delas contém o pacote Python.
    """
    resolved = Path(binary).resolve()
    try:
        with resolved.open("rb") as fh:
            first = fh.readline(512).decode("utf-8", errors="replace").strip()
    except OSError:
        return None
    if first.startswith("#!"):
        parts = first[2:].strip().split()
        if parts:
            interpreter = parts[0]
            if Path(interpreter).name == "env" and len(parts) > 1:
                interpreter = shutil.which(parts[1]) or ""
            if interpreter and "python" in Path(interpreter).name.lower() and Path(interpreter).exists():
                return interpreter
    for sibling in ("python", "python3", "python.exe"):
        candidate = resolved.parent / sibling
        if candidate.exists():
            return str(candidate)
    return None


def validate_url(url: str, *, allow_file: bool = False) -> str:
    """Verifica se ``url`` é uma URL absoluta http/https (ou file:// se permitido)."""
    value = (url or "").strip()
    if not value:
        raise WrapperError("URL em falta")
    if any(ch.isspace() for ch in value):
        raise WrapperError(f"URL inválida (contém espaços): {value!r}")
    parts = urlsplit(value)
    schemes = {"http", "https"} | ({"file"} if allow_file else set())
    if parts.scheme.lower() not in schemes:
        raise WrapperError(f"URL inválida (é preciso http:// ou https://): {value!r}")
    if parts.scheme.lower() != "file" and not parts.hostname:
        raise WrapperError(f"URL inválida (host em falta): {value!r}")
    return value


def require_file(path: str, label: str = "ficheiro de entrada") -> Path:
    p = Path(path).expanduser()
    if not p.is_file():
        raise WrapperError(f"{label} não encontrado: {path}")
    return p


def read_stdin_text() -> str:
    buffer = getattr(sys.stdin, "buffer", None)
    if buffer is not None:
        return buffer.read().decode("utf-8", errors="replace")
    return sys.stdin.read()


def stdin_has_data() -> bool:
    try:
        return not sys.stdin.isatty()
    except (AttributeError, ValueError):
        return False


def format_command(cmd: Sequence[str]) -> str:
    if os.name == "nt":
        return subprocess.list2cmdline(list(cmd))
    return shlex.join(cmd)


def print_dry_run(cmd: Sequence[str], *, cwd: str | None = None, notes: Sequence[str] = ()) -> None:
    print(f"dry-run: {format_command(cmd)}")
    if cwd:
        print(f"dry-run: pasta de trabalho: {cwd}")
    for note in notes:
        print(f"dry-run: {note}")


def _kill_tree(proc: subprocess.Popen[bytes]) -> None:
    with contextlib.suppress(Exception):
        if os.name == "nt":
            proc.kill()
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    with contextlib.suppress(Exception):
        proc.kill()
    with contextlib.suppress(Exception):
        proc.communicate(timeout=10)


def run_tool(
    cmd: Sequence[str],
    *,
    timeout: float,
    input_text: str | None = None,
    cwd: str | os.PathLike[str] | None = None,
    env: Mapping[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    """Executa ``cmd`` com timeout; stdout/stderr decodificados em UTF-8 (erros substituídos)."""
    popen_kwargs: dict[str, Any] = {}
    if os.name == "nt":
        popen_kwargs["creationflags"] = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
    else:
        popen_kwargs["start_new_session"] = True
    try:
        proc = subprocess.Popen(
            list(cmd),
            stdin=subprocess.PIPE if input_text is not None else subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=str(cwd) if cwd else None,
            env=dict(env) if env is not None else None,
            **popen_kwargs,
        )
    except FileNotFoundError as exc:
        raise WrapperError(f"executável não encontrado: {cmd[0]}") from exc
    except PermissionError as exc:
        raise WrapperError(f"executável não arrancável (permissões): {cmd[0]}") from exc
    except OSError as exc:
        raise WrapperError(f"impossível arrancar {cmd[0]}: {exc.strerror or exc}", EXIT_TOOL_ERROR) from exc
    try:
        out, err = proc.communicate(None if input_text is None else input_text.encode("utf-8"), timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        _kill_tree(proc)
        raise WrapperError(f"timeout após {timeout:g} s: {Path(cmd[0]).name}", EXIT_TIMEOUT) from exc
    except KeyboardInterrupt:
        _kill_tree(proc)
        raise
    return subprocess.CompletedProcess(
        list(cmd),
        proc.returncode,
        out.decode("utf-8", errors="replace"),
        err.decode("utf-8", errors="replace"),
    )


@contextlib.contextmanager
def temp_dir(prefix: str = "openbot-wrapper-") -> Iterator[Path]:
    """Pasta temporária sempre removida à saída."""
    path = Path(tempfile.mkdtemp(prefix=prefix))
    try:
        yield path
    finally:
        shutil.rmtree(path, ignore_errors=True)


def as_dict(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def tail_lines(text: str, limit: int = 8, width: int = 300) -> str:
    lines = [line.rstrip()[:width] for line in (text or "").splitlines() if line.strip()]
    return "\n".join(lines[-limit:])


def parse_json_output(text: str) -> Any:
    """Lê JSON do output de uma ferramenta, tolerando linhas de log antes ou depois do JSON."""
    stripped = (text or "").strip()
    if not stripped:
        raise ValueError("output vazio")
    try:
        return json.loads(stripped)
    except ValueError:
        pass
    decoder = json.JSONDecoder()
    for index, char in enumerate(stripped):
        if char in "[{":
            try:
                value, _ = decoder.raw_decode(stripped[index:])
            except ValueError:
                continue
            return value
    raise ValueError("output não é JSON")


def shorten(text: Any, width: int = 200) -> str:
    value = " ".join(str(text if text is not None else "").split())
    return value if len(value) <= width else value[: width - 1] + "…"


def emit(text: str, output: str | None) -> None:
    """Escreve o resultado num ficheiro (UTF-8, pastas criadas) ou no stdout."""
    if not text.endswith("\n"):
        text += "\n"
    if output:
        path = Path(output).expanduser()
        if path.parent and not path.parent.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_text(text, encoding="utf-8")
        except OSError as exc:
            raise WrapperError(f"impossível escrever --output {output}: {exc.strerror or exc}") from exc
    else:
        sys.stdout.write(text)


def render(data: Any, text: str, fmt: str) -> str:
    """Escolhe entre um resumo textual compacto e JSON compacto."""
    if fmt == "json":
        return json.dumps(data, ensure_ascii=False, indent=2)
    return text.rstrip("\n")


def env_overrides(pairs: Sequence[str]) -> dict[str, str]:
    """Interpreta ``NOME=VALOR`` (para ``--env``); o valor nunca é impresso."""
    result: dict[str, str] = {}
    for pair in pairs:
        name, sep, value = pair.partition("=")
        if not sep or not _ENV_NAME.match(name):
            raise WrapperError(f"--env requer NOME=VALOR, recebido {name!r}")
        result[name] = value
    return result


def child_env(extra: Mapping[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env.setdefault("NO_COLOR", "1")
    if extra:
        env.update(extra)
    return env