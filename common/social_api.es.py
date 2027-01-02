#!/usr/bin/env python3
"""social_api.py - CLI para consultar y gestionar posts/vídeos en YouTube, Instagram y TikTok.

Usa solo API oficiales: YouTube Data API v3 (googleapiclient),
Instagram Graph API (Meta) y TikTok Display/Content Posting API.
Ningún scraping, ningún Metricool/Buffer.

Credenciales solo desde variables de entorno (o desde un --env-file local).
Ver README.md para las variables, los comandos y los límites de las API.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import mimetypes
import os
import re
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import importlib.util

_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", str(Path(__file__).resolve().parent) + "/openbot_io.es.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import atomic_write_text

try:
    import requests
except ImportError:  # pragma: no cover
    print("Error: falta la librería 'requests'. Instálala con: pip install requests", file=sys.stderr)
    sys.exit(2)

# La cola predeterminada está en el directorio de trabajo actual (no junto al script,
# que con pip/pipx terminaría en site-packages). Sobrescribible con --queue-file o SOCIAL_QUEUE_FILE.
DEFAULT_QUEUE_NAME = "social_queue.json"
_SECRET_ENV = (
    "IG_ACCESS_TOKEN",
    "TIKTOK_ACCESS_TOKEN",
    "YT_API_KEY",
    "YOUTUBE_API_KEY",
    "GITHUB_TOKEN",
    "GH_TOKEN",
)

_YT_SERVICE: Any = None


# --------------------------------------------------------------------------- #
# Utilidades generales
# --------------------------------------------------------------------------- #


class CliExit(SystemExit):
    """SystemExit que conserva el mensaje de error (ya enmascarado), para que `queue run`
    pueda guardarlo en el elemento de la cola en lugar del solo código de salida."""

    def __init__(self, code: int, message: str) -> None:
        super().__init__(code)
        self.message = message


def fail(message: str, code: int = 2) -> None:
    """Imprime un error JSON en stderr (sin secretos) y sale."""
    redacted = _redact(message)
    print(json.dumps({"error": redacted}, ensure_ascii=False), file=sys.stderr)
    raise CliExit(code, redacted)


# Parámetros de consulta y cabeceras que transportan credenciales (p. ej. ?key=... en las URL de googleapiclient).
_SECRET_PARAM_RE = re.compile(
    r"(?i)\b(key|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret|token)=([^&\s" + "'\"<>]+)",
)
_BEARER_RE = re.compile(r"(?i)\b(bearer\s+)([A-Za-z0-9._~+/=-]{6,})")


def _redact(text: Any) -> str:
    """Elimina secretos de un mensaje: valores de variables de entorno sensibles y
    credenciales inline (``key=...``, ``access_token=...``, ``Bearer ...``)."""
    s = str(text)
    for name in _SECRET_ENV:
        value = os.environ.get(name, "")
        if value and len(value) >= 6 and value in s:
            s = s.replace(value, "***")
    s = _SECRET_PARAM_RE.sub(lambda m: f"{m.group(1)}=***", s)
    s = _BEARER_RE.sub(lambda m: f"{m.group(1)}***", s)
    return s


def env(name: str, default: str = "", required: bool = False) -> str:
    value = os.environ.get(name, default)
    value = value.strip() if isinstance(value, str) else value
    if required and not value:
        fail(f"falta la variable de entorno: {name} (ver README.md)")
    return value


def load_env_file(path: str) -> None:
    """Carga KEY=VALUE desde un archivo local sin sobrescribir el entorno."""
    p = Path(path)
    if not p.is_file():
        fail(f"--env-file: archivo no encontrado: {p}")
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def http_json(
    method: str,
    url: str,
    *,
    params: dict | None = None,
    headers: dict | None = None,
    json_body: Any = None,
    data: Any = None,
    timeout: int = 60,
    retries: int = 2,
) -> Any:
    """Llamada HTTP con reintento en 429/5xx y en errores de red transitorios.

    Los errores de red (timeout, conexión) y las respuestas 5xx se reintenta solo para los métodos
    idempotentes (GET, HEAD): para POST/PUT la solicitud podría haber sido ya ejecutada por el servidor
    (p. ej. doble publicación en media_publish). El 429 (solicitud rechazada, no ejecutada) se
    reintenta para todos los métodos.
    Nunca registra URL, cabeceras ni tokens.
    """
    attempt = 0
    idempotent = method.upper() in ("GET", "HEAD")
    while True:
        try:
            response = requests.request(
                method, url, params=params, headers=headers, json=json_body, data=data, timeout=timeout
            )
        except requests.RequestException as exc:
            if idempotent and attempt < retries:
                time.sleep(min(3 * (attempt + 1), 30))
                attempt += 1
                continue
            fail(f"error de red: {exc}")
        retryable = response.status_code == 429 or (idempotent and response.status_code in (500, 502, 503, 504))
        if retryable and attempt < retries:
            wait = response.headers.get("Retry-After")
            time.sleep(min(float(wait) if wait and wait.isdigit() else 3 * (attempt + 1), 30))
            attempt += 1
            continue
        if response.status_code >= 400:
            try:
                payload = response.json()
            except ValueError:
                payload = response.text[:500]
            fail(f"HTTP {response.status_code}: {json.dumps(payload, ensure_ascii=False)[:900]}")
        if not response.content:
            return {}
        try:
            return response.json()
        except ValueError:
            return {"raw": response.text[:1000]}


def parse_iso(value: str, label: str) -> datetime:
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        fail(f"{label}: fecha no válida '{value}' (usa ISO 8601, p. ej. 2026-01-31T18:00:00+01:00)")
    if dt.tzinfo is None:  # sin zona horaria: se asume hora local
        dt = dt.astimezone()
    return dt


def to_rfc3339(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def now_iso() -> str:
    return to_rfc3339(datetime.now(timezone.utc))


def read_text(value: str | None, file_path: str | None, label: str) -> str:
    if file_path:
        p = Path(file_path)
        if not p.is_file():
            fail(f"{label}: archivo no encontrado: {p}")
        return p.read_text(encoding="utf-8")
    return value or ""


def split_tags(raw: str | None) -> list[str] | None:
    if not raw:
        return None
    return [t.strip() for t in raw.split(",") if t.strip()]


def record(platform: str, **fields: Any) -> dict:
    base = {
        "platform": platform,
        "id": None,
        "title": None,
        "description": None,
        "status": None,
        "published_at": None,
        "scheduled_at": None,
        "url": None,
        "thumbnail": None,
        "tags": None,
        "channel": None,
        "language": None,
        "stats": None,
        "note": None,
    }
    base.update({k: v for k, v in fields.items() if v is not None})
    return {k: v for k, v in base.items() if v is not None}


def _cell(value: Any, limit: int = 90) -> str:
    if value is None:
        return "-"
    if isinstance(value, (list, dict)):
        value = json.dumps(value, ensure_ascii=False)
    text = str(value).replace("\n", " ").replace("\r", " ")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def print_table(rows: list[dict]) -> None:
    if not rows:
        print("(sin resultados)")
        return
    columns: list[str] = []
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    widths = {c: max(len(c), *(len(_cell(r.get(c))) for r in rows)) for c in columns}
    print("  ".join(c.ljust(widths[c]) for c in columns))
    print("  ".join("-" * widths[c] for c in columns))
    for row in rows:
        print("  ".join(_cell(row.get(c)).ljust(widths[c]) for c in columns))


def notion_fields(rec: dict) -> dict:
    tags = rec.get("tags") or []
    language = (rec.get("language") or "").upper()
    language = {"IT": "IT", "EN": "EN", "DE": "DE", "MULTI": "MULTI"}.get(language, language)
    out = {
        "Name": rec.get("title") or rec.get("id") or "",
        "Titolo YouTube": rec.get("title") or "",
        "Descrizione": rec.get("description") or "",
        "Tag": ", ".join(tags) if isinstance(tags, list) else (tags or ""),
        "Lingua": language,
        "Canale": rec.get("channel") or "",
        "Link YouTube": rec.get("url") if rec.get("platform") == "youtube" else "",
        "Link Drive": rec.get("drive_url") or "",
        "Data Programmazione": rec.get("scheduled_at") or "",
        "Data Pubblicazione": rec.get("published_at") or "",
        "Stato Monetizzazione": rec.get("monetization_status") or "Da verificare",
        "Note": rec.get("note") or "",
    }
    return {k: v for k, v in out.items() if v not in ("", None)}


def output(records: Any, ns: argparse.Namespace) -> None:
    rows = records if isinstance(records, list) else [records]
    rows = [r for r in rows if isinstance(r, dict)]
    if getattr(ns, "notion", False):
        for row in rows:
            row["notion"] = notion_fields(row)
    if getattr(ns, "format", "json") == "table":
        print_table(rows)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=2))


# --------------------------------------------------------------------------- #
# Cola local (para IG/TikTok, que no tienen scheduling nativo vía API)
# --------------------------------------------------------------------------- #


def _queue_path(ns: argparse.Namespace) -> Path:
    raw = getattr(ns, "queue_file", None) or os.environ.get("SOCIAL_QUEUE_FILE")
    if raw:
        return Path(raw)
    return Path.cwd() / DEFAULT_QUEUE_NAME


def _msvcrt() -> Any:  # pragma: no cover - solo Windows
    import importlib

    return importlib.import_module("msvcrt")


@contextlib.contextmanager
def _queue_lock(path: Path):
    """Lock exclusivo sobre la cola (archivo ``<cola>.lock``) para evitar escrituras concurrentes.

    Usa ``fcntl.flock`` en Unix y ``msvcrt.locking`` en Windows. El lock se libera
    automáticamente por el sistema operativo si el proceso termina.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_name(path.name + ".lock")
    fh = open(lock_path, "a+")  # noqa: SIM115 - cerrado en el finally
    locked = False
    try:
        try:
            import fcntl

            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
            locked = True
        except ImportError:  # Windows
            try:
                msvcrt = _msvcrt()

                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_LOCK, 1)
                locked = True
            except (ImportError, OSError):  # pragma: no cover - plataforma sin lock
                locked = False
        yield
    finally:
        if locked:
            try:
                if os.name == "nt":  # pragma: no cover
                    msvcrt = _msvcrt()

                    fh.seek(0)
                    msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    import fcntl

                    fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
            except OSError:  # pragma: no cover
                pass
        fh.close()


