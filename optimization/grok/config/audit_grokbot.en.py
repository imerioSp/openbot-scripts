#!/usr/bin/env python3
"""Read-only audit of bots, skills, environment and repository of an agent box.

Checks:
  * bot profiles and settings (agents/*/profile.json, settings.json)
  * description consistency (language, timezone, availability, common rules, obsolete bots)
  * sidebar references (global settings.json) pointing to bots that do not exist
  * user skills (workflows/*/SKILL.md): frontmatter, duplicates, references to missing skills
  * system timezone and the timezone set for the user
  * disk space and sizes of cache/temporary folders
  * presence, version and authentication of the main CLIs
  * git repositories with unsaved changes or unpublished commits

It changes nothing and does not print full descriptions, emails or secrets.
Standard library only. Exit code 0, or 1 with --strict if there are warnings.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))

import importlib.util

_openbot_io_spec = importlib.util.spec_from_file_location(
    "openbot_io", str(Path(__file__).resolve().parents[3] / "common") + "/openbot_io.en.py"
)
assert _openbot_io_spec is not None
openbot_io = importlib.util.module_from_spec(_openbot_io_spec)
sys.modules["openbot_io"] = openbot_io
assert _openbot_io_spec is not None
assert _openbot_io_spec.loader is not None
_openbot_io_spec.loader.exec_module(openbot_io)
from openbot_io import write_output

# Default paths relative to the user's home (overridable with CLI options or environment variables).
_AGENT_DATA = os.environ.get("AGENT_DATA_DIR") or os.path.join("~", "agent-data")
DEFAULT_AGENTS_DIR = os.environ.get("AUDIT_AGENTS_DIR") or os.path.join(_AGENT_DATA, "agents")
DEFAULT_WORKFLOWS_DIR = os.environ.get("AUDIT_WORKFLOWS_DIR") or os.path.join(_AGENT_DATA, "workflows")
DEFAULT_SETTINGS_FILE = os.environ.get("AUDIT_SETTINGS_FILE") or os.path.join(_AGENT_DATA, "settings.json")
DEFAULT_WORKSPACE = os.environ.get("AUDIT_WORKSPACE") or os.getcwd()
DEFAULT_CLIS = ["python3", "node", "npm", "git", "gh", "ffmpeg", "ffprobe", "opencode", "uv", "curl", "jq"]
DEFAULT_CACHE_DIRS = [tempfile.gettempdir(), "~/.cache"]

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
SKILL_REF_RE = re.compile(r"skill\s+[`\u00ab\"']?([a-z0-9]+(?:-[a-z0-9]+)+)", re.IGNORECASE)


def run(cmd, timeout=20, cwd=None):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=cwd, check=False)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except FileNotFoundError:
        return 127, ""
    except subprocess.TimeoutExpired:
        return 124, "timeout"


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except FileNotFoundError:
        return None, "missing"
    except (OSError, ValueError) as e:
        return None, f"unreadable: {type(e).__name__}"


def dir_size(path: Path, max_entries=200000):
    total = 0
    seen = 0
    for root, _dirs, files in os.walk(path, onerror=lambda e: None):
        for f in files:
            seen += 1
            if seen > max_entries:
                return total, True
            try:
                total += os.lstat(os.path.join(root, f)).st_size
            except OSError:
                pass
    return total, False


def human(n):
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024


# ---------------------------------------------------------------- bots

# Non-sensitive settings.json keys of a bot that may appear in the report.
BOT_SETTINGS_ALLOWLIST = (
    "autoUpdateWhenIdle",
    "notifyOnAgentUpdates",
    "userTimeZone",
    "version",
    "theme",
    "language",
    "locale",
    "notificationsEnabled",
)


def _safe_settings(sett: dict) -> dict:
    """Keeps only allowlisted keys, so any tokens or secrets do not end up in the report."""
    return {k: sett[k] for k in BOT_SETTINGS_ALLOWLIST if k in sett}


def audit_agents(agents_dir: Path, settings_file: Path, rules: dict, known_skills: set):
    out: dict[str, Any] = {"agents_dir": str(agents_dir), "bots": [], "issues": [], "sidebar": {}}
    if not agents_dir.is_dir():
        out["issues"].append({"level": "error", "msg": f"bots folder not found: {agents_dir}"})
        return out, {}
    names: dict[str, list[str]] = {}
    ids: dict[str, str] = {}
    for d in sorted(p for p in agents_dir.iterdir() if p.is_dir()):
        prof, err = load_json(d / "profile.json")
        if prof is None:
            if err != "missing":
                out["issues"].append({"level": "error", "bot": d.name, "msg": f"profile.json {err}"})
            continue
        sett, serr = load_json(d / "settings.json")
        name = str(prof.get("name", "")).strip()
        desc = str(prof.get("description", "") or "")
        low = desc.lower()
        flags = {
            "lingua_italiana": "italiano" in low,
            "fuso": rules["timezone"].lower() in low,
            "disponibilita": rules["availability"].lower() in low,
            "script_condivisi": any(k in low for k in rules["scripts_keywords"]),
            "anti_catene": any(k in low for k in ("catena", "catene", "tra bot", "altri bot")),
            "modelli_free": "free" in low,
        }
        bot = {
            "id": d.name,
            "name": name,
            "title": prof.get("title", ""),
            "description_len": len(desc),
            "settings": _safe_settings(sett) if isinstance(sett, dict) else None,
            "settings_error": serr,
            "flags": flags,
        }
        out["bots"].append(bot)
        ids[d.name] = name
        names.setdefault(name.lower(), []).append(d.name)

        if not name:
            out["issues"].append({"level": "warn", "bot": d.name, "msg": "empty name"})
        if len(desc) < rules["min_description"]:
            out["issues"].append(
                {
                    "level": "warn",
                    "bot": name or d.name,
                    "msg": f"description too short or not useful ({len(desc)} characters)",
                }
            )
            continue
        for key, label in (
            ("lingua_italiana", "does not state it speaks Italian"),
            ("fuso", f"does not mention timezone {rules['timezone']}"),
            ("disponibilita", f"does not mention availability '{rules['availability']}'"),
        ):
            if not flags[key]:
                out["issues"].append({"level": "warn", "bot": name, "msg": label})
        if not flags["script_condivisi"]:
            out["issues"].append(
                {"level": "info", "bot": name, "msg": "does not mention shared Python scripts / openbot-scripts"}
            )
        if not flags["modelli_free"]:
            out["issues"].append({"level": "info", "bot": name, "msg": "does not mention free models"})
        for marker in rules["obsolete_markers"]:
            if marker.lower() in low:
                out["issues"].append({"level": "warn", "bot": name, "msg": f"seems obsolete (contains '{marker}')"})
                break
        for ref in SKILL_REF_RE.findall(desc):
            if known_skills and ref.lower() not in known_skills:
                out["issues"].append(
                    {"level": "info", "bot": name, "msg": f"cites a skill not found among user skills: {ref}"}
                )

    for n, lst in names.items():
        if n and len(lst) > 1:
            out["issues"].append({"level": "warn", "msg": f"duplicate bot name '{n}': {', '.join(lst)}"})

    g, gerr = load_json(settings_file)
    if isinstance(g, dict):
        out["user_timezone"] = g.get("userTimeZone")
        sections = g.get("sidebarSections") or []
        placed = set()
        for s in sections:
            for aid in s.get("agentIds") or []:
                placed.add(aid)
                if aid not in ids:
                    out["issues"].append(
                        {
                            "level": "warn",
                            "msg": f"sidebar, section '{s.get('name')}': id {aid} without local bot",
                        }
                    )
        for aid in g.get("pinnedAgentIds") or []:
            if aid not in ids:
                out["issues"].append({"level": "warn", "msg": f"pinned bot {aid} without local bot"})
        unplaced = [
            f"{n} ({i})" for i, n in ids.items() if i not in placed and i not in (g.get("pinnedAgentIds") or [])
        ]
        out["sidebar"] = {
            "sections": {s.get("name"): len(s.get("agentIds") or []) for s in sections},
            "pinned": [ids.get(a, a) for a in g.get("pinnedAgentIds") or []],
            "not_in_sections_or_pinned": sorted(unplaced),
        }
        out["global_settings"] = {k: g.get(k) for k in ("autoUpdateWhenIdle", "userTimeZone", "version") if k in g}
    elif gerr:
        out["issues"].append({"level": "info", "msg": f"global settings {gerr}: {settings_file}"})
    return out, ids


# ---------------------------------------------------------------- skills
def parse_frontmatter(text):
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None
    data = {}
    key = None
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if mm:
            key = mm.group(1)
            val = mm.group(2).strip()
            data[key] = "" if val in (">", ">-", "|", "|-") else val.strip("\"'")
        elif key and line.startswith((" ", "\t")):
            data[key] = (data[key] + " " + line.strip()).strip()
    return data


def audit_skills(workflows_dir: Path, managed_names: set):
    out: dict[str, Any] = {"workflows_dir": str(workflows_dir), "skills": [], "issues": []}
    if not workflows_dir.is_dir():
        out["issues"].append({"level": "info", "msg": f"skills folder not found: {workflows_dir}"})
        return out, set()
    seen: dict[str, list[str]] = {}
    names = set()
    for d in sorted(p for p in workflows_dir.iterdir() if p.is_dir()):
        f = None
        for candidate in ("SKILL.md", "SKILL.it.md", "SKILL.en.md"):
            cand = d / candidate
            if cand.is_file():
                f = cand
                break
        if f is None:
            out["issues"].append({"level": "warn", "skill": d.name, "msg": "SKILL.md missing"})
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        fm = parse_frontmatter(text)
        item = {"dir": d.name, "files": sorted(x.name for x in d.iterdir()), "bytes": len(text.encode())}
        if fm is None:
            out["issues"].append({"level": "warn", "skill": d.name, "msg": "YAML frontmatter missing"})
        else:
            item["name"] = fm.get("name", "")
            item["has_description"] = bool(fm.get("description"))
            if not fm.get("name"):
                out["issues"].append({"level": "warn", "skill": d.name, "msg": "name field missing"})
            if not fm.get("description"):
                out["issues"].append({"level": "warn", "skill": d.name, "msg": "description field missing"})
        names.add(d.name.lower())
        if fm and fm.get("name"):
            names.add(fm["name"].lower())
        h = re.sub(r"\s+", " ", text).strip()
        seen.setdefault(h, []).append(d.name)
        out["skills"].append(item)
        fm_match = FRONTMATTER_RE.match(text)
        body = text[fm_match.end() :] if fm is not None and fm_match is not None else text
        item["_body"] = body
    for lst in seen.values():
        if len(lst) > 1:
            out["issues"].append({"level": "warn", "msg": f"duplicate skills (same content): {', '.join(lst)}"})
    all_known = names | managed_names
    for item in out["skills"]:
        body = item.pop("_body", "")
        for ref in SKILL_REF_RE.findall(body):
            if ref.lower() not in all_known:
                out["issues"].append(
                    {"level": "info", "skill": item["dir"], "msg": f"reference to skill not found: {ref}"}
                )
    return out, names


def managed_skill_names(paths):
    names = set()
    for p in paths:
        p = Path(os.path.expanduser(p))
        if p.is_dir():
            for d in p.iterdir():
                if d.is_dir():
                    names.add(d.name.lower())
    return names


# ---------------------------------------------------------------- environment
def system_timezone():
    info = {}
    tzf = Path("/etc/timezone")
    if tzf.is_file():
        info["etc_timezone"] = tzf.read_text().strip()
    lt = Path("/etc/localtime")
    if lt.is_symlink():
        target = os.readlink(lt)
        if "zoneinfo/" in target:
            info["localtime"] = target.split("zoneinfo/", 1)[1]
    if shutil.which("timedatectl"):
        rc, o = run(["timedatectl", "show", "-p", "Timezone", "--value"])
        if rc == 0 and o.strip():
            info["timedatectl"] = o.strip()
    rc, o = run(["date", "+%Z %z"])
    info["date"] = o.strip()
    if os.environ.get("TZ"):
        info["TZ_env"] = os.environ["TZ"]
    return info


def audit_env(args, user_tz):
    out: dict[str, Any] = {"issues": []}
    tz = system_timezone()
    out["timezone"] = tz
    detected = tz.get("etc_timezone") or tz.get("localtime") or tz.get("timedatectl")
    out["timezone_detected"] = detected
    if args.expected_timezone:
        if detected and detected != args.expected_timezone:
            out["issues"].append(
                {"level": "warn", "msg": f"system timezone {detected}, expected {args.expected_timezone}"}
            )
        if user_tz and user_tz != args.expected_timezone:
            out["issues"].append(
                {"level": "warn", "msg": f"user timezone set to {user_tz}, expected {args.expected_timezone}"}
            )

    disks = []
    for p in args.disk_path:
        try:
            u = shutil.disk_usage(p)
            pct = round(u.used / u.total * 100, 1)
            disks.append(
                {"path": p, "total": human(u.total), "used": human(u.used), "free": human(u.free), "used_pct": pct}
            )
            if pct >= args.disk_warn_pct:
                out["issues"].append({"level": "warn", "msg": f"disk {p} used at {pct}%"})
        except OSError:
            out["issues"].append({"level": "info", "msg": f"unreadable disk path: {p}"})
    out["disks"] = disks

    caches = []
    for c in args.cache_dir:
        p = Path(os.path.expanduser(c))
        if p.is_dir():
            size, partial = dir_size(p)
            caches.append({"path": str(p), "size": human(size), "bytes": size, "partial": partial})
            if size >= args.cache_warn_mb * 1024 * 1024:
                out["issues"].append({"level": "info", "msg": f"large cache/temp folders: {p} ({human(size)})"})
    out["caches"] = caches

    clis = []
    for c in args.cli:
        path = shutil.which(c)
        entry = {"cli": c, "found": bool(path)}
        if path:
            rc, o = run([c, "--version"])
            entry["version"] = o.strip().splitlines()[0][:120] if o.strip() else None
        else:
            lvl = "warn" if c in args.required_cli else "info"
            out["issues"].append({"level": lvl, "msg": f"CLI not found: {c}"})
        clis.append(entry)
    out["clis"] = clis

    if shutil.which("gh") and not args.skip_gh_auth:
        rc, o = run(["gh", "auth", "status"], timeout=30)
        acct = re.search(r"account (\S+)", o)
        out["gh_auth"] = {"logged_in": rc == 0, "account": acct.group(1) if acct else None}
        if rc != 0:
            out["issues"].append({"level": "warn", "msg": "gh not authenticated"})
    return out


def audit_repos(workspace: Path):
    out: dict[str, Any] = {"workspace": str(workspace), "repos": [], "issues": []}
    if not workspace.is_dir():
        out["issues"].append({"level": "info", "msg": f"workspace not found: {workspace}"})
        return out
    candidates = [workspace] + sorted(p for p in workspace.iterdir() if p.is_dir())
    for d in candidates:
        if not (d / ".git").exists():
            continue
        rc, st = run(["git", "status", "--porcelain"], cwd=d)
        dirty = len([l for l in st.splitlines() if l.strip()]) if rc == 0 else None
        rc2, br = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=d)
        branch = br.strip() if rc2 == 0 else None
        rc3, ab = run(["git", "rev-list", "--left-right", "--count", "@{u}...HEAD"], cwd=d)
        behind = ahead = None
        if rc3 == 0 and len(ab.split()) == 2:
            behind, ahead = (int(x) for x in ab.split())
        repo = {
            "repo": d.name if d != workspace else ".",
            "branch": branch,
            "dirty": dirty,
            "behind": behind,
            "ahead": ahead,
            "upstream": rc3 == 0,
        }
        out["repos"].append(repo)
        if dirty:
            out["issues"].append({"level": "warn", "msg": f"repo {repo['repo']} with {dirty} unsaved changes"})
        if ahead:
            out["issues"].append({"level": "info", "msg": f"repo {repo['repo']} with {ahead} unpublished commits"})
    out["repo_count"] = len(out["repos"])
    return out


# ---------------------------------------------------------------- output
def render_text(rep):
    L = []
    a = rep["agents"]
    L.append(f"== Bots ({len(a['bots'])}) ==")
    for b in a["bots"]:
        f = b["flags"]
        marks = "".join(
            "+" if f[k] else "-"
            for k in ("lingua_italiana", "fuso", "disponibilita", "script_condivisi", "anti_catene", "modelli_free")
        )
        L.append(f"  {b['name']:<20} {b['id']}  desc={b['description_len']:>5}  [{marks}]")
    L.append("  legend [ ]: Italian, timezone, availability, shared scripts, anti-chains, free models")
    if a.get("sidebar"):
        L.append(f"  sections: {a['sidebar'].get('sections')}  pinned: {a['sidebar'].get('pinned')}")
        if a["sidebar"].get("not_in_sections_or_pinned"):
            L.append(f"  outside sections and pinned: {', '.join(a['sidebar']['not_in_sections_or_pinned'])}")
    s = rep["skills"]
    L.append(f"== User skills ({len(s['skills'])}) ==")
    for k in s["skills"]:
        L.append(f"  {k['dir']}  files={','.join(k['files'])}")
    e = rep["environment"]
    L.append("== Environment ==")
    L.append(
        f"  system timezone: {e.get('timezone_detected')} ({e['timezone'].get('date')}); user timezone: {a.get('user_timezone')}"
    )
    for d in e["disks"]:
        L.append(f"  disk {d['path']}: {d['used']} / {d['total']} ({d['used_pct']}%), free {d['free']}")
    for c in e["caches"]:
        L.append(f"  cache {c['path']}: {c['size']}")
    L.append(
        "  CLI: "
        + ", ".join(
            f"{c['cli']}={c.get('version') or 'OK'}" if c["found"] else f"{c['cli']}=MISSING" for c in e["clis"]
        )
    )
    if "gh_auth" in e:
        L.append(
            f"  gh auth: {'ok' if e['gh_auth']['logged_in'] else 'NOT authenticated'} {e['gh_auth'].get('account') or ''}".rstrip()
        )
    r = rep["repos"]
    L.append(f"== Repositories ({r.get('repo_count', 0)}) ==")
    for x in r["repos"]:
        if x["dirty"] or x["ahead"] or (x["behind"] or 0) > 0:
            L.append(f"  {x['repo']} [{x['branch']}] dirty={x['dirty']} ahead={x['ahead']} behind={x['behind']}")
    issues = rep["issues"]
    L.append(f"== Findings ({len(issues)}) ==")
    order = {"error": 0, "warn": 1, "info": 2}
    for i in sorted(issues, key=lambda x: order.get(x["level"], 3)):
        who = i.get("bot") or i.get("skill")
        L.append(f"  [{i['level']}] " + (f"{who}: " if who else "") + i["msg"])
    return "\n".join(L)


def build_parser():
    p = argparse.ArgumentParser(description="Read-only audit of bots, skills, environment and repositories.")
    p.add_argument("--agents-dir", default=DEFAULT_AGENTS_DIR, help="folder containing <id>/profile.json")
    p.add_argument("--workflows-dir", default=DEFAULT_WORKFLOWS_DIR, help="folder containing <skill>/SKILL.md")
    p.add_argument(
        "--settings-file", default=DEFAULT_SETTINGS_FILE, help="global settings.json (user timezone, sidebar)"
    )
    p.add_argument(
        "--managed-skills-dir",
        action="append",
        default=None,
        help="managed/plugin skill folders, used only to check references (repeatable)",
    )
    p.add_argument("--workspace", default=DEFAULT_WORKSPACE, help="folder with the git repositories to check")
    p.add_argument("--expected-timezone", default="Europe/Rome", help="expected timezone ('' to skip the check)")
    p.add_argument("--language-availability", default="18:00", help="expected availability text in descriptions")
    p.add_argument("--min-description", type=int, default=80, help="minimum useful description length")
    p.add_argument(
        "--obsolete-marker", action="append", default=None, help="text indicating an obsolete/merged bot (repeatable)"
    )
    p.add_argument("--disk-path", action="append", default=None, help="path to measure the disk for (repeatable)")
    p.add_argument("--disk-warn-pct", type=float, default=85.0)
    p.add_argument("--cache-dir", action="append", default=None, help="cache/temporary folder to measure (repeatable)")
    p.add_argument("--cache-warn-mb", type=float, default=1024.0)
    p.add_argument("--cli", action="append", default=None, help="CLI to verify (repeatable)")
    p.add_argument("--required-cli", action="append", default=None, help="CLI whose absence is a warning (repeatable)")
    p.add_argument("--skip-gh-auth", action="store_true", help="do not check gh auth status")
    p.add_argument("--skip-repos", action="store_true")
    p.add_argument("--json", action="store_true", help="JSON output")
    p.add_argument("--output", help="also write the report to a file")
    p.add_argument("--strict", action="store_true", help="exit code 1 if there are warnings or errors")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    args.disk_path = args.disk_path or ["/", args.workspace]
    args.cache_dir = args.cache_dir or DEFAULT_CACHE_DIRS
    args.cli = args.cli or DEFAULT_CLIS
    args.required_cli = args.required_cli or ["python3", "git"]
    markers = args.obsolete_marker or ["UNITO A", "non prendo lavori nuovi"]
    managed = managed_skill_names(args.managed_skills_dir or [])

    skills, skill_names = audit_skills(Path(os.path.expanduser(args.workflows_dir)), managed)
    rules = {
        "timezone": args.expected_timezone or "Europe/Rome",
        "availability": args.language_availability,
        "min_description": args.min_description,
        "obsolete_markers": markers,
        "scripts_keywords": (
            "script-python-condivisi",
            "openbot-scripts",
            "script python condivisi",
            "script condivisi",
        ),
    }
    agents, _ = audit_agents(
        Path(os.path.expanduser(args.agents_dir)),
        Path(os.path.expanduser(args.settings_file)),
        rules,
        skill_names | managed,
    )
    env = audit_env(args, agents.get("user_timezone"))
    repos = (
        {"workspace": args.workspace, "repos": [], "issues": []}
        if args.skip_repos
        else audit_repos(Path(os.path.expanduser(args.workspace)))
    )

    issues = []
    for section, data in (("agents", agents), ("skills", skills), ("environment", env), ("repos", repos)):
        for i in data["issues"]:
            issues.append({"section": section, **i})
    rep = {
        "agents": agents,
        "skills": skills,
        "environment": env,
        "repos": repos,
        "issues": issues,
        "summary": {lvl: sum(1 for i in issues if i["level"] == lvl) for lvl in ("error", "warn", "info")},
    }
    text = json.dumps(rep, ensure_ascii=False, indent=2) if args.json else render_text(rep)
    print(text)
    if args.output:
        try:
            write_output(text, args.output)
        except OSError as exc:
            print(f"error: cannot write {args.output}: {exc.strerror or exc}", file=sys.stderr)
            return 2
    if args.strict and (rep["summary"]["warn"] or rep["summary"]["error"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
