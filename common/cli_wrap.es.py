"""Utilidades compartidas por los wrappers CLI de herramientas externas (seo/, qa/, docs/, llm/).

Solo biblioteca estándar. Los scripts en subcarpetas importan este módulo añadiendo la raíz
del repo a ``sys.path``, igual que con ``openbot_io``.

Convenciones comunes de los wrappers:
- resolución del binario: ``--bin`` > ``PATH`` (``shutil.which``) > ``~/.local/bin`` > carpetas conocidas;
- códigos de salida: 0 ok, 1 error de la herramienta o resultado no válido, 2 argumentos/entrada/binario
  no válidos, 124 timeout (como el comando ``timeout``);
- ``--dry-run`` imprime el comando resuelto sin ejecutarlo;
- los procesos hijos se ejecutan en una nueva sesión, así el timeout también cierra los procesos
  hijos (por ejemplo Chrome iniciado por Lighthouse o axe);
- salida UTF-8 segura, archivos temporales siempre eliminados.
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
    """Error gestionado por el wrapper, con código de salida asociado."""

    def __init__(self, message: str, code: int = EXIT_USAGE) -> None:
        super().__init__(message)
        self.code = code


def configure_stdio() -> None:
    """Hace stdout/stderr tolerantes con caracteres no representables (UTF-8 seguro)."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            with contextlib.suppress(Exception):
                reconfigure(encoding="utf-8", errors="replace")


def fail(prog: str, message: str, code: int = EXIT_USAGE) -> int:
    """Imprime un error claro en stderr y devuelve el código de salida."""
    print(f"{prog}: error: {message}", file=sys.stderr)
    return code


def _arg_error(message: str) -> Exception:
    import argparse

    return argparse.ArgumentTypeError(message)


def positive_float(value: str) -> float:
    try:
        number = float(value)
    except ValueError as exc:
        raise _arg_error(f"valor numérico no válido: {value!r}") from exc
    if not math.isfinite(number) or number <= 0:
        raise _arg_error(f"se necesita un número positivo y finito, recibido {value!r}")
    return number


def positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise _arg_error(f"entero no válido: {value!r}") from exc
    if number <= 0:
        raise _arg_error(f"se necesita un entero positivo, recibido {value!r}")
    return number


def non_negative_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise _arg_error(f"entero no válido: {value!r}") from exc
    if number < 0:
        raise _arg_error(f"se necesita un entero >= 0, recibido {value!r}")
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
    """Encuentra el ejecutable de una herramienta externa.

    Orden: ``override`` (``--bin``: ruta o nombre en el PATH), la variable de entorno
    ``env_var``, ``PATH``, ``~/.local/bin``, y luego ``extra_dirs``. Lanza ``WrapperError``
    (exit 2) con un mensaje claro si no lo encuentra.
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
        raise WrapperError(f"ejecutable indicado con {source} no encontrado o no ejecutable: {value}")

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
    hint = ", --bin RUTA" + (f" o {env_var}" if env_var else "")
    raise WrapperError(f"herramienta '{name}' no encontrada en el PATH ni en ~/.local/bin (usa{hint})")


def python_for_script(binary: str) -> str | None:
    """Devuelve el intérprete Python indicado en el shebang de ``binary`` (o junto a él).

    Útil para herramientas instaladas con ``uv tool``: su entorno contiene el paquete Python.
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
    """Comprueba que ``url`` sea una URL absoluta http/https (o file:// si se permite)."""
    value = (url or "").strip()
    if not value:
        raise WrapperError("URL faltante")
    if any(ch.isspace() for ch in value):
        raise WrapperError(f"URL no válida (contiene espacios): {value!r}")
    parts = urlsplit(value)
    schemes = {"http", "https"} | ({"file"} if allow_file else set())
    if parts.scheme.lower() not in schemes:
        raise WrapperError(f"URL no válida (se necesita http:// o https://): {value!r}")
    if parts.scheme.lower() != "file" and not parts.hostname:
        raise WrapperError(f"URL no válida (falta el host): {value!r}")
    return value


def require_file(path: str, label: str = "archivo de entrada") -> Path:
    p = Path(path).expanduser()
    if not p.is_file():
        raise WrapperError(f"{label} no encontrado: {path}")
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
        print(f"dry-run: carpeta de trabajo: {cwd}")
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
    """Ejecuta ``cmd`` con timeout; stdout/stderr decodificados en UTF-8 (errores sustituidos)."""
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
        raise WrapperError(f"ejecutable no encontrado: {cmd[0]}") from exc
    except PermissionError as exc:
        raise WrapperError(f"ejecutable no arrancable (permisos): {cmd[0]}") from exc
    except OSError as exc:
        raise WrapperError(f"no se puede arrancar {cmd[0]}: {exc.strerror or exc}", EXIT_TOOL_ERROR) from exc
    try:
        out, err = proc.communicate(None if input_text is None else input_text.encode("utf-8"), timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        _kill_tree(proc)
        raise WrapperError(f"timeout tras {timeout:g} s: {Path(cmd[0]).name}", EXIT_TIMEOUT) from exc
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
    """Carpeta temporal siempre eliminada al salir."""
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
    """Lee JSON del output de una herramienta, tolerando líneas de log antes o después del JSON."""
    stripped = (text or "").strip()
    if not stripped:
        raise ValueError("output vacío")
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
    raise ValueError("output no es JSON")


def shorten(text: Any, width: int = 200) -> str:
    value = " ".join(str(text if text is not None else "").split())
    return value if len(value) <= width else value[: width - 1] + "…"


def emit(text: str, output: str | None) -> None:
    """Escribe el resultado en un archivo (UTF-8, carpetas creadas) o en stdout."""
    if not text.endswith("\n"):
        text += "\n"
    if output:
        path = Path(output).expanduser()
        if path.parent and not path.parent.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_text(text, encoding="utf-8")
        except OSError as exc:
            raise WrapperError(f"no se puede escribir --output {output}: {exc.strerror or exc}") from exc
    else:
        sys.stdout.write(text)


def render(data: Any, text: str, fmt: str) -> str:
    """Elige entre un resumen textual compacto y JSON compacto."""
    if fmt == "json":
        return json.dumps(data, ensure_ascii=False, indent=2)
    return text.rstrip("\n")


def env_overrides(pairs: Sequence[str]) -> dict[str, str]:
    """Interpreta ``NOMBRE=VALOR`` (para ``--env``); el valor nunca se imprime."""
    result: dict[str, str] = {}
    for pair in pairs:
        name, sep, value = pair.partition("=")
        if not sep or not _ENV_NAME.match(name):
            raise WrapperError(f"--env requiere NOMBRE=VALOR, recibido {name!r}")
        result[name] = value
    return result


def child_env(extra: Mapping[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env.setdefault("NO_COLOR", "1")
    if extra:
        env.update(extra)
    return env