def _load_queue(path: Path) -> dict:
    if not path.exists():
        return {"items": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"cola ilegible ({path}): {exc}")
    if isinstance(data, list):
        data = {"items": data}
    if not isinstance(data, dict):
        fail(f"cola no válida ({path}): se espera un objeto JSON o una lista")
    data.setdefault("items", [])
    if not isinstance(data["items"], list):
        fail(f"cola no válida ({path}): 'items' debe ser una lista")
    for index, item in enumerate(data["items"]):
        if not isinstance(item, dict):
            fail(f"cola no válida ({path}): el elemento #{index + 1} no es un objeto JSON")
        if "payload" in item and item["payload"] is not None and not isinstance(item["payload"], dict):
            fail(f"cola no válida ({path}): 'payload' del elemento #{index + 1} no es un objeto JSON")
    return data


def _save_queue(path: Path, data: dict) -> None:
    """Escritura atómica: archivo temporal en la misma carpeta, fsync y os.replace."""
    atomic_write_text(path, json.dumps(data, ensure_ascii=False, indent=2))


def enqueue(ns: argparse.Namespace, platform: str, action: str) -> list[dict]:
    due = parse_iso(ns.at, "--at")
    if due <= datetime.now(timezone.utc):
        fail("--at debe estar en el futuro")
    skip = {"func", "platform", "action", "format", "env_file", "queue_file", "notion", "at"}
    payload = {
        k: v for k, v in vars(ns).items() if k not in skip and isinstance(v, (str, int, float, bool, type(None), list))
    }
    item = {
        "id": uuid.uuid4().hex[:8],
        "platform": platform,
        "action": action,
        "due_at": to_rfc3339(due),
        "status": "pending",
        "created_at": now_iso(),
        "payload": payload,
    }
    path = _queue_path(ns)
    if getattr(ns, "dry_run", False):
        return [
            record(
                platform,
                status="dry-run",
                scheduled_at=item["due_at"],
                title=payload.get("title") or payload.get("caption"),
                note=json.dumps(
                    {
                        "anteprima": "la cola NO se escribe",
                        "queue_file": str(path),
                        "item": {k: item[k] for k in ("platform", "action", "due_at", "payload")},
                    },
                    ensure_ascii=False,
                ),
            )
        ]
    with _queue_lock(path):
        data = _load_queue(path)
        data["items"].append(item)
        _save_queue(path, data)
    return [
        record(
            platform,
            id=item["id"],
            status="queued",
            scheduled_at=item["due_at"],
            note="ejecuta `queue run` al vencer el plazo (o vía cron)",
        )
    ]


