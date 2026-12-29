#!/usr/bin/env python3
"""Genera website/skills-data.json dai file SKILL.<lang>.md del repository.

Nessuna dipendenza esterna: usa solo la libreria standard (Python 3.10+).

Cosa legge
    optimization/grok/skills/<slug>/SKILL.<lang>.md
    optimization/openbot/skill/<slug>/SKILL.<lang>.md
    optimization/openbot/scripts/<slug>/SKILL.<lang>.md

Il frontmatter e' YAML semplice; lo script supporta i casi presenti nel repo:

- valore su una riga:  description: "testo"
- valore su piu' righe, anche non indentate (apre la virgoletta e chiude piu' avanti)
- blocco folded:       description: >-
                         testo su piu' righe

La descrizione pubblica e' il campo `description`; lo slug della cartella e'
l'identificatore usato dal sito. Il gruppo si ricava dal path:
optimization/grok/skills -> grok, optimization/openbot/skill e
optimization/openbot/scripts -> openbot.

Il file ha una sezione per lingua, con slug, group, path e la descrizione di
quella lingua: nessuna descrizione ripetuta sei volte, quindi il JSON resta
compatto (circa 400 KB, 942 voci).

Output deterministico: lingue in ordine fisso, skill ordinate per gruppo e
slug, JSON indentato di 2 spazi, UTF-8, newline finale. Eseguire due volte di
fila produce lo stesso file byte per byte.

Prima di scrivere, lo script valida tutte le lingue: ogni skill deve avere una
descrizione per ognuna delle 6 lingue e nessuna lingua puo' restare vuota. In
caso di errore non tocca il file esistente, stampa i problemi su stderr ed esce
con codice 1. Le skill saltate (senza descrizione o con slug duplicato) sono
elencate su stderr. La scrittura e' atomica: file temporaneo nella stessa
cartella e poi os.replace sul file di destinazione.

Uso
    python3 website/generate_skills_data.py
    python3 website/generate_skills_data.py --repo . --out website/skills-data.json

Il file generato va committato: il sito lo legge con fetch, senza build step.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path
from typing import NamedTuple

LANGS = ("it", "en", "fr", "es", "de", "pt")

# (radice, gruppo, prefisso path da tenere nel JSON)
ROOTS = (
    ("optimization/openbot/skill", "openbot", "optimization/openbot/skill/"),
    ("optimization/openbot/scripts", "openbot", "optimization/openbot/scripts/"),
    ("optimization/grok/skills", "grok", "optimization/grok/skills/"),
)

GROUP_ORDER = {"grok": 0, "openbot": 1}


def read_lines(path: Path) -> list[str]:
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]
    return raw.decode("utf-8").replace("\r\n", "\n").split("\n")


def clean_quotes(value: str) -> str:
    """Toglie le virgolette YAML di apertura/chiusura, anche se il valore e' su piu' righe."""
    value = value.strip()
    if value.startswith('"'):
        value = value[1:]
        value = value.removesuffix('"')
    elif value.startswith("'"):
        value = value[1:]
        value = value.removesuffix("'")
    return value.strip()


def frontmatter(lines: list[str]) -> dict[str, str]:
    """Estrae il frontmatter YAML semplice (mapping chiave: valore).

    Gestisce il valore su una riga, su piu' righe (anche non indentate, come
    in alcuni file del repo) e i blocchi YAML ">", ">-", "|".
    """
    idx = 0
    end = len(lines)
    if lines and lines[0].strip() == "---":
        idx = 1
        for i in range(1, min(len(lines), 60)):
            if lines[i].strip() == "---":
                end = i
                break
        else:
            return {}
    # Altrimenti (file senza fence) si leggono le prime righe "chiave: valore".

    data: dict[str, str] = {}
    key: str | None = None
    buf: list[str] = []
    continued = False  # il valore in corso e' ancora aperto su altre righe

    def flush() -> None:
        nonlocal key, buf, continued
        if key is None:
            return
        value = clean_quotes(" ".join(part.strip() for part in buf if part.strip()))
        data[key] = value
        key, buf, continued = None, [], False

    def open_key(line: str) -> bool:
        """Legge una nuova chiave; ritorna False se la riga e' un'altra cosa."""
        nonlocal key, buf, continued
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", line)
        if not m:
            return False
        key, value = m.group(1), m.group(2).strip()
        buf = [] if value in (">", ">-", "|", "|-") or value == "" else [value]
        continued = bool(buf) and not clean_quotes(buf[0]).endswith(('"', "'")) and value not in (">", ">-", "|", "|-")
        # valore tra virgolette su una riga sola: gia' chiuso
        if buf and clean_quotes(buf[0]):
            v = clean_quotes(buf[0])
            continued = not (
                buf[0].strip().startswith(('"', "'")) and buf[0].strip().endswith(('"', "'")) and len(v) > 0
            )
        return True

    for line in lines[idx:end]:
        indented = line[:1] in (" ", "\t")
        if key is not None and (indented or (continued and not open_key_probe(line))):
            buf.append(line.strip())
            continue
        if key is not None:
            flush()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        open_key(line)
    flush()
    return data


def open_key_probe(line: str) -> bool:
    """True se la riga inizia una nuova chiave del frontmatter."""
    return bool(re.match(r"^[A-Za-z_][A-Za-z0-9_-]*:\s", line))


def group_of(rel: str) -> str:
    if rel.startswith("optimization/grok/"):
        return "grok"
    return "openbot"


# Deriva un ruolo dalla descrizione (inglese) e dallo slug. Regole deterministiche:
# prima corrispondenza vince. Chiave neutra; le etichette localizzate stanno nel sito.
ROLE_RULES = [
    (
        "security",
        [
            "vulnerab",
            "rls",
            "row level",
            "secret",
            "credential",
            "xss",
            "csrf",
            "injection",
            "hardening",
            "red team",
            "pentest",
            "security audit",
            "security review",
        ],
    ),
    (
        "legal",
        [
            "gdpr",
            "privacy policy",
            "legal notice",
            "compliance checklist",
            "cookie consent",
            "terms of service",
            "terms and conditions",
            "consent banner",
            "dsa",
            "normativa",
        ],
    ),
    ("seo", ["seo ", "seo,", "serp", "sitemap", "schema.org", "indexing", "meta tag", "backlink", "search console"]),
    (
        "qa",
        [
            "test",
            "qa ",
            "code review",
            "e2e",
            "playwright",
            "smoke test",
            "regression",
            "bug",
            "acceptance check",
            "fact-check",
            "fact check",
        ],
    ),
    (
        "frontend",
        [
            "frontend",
            " ui ",
            " ux ",
            "css",
            "html",
            "accessib",
            "a11y",
            "layout",
            "design",
            "figma",
            "landing page",
            "responsive",
        ],
    ),
    (
        "backend",
        [
            "backend",
            " api ",
            "database",
            " sql",
            "supabase",
            "vercel",
            "deploy",
            "infrastr",
            "server",
            "webhook",
            "endpoint",
            "cloudflare",
            "docker",
            "dns",
        ],
    ),
    ("data", ["analytic", "dashboard", "report", "duckdb", "csv", "metric", "kpi", "trend", "chart", "dataset"]),
    (
        "content",
        [
            "newsletter",
            "article",
            "blog post",
            "video",
            "music",
            "lyric",
            "social post",
            "youtube",
            "tiktok",
            "transcri",
            "translat",
            "copywriting",
        ],
    ),
    ("automation", ["routine", "workflow", "cron", "automat", "orchestrat", "agent", "bot", "telegram", "schedule"]),
    (
        "business",
        ["business case", "monetiz", "pricing", "revenue", "growth", "sales funnel", "marketing", "go-to-market"],
    ),
]


def derive_role(slug: str, description: str) -> str:
    hay = f" {slug.replace('-', ' ')} {description.lower()} "
    # normalize punctuation lightly
    hay = hay.replace("(", " ").replace(")", " ").replace("/", " ")
    for role, keywords in ROLE_RULES:
        for kw in keywords:
            if kw in hay:
                return role
    return "general"


def git_log_dates(repo: Path, path: Path) -> tuple[str, str]:
    """Restituisce (data_prima_commit, data_ultimo_commit) per un percorso.
    Usa solo la libreria standard: 'git log --format=%ai'.
    Restituisce ('', '') se non si riesce a ottenere i dati.
    """
    try:
        rel = str(path.relative_to(repo))
        # data del primo commit che ha toccato questo percorso
        first = run_git(repo, "log", "--format=%ai", "--follow", "--", rel)
        first_date = first.strip().split()[0] if first else ""
        # data dell'ultimo commit che ha toccato questo percorso
        last = run_git(repo, "log", "--format=%ai", "--follow", "--", rel)
        last_date = last.strip().split()[0] if last else ""
        return first_date, last_date
    except (OSError, ValueError):
        return "", ""


def run_git(repo: Path, *args: str) -> str:
    import subprocess  # allowed: stdlib, no external deps

    try:
        result = subprocess.run(["git", *args], cwd=str(repo), capture_output=True, text=True, timeout=30, check=False)
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
        return ""
    except (OSError, subprocess.SubprocessError):
        return ""


class CollectResult(NamedTuple):
    data: dict[str, list[dict[str, str]]]
    skipped: list[str]


def collect(repo: Path) -> CollectResult:
    entries: list[dict[str, str]] = []
    seen: dict[str, str] = {}
    skipped: list[str] = []

    for root, _group, prefix in ROOTS:
        base = repo / root
        if not base.is_dir():
            continue
        for skill_dir in sorted(p for p in base.iterdir() if p.is_dir()):
            slug = skill_dir.name
            rel_path = prefix + slug + "/"
            skill_files = [skill_dir / f"SKILL.{lang}.md" for lang in LANGS]
            # Solo le cartelle con almeno un SKILL.<lang>.md sono skill: le
            # altre (documentazione di script, template) non vanno segnalate.
            if not any(f.is_file() for f in skill_files):
                continue
            entry: dict[str, str] = {"slug": slug, "path": rel_path}
            # Datei from git log
            entry["created"], entry["updated"] = git_log_dates(repo, skill_dir)
            read_errors: list[str] = []
            for lang in LANGS:
                file = skill_dir / f"SKILL.{lang}.md"
                if not file.is_file():
                    continue
                try:
                    fm = frontmatter(read_lines(file))
                except (OSError, UnicodeDecodeError) as exc:
                    read_errors.append(f"SKILL.{lang}.md: {exc}")
                    continue
                description = re.sub(r"\s+", " ", fm.get("description") or "").strip()
                if description:
                    entry[lang] = description
                else:
                    read_errors.append(f"SKILL.{lang}.md: descrizione mancante")
            if not any(lang in entry for lang in LANGS):  # nessuna descrizione pubblicabile
                reason = "; ".join(read_errors) if read_errors else "nessuna descrizione"
                skipped.append(f"{rel_path} (nessuna descrizione: {reason})")
                continue
            if slug in seen:
                skipped.append(f"{rel_path} (slug duplicato, gia' letto da {seen[slug]})")
                continue
            seen[slug] = rel_path
            entry["group"] = group_of(entry["path"])
            # ruolo derivato dalla descrizione inglese (fallback: prima disponibile) + slug
            role_source = entry.get("en") or next((entry[l] for l in LANGS if l in entry), "")
            entry["role"] = derive_role(slug, role_source)
            entries.append(entry)

    # Per ogni lingua solo la descrizione di quella lingua: il file resta
    # compatto (una voce per skill e lingua, nessuna descrizione ripetuta).
    out: dict[str, list[dict[str, str]]] = {}
    for lang in LANGS:
        items = []
        for s in entries:
            if lang not in s:
                continue
            item: dict[str, str] = {"slug": s["slug"], "group": s["group"], "path": s["path"], lang: s[lang]}
            # Mantieni created/updated se presenti
            if "created" in s:
                item["created"] = s["created"]
            if "updated" in s:
                item["updated"] = s["updated"]
            if "role" in s:
                item["role"] = s["role"]
            items.append(item)
        items.sort(key=lambda s: (GROUP_ORDER.get(s["group"], 9), s["slug"]))
        out[lang] = items
    return CollectResult(data={"languages": list(LANGS), **out}, skipped=skipped)


def validate(data: dict[str, list[dict[str, str]]]) -> list[str]:
    """Controlla tutte le lingue prima della scrittura.

    Segnala una lingua senza voci e ogni skill che non ha la descrizione in
    tutte le lingue previste. Ritorna l'elenco dei problemi (vuoto se valido).
    """
    issues: list[str] = []
    slugs_by_lang: dict[str, set[str]] = {}
    for lang in LANGS:
        items = data.get(lang) or []
        if not items:
            issues.append(f"lingua '{lang}': nessuna skill trovata")
        slugs_by_lang[lang] = {item.get("slug", "") for item in items}
    all_slugs = sorted(set().union(*slugs_by_lang.values())) if slugs_by_lang else []
    for slug in all_slugs:
        missing = [lang for lang in LANGS if slug not in slugs_by_lang[lang]]
        if missing:
            issues.append(f"skill '{slug}': descrizione mancante in " + ", ".join(missing))
    return issues


def atomic_write(path: Path, text: str) -> None:
    """Scrive su un file temporaneo nella stessa cartella e poi sostituisce con os.replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        mode = stat.S_IMODE(path.stat().st_mode)
    except OSError:
        mode = None
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        if mode is not None:
            os.chmod(tmp_path, mode)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            tmp_path.unlink()
        except OSError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Genera website/skills-data.json dai SKILL.<lang>.md")
    parser.add_argument("--repo", default=".", help="Cartella del repository (default:cwd)")
    parser.add_argument(
        "--out", default=None, help="Path del JSON da scrivere (default: <repo>/website/skills-data.json)"
    )
    args = parser.parse_args(argv)

    repo = Path(args.repo).resolve()
    out_path = Path(args.out) if args.out else repo / "website" / "skills-data.json"

    result = collect(repo)
    for item in result.skipped:
        print(f"Skill saltata: {item}", file=sys.stderr)

    issues = validate(result.data)
    if issues:
        for issue in issues:
            print(f"Errore: {issue}", file=sys.stderr)
        print(f"Validazione fallita ({len(issues)} problemi): {out_path} non modificato.", file=sys.stderr)
        return 1

    text = json.dumps(result.data, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    atomic_write(out_path, text)

    counts = {lang: len(result.data.get(lang, [])) for lang in LANGS}
    print(f"{out_path}: " + ", ".join(f"{lang}={counts[lang]}" for lang in LANGS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