def queue_run(ns: argparse.Namespace) -> list[dict]:
    path = _queue_path(ns)
    with _queue_lock(path):
        return _queue_run_locked(ns, path)


def _queue_run_locked(ns: argparse.Namespace, path: Path) -> list[dict]:
    data = _load_queue(path)
    now = datetime.now(timezone.utc)
    due = [
        it for it in data["items"] if it.get("status") == "pending" and parse_iso(it.get("due_at", ""), "due_at") <= now
    ]
    if not due:
        return [record("queue", status="empty", note="ningún elemento listo")]
    results = []
    dry = bool(getattr(ns, "dry_run", False))
    for item in due:
        sub = argparse.Namespace(**(item.get("payload") or {}))
        sub.dry_run = dry
        if not dry:
            # marcar y guardar ANTES de la publicación: si el proceso se interrumpe durante la
            # llamada, el elemento queda "in_progress" y no se vuelve a publicar en el siguiente ciclo.
            item["status"] = "in_progress"
            item["started_at"] = now_iso()
            _save_queue(path, data)
        try:
            if item["platform"] == "instagram":
                res = ig_publish(sub)
            elif item["platform"] == "tiktok":
                res = tt_publish(sub)
            else:
                raise RuntimeError(f"plataforma desconocida: {item['platform']}")
            first = (res or [{}])[0] if isinstance(res, list) else (res or {})
            item["status"] = "pending" if dry else "done"
            item["result"] = first
            item["done_at"] = now_iso()
        except SystemExit as exc:
            item["status"] = "error"
            # mensaje real del error (fail() ya lo conserva enmascarado); fallback si falta
            detail = getattr(exc, "message", None)
            if detail:
                error = f"{_redact(detail)} (exit {exc.code})"
            else:
                error = f"comando interrumpido (exit {exc.code})"
            item["result"] = {"error": error[:900]}
            first = item["result"]
        except Exception as exc:  # noqa: BLE001 - un elemento fallido no debe bloquear la cola ni imprimir traceback
            item["status"] = "error"
            item["result"] = {"error": _redact(f"{type(exc).__name__}: {exc}")[:900]}
            first = item["result"]
        if not dry:
            _save_queue(path, data)
        results.append({**first, "queue_id": item["id"], "queue_status": item["status"]})
    _save_queue(path, data)
    return results


# --------------------------------------------------------------------------- #
# YouTube Data API v3
# --------------------------------------------------------------------------- #

YT_SCOPES = ["https://www.googleapis.com/auth/youtube"]


def _yt_imports() -> tuple:
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError:
        fail(
            'faltan las librerías de Google (google-api-python-client, google-auth-oauthlib): instálalas con pip install "openbot-scripts[google]"'
        )
    return Request, Credentials, InstalledAppFlow, build


def _write_token_file(path: Path, text: str) -> None:
    """Guarda el token OAuth de forma atómica y, en POSIX, con permisos 0600 (solo el propietario)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, text)
    if os.name != "nt":
        os.chmod(path, 0o600)


def yt_oauth_service() -> Any:
    Request, Credentials, InstalledAppFlow, build = _yt_imports()
    token_file = Path(env("YT_TOKEN_FILE", required=True))
    creds = None
    if token_file.exists():
        if os.name != "nt":
            # restringe también los tokens guardados previamente con permisos más amplios (p. ej. 0644)
            with contextlib.suppress(OSError):
                os.chmod(token_file, 0o600)
        creds = Credentials.from_authorized_user_file(str(token_file), YT_SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            secrets_file = env("YT_CLIENT_SECRETS_FILE", required=True)
            flow = InstalledAppFlow.from_client_secrets_file(secrets_file, YT_SCOPES)
            creds = flow.run_local_server(port=0)
        _write_token_file(token_file, creds.to_json())
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def yt_read_service() -> Any:
    api_key = os.environ.get("YT_API_KEY", "").strip()
    if api_key:
        _, _, _, build = _yt_imports()
        return build("youtube", "v3", developerKey=api_key, cache_discovery=False)
    global _YT_SERVICE
    if _YT_SERVICE is None:
        _YT_SERVICE = yt_oauth_service()
    return _YT_SERVICE


def yt_write_service() -> Any:
    global _YT_SERVICE
    if _YT_SERVICE is None:
        _YT_SERVICE = yt_oauth_service()
    return _YT_SERVICE


def yt_list(ns: argparse.Namespace) -> list[dict]:
    limit = max(1, min(int(ns.limit), 50))
    if ns.mine:
        service = yt_oauth_service()
        response = (
            service.search().list(part="snippet", forMine=True, type="video", maxResults=limit, order="date").execute()
        )
    else:
        if not ns.query and not ns.channel_id:
            fail("hace falta --query o --channel-id (o --mine con OAuth)")
        service = yt_read_service()
        response = (
            service.search()
            .list(
                part="snippet",
                q=ns.query,
                channelId=ns.channel_id,
                type="video",
                maxResults=limit,
                order="date",
            )
            .execute()
        )
    rows = []
    for item in response.get("items", []):
        snippet = item.get("snippet") or {}
        vid = (item.get("id") or {}).get("videoId")
        if not vid:
            continue
        rows.append(
            record(
                "youtube",
                id=vid,
                title=snippet.get("title"),
                description=snippet.get("description"),
                status="published",
                published_at=snippet.get("publishedAt"),
                channel=snippet.get("channelTitle"),
                url=f"https://youtu.be/{vid}",
                thumbnail=((snippet.get("thumbnails") or {}).get("high") or {}).get("url"),
            )
        )
    return rows


def yt_status(ns: argparse.Namespace) -> list[dict]:
    service = yt_read_service()
    response = service.videos().list(part="snippet,status,statistics", id=ns.video_id).execute()
    items = response.get("items") or []
    if not items:
        fail(f"vídeo no encontrado: {ns.video_id}")
    video = items[0]
    snippet = video.get("snippet") or {}
    status = video.get("status") or {}
    return [
        record(
            "youtube",
            id=video.get("id"),
            title=snippet.get("title"),
            description=snippet.get("description"),
            status=status.get("privacyStatus"),
            scheduled_at=status.get("publishAt"),
            published_at=snippet.get("publishedAt"),
            tags=snippet.get("tags"),
            url=f"https://youtu.be/{video.get('id')}",
            channel=snippet.get("channelTitle"),
            language=snippet.get("defaultLanguage"),
            thumbnail=((snippet.get("thumbnails") or {}).get("high") or {}).get("url"),
            stats=video.get("statistics"),
        )
    ]


# Campos de videos.status escribibles con videos.update (los demás son de solo lectura).
_YT_WRITABLE_STATUS = frozenset(
    {
        "privacyStatus",
        "publishAt",
        "license",
        "embeddable",
        "publicStatsViewable",
        "selfDeclaredMadeForKids",
        "containsSyntheticMedia",
    }
)


def yt_schedule(ns: argparse.Namespace) -> list[dict]:
    at = to_rfc3339(parse_iso(ns.at, "--at"))
    if parse_iso(ns.at, "--at") <= datetime.now(timezone.utc):
        fail("--at debe estar en el futuro")
    dry = bool(getattr(ns, "dry_run", False))
    if dry and not os.environ.get("YT_TOKEN_FILE", "").strip():
        # sin credenciales el dry-run no puede leer el estado actual
        return [
            record(
                "youtube",
                id=ns.video_id,
                status="dry-run",
                scheduled_at=at,
                note="videos.update(part=status): el vídeo debe ser privado; los demás campos de estado se preservan",
            )
        ]
    service = yt_write_service()
    items = service.videos().list(part="status", id=ns.video_id).execute().get("items") or []
    if not items:
        fail(f"vídeo no encontrado: {ns.video_id}")
    current = items[0].get("status") or {}
    # videos.update(part=status) sustituye todo el objeto status: se parte de los campos
    # escribibles actuales (license, embeddable, publicStatsViewable, selfDeclaredMadeForKids, ...)
    # y solo se actualizan privacyStatus y publishAt. Los campos de solo lectura se excluyen.
    status = {k: v for k, v in current.items() if k in _YT_WRITABLE_STATUS}
    status.update({"privacyStatus": "private", "publishAt": at})
    body = {"id": ns.video_id, "status": status}
    if dry:
        return [
            record(
                "youtube",
                id=ns.video_id,
                status="dry-run",
                scheduled_at=at,
                note="videos.update(part=status): " + json.dumps(status, ensure_ascii=False),
            )
        ]
    response = service.videos().update(part="status", body=body).execute()
    return [
        record(
            "youtube",
            id=response.get("id"),
            title=(response.get("snippet") or {}).get("title"),
            status="scheduled",
            scheduled_at=at,
            url=f"https://youtu.be/{ns.video_id}",
        )
    ]


def yt_metadata(ns: argparse.Namespace) -> list[dict]:
    service = yt_write_service()
    current = service.videos().list(part="snippet", id=ns.video_id).execute().get("items") or []
    if not current:
        fail(f"vídeo no encontrado: {ns.video_id}")
    snippet = current[0].get("snippet") or {}
    if ns.title:
        snippet["title"] = ns.title
    description = read_text(ns.description, ns.description_file, "--description")
    if description:
        snippet["description"] = description
    tags = split_tags(ns.tags)
    if tags is not None:
        snippet["tags"] = tags
    if ns.category_id:
        snippet["categoryId"] = ns.category_id
    if ns.language:
        snippet["defaultLanguage"] = ns.language
    if getattr(ns, "dry_run", False):
        return [
            record(
                "youtube",
                id=ns.video_id,
                status="dry-run",
                title=snippet.get("title"),
                description=snippet.get("description"),
                tags=snippet.get("tags"),
                language=snippet.get("defaultLanguage"),
            )
        ]
    response = service.videos().update(part="snippet", body={"id": ns.video_id, "snippet": snippet}).execute()
    updated = response.get("snippet") or {}
    return [
        record(
            "youtube",
            id=response.get("id"),
            title=updated.get("title"),
            description=updated.get("description"),
            status="updated",
            tags=updated.get("tags"),
            language=updated.get("defaultLanguage"),
            url=f"https://youtu.be/{ns.video_id}",
        )
    ]


def yt_upload(ns: argparse.Namespace) -> list[dict]:
    try:
        from googleapiclient.http import MediaFileUpload
    except ImportError:
        fail('falta google-api-python-client: instálalo con pip install "openbot-scripts[google]"')

    path = Path(ns.file)
    if not path.is_file():
        fail(f"archivo de vídeo no encontrado: {path}")
    description = read_text(ns.description, ns.description_file, "--description")
    snippet = {"title": ns.title, "description": description, "categoryId": ns.category_id}
    tags = split_tags(ns.tags)
    if tags:
        snippet["tags"] = tags
    if ns.language:
        snippet["defaultLanguage"] = ns.language
    status = {"privacyStatus": ns.privacy}
    if ns.publish_at:
        at = to_rfc3339(parse_iso(ns.publish_at, "--publish-at"))
        if parse_iso(ns.publish_at, "--publish-at") <= datetime.now(timezone.utc):
            fail("--publish-at debe estar en el futuro")
        status = {"privacyStatus": "private", "publishAt": at}
    if getattr(ns, "dry_run", False):
        return [
            record(
                "youtube",
                status="dry-run",
                title=ns.title,
                description=description,
                tags=tags,
                scheduled_at=status.get("publishAt"),
                note=f"upload de {path.name} ({path.stat().st_size} bytes)",
            )
        ]
    mime = ns.mime_type or mimetypes.guess_type(str(path))[0] or "video/*"
    media = MediaFileUpload(str(path), mimetype=mime, resumable=True)
    request = (
        yt_write_service()
        .videos()
        .insert(
            part="snippet,status",
            body={
                "snippet": snippet,
                "status": status,
            },
            media_body=media,
            notifySubscribers=not ns.no_notify,
        )
    )
    response = None
    while response is None:
        _, response = request.next_chunk()
    vid = response.get("id")
    thumb = None
    if ns.thumbnail and vid:
        thumb = (
            yt_write_service()
            .thumbnails()
            .set(videoId=vid, media_body=MediaFileUpload(ns.thumbnail, mimetype="image/*"))
            .execute()
        )
    return [
        record(
            "youtube",
            id=vid,
            title=(response.get("snippet") or {}).get("title"),
            status=(response.get("status") or {}).get("privacyStatus"),
            scheduled_at=(response.get("status") or {}).get("publishAt"),
            published_at=(response.get("snippet") or {}).get("publishedAt"),
            url=f"https://youtu.be/{vid}",
            thumbnail=f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg" if thumb else None,
        )
    ]


# --------------------------------------------------------------------------- #
# Instagram Graph API (Meta)
# --------------------------------------------------------------------------- #


def ig_creds() -> tuple[str, str, str]:
    token = env("IG_ACCESS_TOKEN", required=True)
    user_id = env("IG_BUSINESS_ACCOUNT_ID", required=True)
    version = env("IG_GRAPH_VERSION", "v23.0")
    base = env("IG_GRAPH_BASE", "https://graph.facebook.com").rstrip("/")
    return token, user_id, f"{base}/{version}"


def ig_request(method: str, url: str, *, params: dict | None = None) -> Any:
    token = env("IG_ACCESS_TOKEN", required=True)
    return http_json(method, url, params=params or {}, headers={"Authorization": f"Bearer {token}"})


def ig_list(ns: argparse.Namespace) -> list[dict]:
    _, user_id, base = ig_creds()
    response = ig_request(
        "GET",
        f"{base}/{user_id}/media",
        params={
            "fields": "id,caption,media_type,media_url,permalink,thumbnail_url,timestamp",
            "limit": max(1, min(int(ns.limit), 100)),
        },
    )
    rows = []
    for item in response.get("data") or []:
        caption = item.get("caption") or ""
        rows.append(
            record(
                "instagram",
                id=item.get("id"),
                title=caption.splitlines()[0][:90] if caption else None,
                description=caption,
                status="published",
                published_at=item.get("timestamp"),
                url=item.get("permalink"),
                thumbnail=item.get("thumbnail_url") or item.get("media_url"),
                note=item.get("media_type"),
            )
        )
    return rows


def ig_status(ns: argparse.Namespace) -> list[dict]:
    _, _, base = ig_creds()
    response = ig_request("GET", f"{base}/{ns.container_id}", params={"fields": "status_code,status,id"})
    return [
        record(
            "instagram",
            id=response.get("id") or ns.container_id,
            status=response.get("status_code"),
            note=response.get("status"),
        )
    ]


def ig_publish(ns: argparse.Namespace) -> list[dict]:
    caption = read_text(ns.caption, ns.caption_file, "--caption")
    if ns.video_url:
        params = {"media_type": ns.media_type or "REELS", "video_url": ns.video_url, "caption": caption}
    elif ns.image_url:
        params = {"image_url": ns.image_url, "caption": caption}
        if ns.media_type:
            params["media_type"] = ns.media_type
    else:
        fail("hace falta --image-url o --video-url")
    title = caption.splitlines()[0][:90] if caption else None
    if getattr(ns, "dry_run", False):
        return [
            record(
                "instagram",
                status="dry-run",
                title=title,
                description=caption,
                note=json.dumps({"create_container": params, "then": "media_publish"}, ensure_ascii=False),
            )
        ]
    _, user_id, base = ig_creds()
    created = ig_request("POST", f"{base}/{user_id}/media", params=params)
    container_id = created.get("id")
    if not container_id:
        fail(f"container no creado: {json.dumps(created, ensure_ascii=False)[:500]}")
    if ns.video_url:
        deadline = time.time() + max(30, int(ns.wait_timeout))
        while True:
            state = ig_request("GET", f"{base}/{container_id}", params={"fields": "status_code,status"})
            code = state.get("status_code")
            if code == "FINISHED":
                break
            if code in ("ERROR", "EXPIRED", "PUBLISHED"):
                fail(f"container {container_id}: {code} - {state.get('status', '')}")
            if time.time() > deadline:
                fail(
                    f"container {container_id} aún en procesamiento después de {ns.wait_timeout}s: reintenta `instagram status {container_id}`"
                )
            time.sleep(10)
    published = ig_request("POST", f"{base}/{user_id}/media_publish", params={"creation_id": container_id})
    media_id = published.get("id")
    permalink = None
    if media_id:
        try:
            permalink = ig_request("GET", f"{base}/{media_id}", params={"fields": "permalink"}).get("permalink")
        except SystemExit:
            permalink = None
    return [
        record(
            "instagram",
            id=media_id,
            title=title,
            description=caption,
            status="published",
            published_at=now_iso(),
            url=permalink,
        )
    ]


# --------------------------------------------------------------------------- #
# TikTok Display API + Content Posting API
# --------------------------------------------------------------------------- #

TT_VIDEO_FIELDS = (
    "id,title,video_description,duration,cover_image_url,share_url,create_time,"
    "view_count,like_count,comment_count,share_count"
)


def tt_base() -> str:
    return env("TIKTOK_API_BASE", "https://open.tiktokapis.com").rstrip("/")


def tt_request(method: str, path: str, *, params: dict | None = None, body: Any = None) -> Any:
    token = env("TIKTOK_ACCESS_TOKEN", required=True)
    response = http_json(
        method,
        f"{tt_base()}{path}",
        params=params or {},
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json_body=body,
    )
    error = (response or {}).get("error") or {}
    if error and error.get("code") not in (None, "", "ok"):
        fail(f"API de TikTok: {error.get('code')} - {error.get('message', '')}")
    return response


def _tt_time(value: Any) -> str | None:
    try:
        return to_rfc3339(datetime.fromtimestamp(int(value), tz=timezone.utc))
    except (TypeError, ValueError, OSError):
        return None


def tt_list(ns: argparse.Namespace) -> list[dict]:
    body: dict = {"max_count": max(1, min(int(ns.limit), 20))}
    if ns.cursor:
        body["cursor"] = int(ns.cursor)
    response = tt_request("POST", "/v2/video/list/", params={"fields": TT_VIDEO_FIELDS}, body=body)
    data = response.get("data") or {}
    rows = []
    for item in data.get("videos") or []:
        rows.append(
            record(
                "tiktok",
                id=item.get("id"),
                title=item.get("title"),
                description=item.get("video_description"),
                status="published",
                published_at=_tt_time(item.get("create_time")),
                url=item.get("share_url"),
                thumbnail=item.get("cover_image_url"),
                stats={
                    k: item.get(k) for k in ("duration", "view_count", "like_count", "comment_count", "share_count")
                },
            )
        )
    if data.get("cursor"):
        rows.append(record("tiktok", status="page-info", note=f"cursor siguiente: {data.get('cursor')}"))
    return rows


def tt_info(ns: argparse.Namespace) -> list[dict]:
    response = tt_request("POST", "/v2/user/info/", params={"fields": "open_id,display_name,avatar_url"}, body={})
    data = response.get("data") or {}
    user = data.get("user") or {}
    return [
        record(
            "tiktok",
            id=user.get("open_id"),
            title=user.get("display_name"),
            thumbnail=user.get("avatar_url"),
            status="ok",
        )
    ]


def tt_creator_info(ns: argparse.Namespace) -> list[dict]:
    response = tt_request("POST", "/v2/post/publish/creator_info/query/", body={})
    data = response.get("data") or {}
    return [
        record(
            "tiktok",
            status="ok",
            note="privacidades permitidas: " + ", ".join(data.get("privacy_level_options") or []),
            stats={
                "max_video_post_duration_sec": data.get("max_video_post_duration_sec"),
                "comment_disabled": data.get("comment_disabled"),
                "duet_disabled": data.get("duet_disabled"),
                "stitch_disabled": data.get("stitch_disabled"),
                "privacy_level_options": data.get("privacy_level_options"),
            },
        )
    ]


def tt_status(ns: argparse.Namespace) -> list[dict]:
    response = tt_request("POST", "/v2/post/publish/status/fetch/", body={"publish_id": ns.publish_id})
    data = response.get("data") or {}
    return [
        record(
            "tiktok",
            id=ns.publish_id,
            status=data.get("status"),
            note=data.get("fail_reason")
            or json.dumps(
                {"uploaded_bytes": data.get("uploaded_bytes"), "post_id": data.get("publicaly_available_post_id")},
                ensure_ascii=False,
            ),
            url=(
                f"https://www.tiktok.com/video/{data['publicaly_available_post_id']}"
                if data.get("publicaly_available_post_id")
                else None
            ),
        )
    ]


def _tt_post_info(ns: argparse.Namespace) -> dict:
    info = {"title": ns.title or "", "privacy_level": ns.privacy or env("TIKTOK_PRIVACY_LEVEL", "SELF_ONLY")}
    if ns.disable_comment:
        info["disable_comment"] = True
    if ns.disable_duet:
        info["disable_duet"] = True
    if ns.disable_stitch:
        info["disable_stitch"] = True
    if ns.video_cover_timestamp_ms is not None:
        info["video_cover_timestamp_ms"] = int(ns.video_cover_timestamp_ms)
    return info


def tt_publish(ns: argparse.Namespace) -> list[dict]:
    post_info = _tt_post_info(ns)
    upload_file = None
    if ns.video_url:
        source = {"source": "PULL_FROM_URL", "video_url": ns.video_url}
    else:
        if not ns.file:
            fail("hace falta --file o --video-url")
        path = Path(ns.file)
        if not path.is_file():
            fail(f"archivo de vídeo no encontrado: {path}")
        size = path.stat().st_size
        # archivo hasta 64 MB en un único chunk, por encima en chunks de 10 MB
        chunk = size if size <= 64_000_000 else 10_000_000
        count = max(1, size // chunk)
        source = {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": chunk, "total_chunk_count": count}
        upload_file = path
    if getattr(ns, "dry_run", False):
        return [
            record(
                "tiktok",
                status="dry-run",
                title=ns.title,
                note=json.dumps({"post_info": post_info, "source_info": source}, ensure_ascii=False),
            )
        ]
    response = tt_request("POST", "/v2/post/publish/video/init/", body={"post_info": post_info, "source_info": source})
    data = response.get("data") or {}
    publish_id = data.get("publish_id")
    if upload_file is not None:
        upload_url = data.get("upload_url")
        if not upload_url:
            fail("upload_url ausente en la respuesta de init")
        _tt_upload_chunks(str(upload_url), upload_file, source)
    return [
        record(
            "tiktok",
            id=publish_id,
            title=ns.title,
            status="processing",
            note="usa `tiktok status <publish_id>` para el resultado",
        )
    ]


def _tt_upload_chunks(upload_url: str, path: Path, source: dict) -> None:
    total = int(source["video_size"])
    chunk = int(source["chunk_size"])
    count = int(source["total_chunk_count"])
    with path.open("rb") as fh:
        for index in range(count):
            expected = chunk if index < count - 1 else total - chunk * (count - 1)
            blob = fh.read(expected)
            start = index * chunk
            end = start + len(blob) - 1
            try:
                response = requests.put(
                    upload_url,
                    data=blob,
                    headers={"Content-Range": f"bytes {start}-{end}/{total}", "Content-Type": "video/mp4"},
                    timeout=300,
                )
            except requests.RequestException as exc:
                fail(f"error de red durante el upload: {exc}")
            if response.status_code not in (200, 201, 206):
                fail(f"upload chunk {index}: HTTP {response.status_code} {response.text[:300]}")


# --------------------------------------------------------------------------- #
# Wrapper CLI
# --------------------------------------------------------------------------- #


def cmd(ns: argparse.Namespace) -> None:
    output(ns.func(ns), ns)


def queue_list(ns: argparse.Namespace) -> list[dict]:
    data = _load_queue(_queue_path(ns))
    if not data["items"]:
        return [record("queue", status="empty")]
    return [
        record(
            "queue",
            id=it.get("id"),
            status=it.get("status"),
            scheduled_at=it.get("due_at"),
            note=f"{it.get('platform')}:{it.get('action')}",
            title=(
                (it.get("payload") or {}).get("title")
                or (it.get("payload") or {}).get("caption")
                or (it.get("payload") or {}).get("video_id")
            ),
        )
        for it in data["items"]
    ]


def queue_cancel(ns: argparse.Namespace) -> list[dict]:
    path = _queue_path(ns)
    with _queue_lock(path):
        data = _load_queue(path)
        for item in data["items"]:
            if item.get("id") == ns.queue_id:
                if item.get("status") != "pending":
                    fail(f"el elemento {ns.queue_id} ya está {item.get('status')}")
                item["status"] = "cancelled"
                _save_queue(path, data)
                return [record("queue", id=ns.queue_id, status="cancelled")]
    fail(f"elemento no encontrado en la cola: {ns.queue_id}")
    return []  # pragma: no cover - fail() siempre sale


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="social_api.py",
        description="CLI para YouTube, Instagram y TikTok vía API oficiales (nada de scraping, Metricool ni Buffer).",
        epilog="Credenciales solo desde variables de entorno: ver README.md.",
    )
    parser.add_argument(
        "--format", choices=["json", "table"], default="json", help="formato de salida (por defecto json)"
    )
    parser.add_argument(
        "--notion", action="store_true", help="añade los campos mapeados sobre el data source Notion Metadati Video"
    )
    parser.add_argument("--env-file", help="archivo local KEY=VALUE con las credenciales (no versionar)")
    parser.add_argument(
        "--queue-file",
        help="ruta de la cola local (por defecto: social_queue.json en la carpeta actual, o SOCIAL_QUEUE_FILE)",
    )
    platforms = parser.add_subparsers(dest="platform", required=True)

    # ------------------------------ YouTube ------------------------------ #
    yt = platforms.add_parser("youtube", aliases=["yt"], help="YouTube Data API v3")
    yt_sub = yt.add_subparsers(dest="action", required=True)

    p = yt_sub.add_parser("list", help="enumera vídeos (--mine con OAuth, o consulta/canal con API key)")
    p.add_argument("--mine", action="store_true", help="solo los vídeos del canal autenticado")
    p.add_argument("--query")
    p.add_argument("--channel-id")
    p.add_argument("--limit", type=int, default=25)
    p.set_defaults(func=yt_list)

    p = yt_sub.add_parser("status", help="metadatos, estado y estadísticas de un vídeo")
    p.add_argument("video_id")
    p.set_defaults(func=yt_status)

    p = yt_sub.add_parser("schedule", help="establece publishAt nativo (el vídeo debe ser privado)")
    p.add_argument("video_id")
    p.add_argument("--at", required=True, help="ISO 8601, p. ej. 2026-01-31T18:00:00+01:00")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=yt_schedule)

    p = yt_sub.add_parser("metadata", help="actualiza título, descripción, tags, categoría, idioma")
    p.add_argument("video_id")
    p.add_argument("--title")
    p.add_argument("--description")
    p.add_argument("--description-file")
    p.add_argument("--tags", help="tags separados por comas")
    p.add_argument("--category-id")
    p.add_argument("--language", help="código ISO, p. ej. it")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=yt_metadata)

    p = yt_sub.add_parser("upload", help="sube un vídeo (miniatura opcional)")
    p.add_argument("file")
    p.add_argument("--title", required=True)
    p.add_argument("--description")
    p.add_argument("--description-file")
    p.add_argument("--tags")
    p.add_argument("--category-id", default="10")
    p.add_argument("--language")
    p.add_argument("--privacy", choices=["private", "unlisted", "public"], default="private")
    p.add_argument("--publish-at", help="programa la publicación (implica privacy=private)")
    p.add_argument("--thumbnail")
    p.add_argument("--mime-type")
    p.add_argument("--no-notify", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=yt_upload)

    # ----------------------------- Instagram ----------------------------- #
    ig = platforms.add_parser("instagram", aliases=["ig"], help="Instagram Graph API (cuenta Business/Creator)")
    ig_sub = ig.add_subparsers(dest="action", required=True)

    p = ig_sub.add_parser("list", help="últimos medios publicados")
    p.add_argument("--limit", type=int, default=20)
    p.set_defaults(func=ig_list)

    p = ig_sub.add_parser("status", help="estado de un container de publicación")
    p.add_argument("container_id")
    p.set_defaults(func=ig_status)

    for name, help_text, with_at in (
        ("publish", "crea el container y publica de inmediato", False),
        ("schedule", "pone en cola local y publica en la fecha indicada", True),
    ):
        p = ig_sub.add_parser(name, help=help_text)
        p.add_argument("--caption")
        p.add_argument("--caption-file")
        group = p.add_mutually_exclusive_group(required=True)
        group.add_argument("--image-url", help="URL pública JPEG")
        group.add_argument("--video-url", help="URL pública MP4 (Reels)")
        p.add_argument("--media-type", choices=["IMAGE", "REELS", "STORIES"])
        p.add_argument("--wait-timeout", type=int, default=600, help="espera del procesamiento del vídeo (segundos)")
        p.add_argument("--dry-run", action="store_true")
        if with_at:
            p.add_argument("--at", required=True, help="ISO 8601")
            p.set_defaults(func=lambda ns: enqueue(ns, "instagram", "publish"))
        else:
            p.set_defaults(func=ig_publish)

    # ------------------------------ TikTok ------------------------------- #
    tt = platforms.add_parser("tiktok", aliases=["tt"], help="TikTok Display/Content Posting API")
    tt_sub = tt.add_subparsers(dest="action", required=True)

    p = tt_sub.add_parser("list", help="vídeos publicados por la cuenta")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--cursor")
    p.set_defaults(func=tt_list)

    p = tt_sub.add_parser("info", help="cuenta autenticada")
    p.set_defaults(func=tt_info)

    p = tt_sub.add_parser("creator-info", help="privacidades permitidas y duración máxima")
    p.set_defaults(func=tt_creator_info)

    p = tt_sub.add_parser("status", help="estado de una publicación")
    p.add_argument("publish_id")
    p.set_defaults(func=tt_status)

    for name, help_text, with_at in (
        ("publish", "inicia la subida/publicación", False),
        ("schedule", "pone en cola local y publica en la fecha indicada", True),
    ):
        p = tt_sub.add_parser(name, help=help_text)
        p.add_argument("--video-url", help="URL pública verificada del vídeo")
        p.add_argument("--file", help="archivo de vídeo local")
        p.add_argument("--title")
        p.add_argument(
            "--privacy",
            default=None,
            choices=["PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR", "SELF_ONLY"],
            help="por defecto: TIKTOK_PRIVACY_LEVEL o SELF_ONLY",
        )
        p.add_argument("--disable-comment", action="store_true")
        p.add_argument("--disable-duet", action="store_true")
        p.add_argument("--disable-stitch", action="store_true")
        p.add_argument("--video-cover-timestamp-ms", type=int)
        p.add_argument("--dry-run", action="store_true")
        if with_at:
            p.add_argument("--at", required=True, help="ISO 8601")
            p.set_defaults(func=lambda ns: enqueue(ns, "tiktok", "publish"))
        else:
            p.set_defaults(func=tt_publish)

    # ------------------------------- Cola -------------------------------- #
    queue = platforms.add_parser("queue", help="cola local para IG/TikTok")
    queue_sub = queue.add_subparsers(dest="action", required=True)
    p = queue_sub.add_parser("list", help="elementos en cola")
    p.set_defaults(func=queue_list)
    p = queue_sub.add_parser("cancel", help="cancela un elemento en espera")
    p.add_argument("queue_id")
    p.set_defaults(func=queue_cancel)
    p = queue_sub.add_parser("run", help="ejecuta los elementos vencidos")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=queue_run)

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    ns = parser.parse_args(argv)
    if getattr(ns, "env_file", None):
        load_env_file(ns.env_file)
    try:
        cmd(ns)
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as exc:  # noqa: BLE001 - sin traceback: el mensaje pasa por _redact (key=..., token, ...)
        # p. ej. googleapiclient.errors.HttpError (URL con key=<YT_API_KEY>), google.auth RefreshError/GoogleAuthError
        fail(f"{type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
