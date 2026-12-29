#!/usr/bin/env python3
"""hermes-agent-Skript: Skills/Trigger/Output-Patterns für neue Scripts.
Extrahiert das Skills/Trigger/Output-Modell aus bestehenden Agent-Patterns, um neue
wiederverwendbare Scripts zu strukturieren und Code-Duplikationen zu reduzieren (geschätzte Ersparnis 20-30% der Entwicklungszeit)."""

import os
import sys
from datetime import datetime
from typing import Any

AGENT_DIR = os.environ.get("OPENBOT_AGENT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR") or os.path.join(os.path.expanduser("~"), "OpenBot", "Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


def extract_hermes_patterns() -> dict[str, Any]:
    """Extrahiert Skills/Trigger/Output-Patterns aus bestehenden Agenten."""
    patterns: dict[str, Any] = {
        "skills": [],
        "triggers": [],
        "output_templates": [],
        "notes": "Patterns aus OpenBot-Agenten extrapoliert zur agentenübergreifenden Wiederverwendung",
    }

    # Look for skill files in shared scripts (layout: optimization/grok/skills, optimization/openbot/scripts)
    scripts_dir = os.path.join(SHARED_DIR, "openbot-scripts")
    if not os.path.exists(scripts_dir):
        patterns["note"] = "Script-Verzeichnis nicht gefunden"
        return patterns

    skill_dirs = [
        os.path.join(scripts_dir, "optimization", "grok", "skills"),
        os.path.join(scripts_dir, "optimization", "openbot", "scripts"),
    ]
    for item_dir in skill_dirs:
        if not os.path.isdir(item_dir):
            continue
        for item in os.listdir(item_dir):
            item_path = os.path.join(item_dir, item)
            if not os.path.isdir(item_path):
                continue

            skill_md = None
            for candidate in ("SKILL.it.md", "SKILL.md", "SKILL.en.md"):
                cand = os.path.join(item_path, candidate)
                if os.path.exists(cand):
                    skill_md = cand
                    break
            if skill_md:
                try:
                    with open(skill_md, "r", encoding="utf-8") as f:
                        content = f.read()

                    # Extract basic info from the skill file
                    skill_entry = {
                        "name": item,
                        "has_skill_md": True,
                        "content_preview": content[:100] + "..." if len(content) > 100 else content,
                    }
                    patterns["skills"].append(skill_entry)
                except (OSError, UnicodeError) as e:
                    patterns["skills"].append({"name": item, "has_skill_md": True, "error": str(e)})

            # Check for trigger references in Python files
            py_files = [f for f in os.listdir(item_path) if f.endswith(".py")]
        for py_file in py_files:
            py_path = os.path.join(item_path, py_file)
            try:
                with open(py_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Look for routine/trigger patterns
                if "run_routine" in content or "routine" in content.lower():
                    trigger_entry = {
                        "script": item,
                        "file": py_file,
                        "has_routine_trigger": True,
                        "trigger_preview": content[:80] + "..." if len(content) > 80 else content,
                    }
                    patterns["triggers"].append(trigger_entry)
            except (OSError, UnicodeError) as e:
                patterns["triggers"].append({"script": item, "file": py_file, "error": str(e)})

    return patterns


def generate_output_template(patterns: dict) -> str:
    """Erzeugt ein wiederverwendbares Output-Template aus den extrahierten Patterns."""
    lines = [
        "=== Hermes Agent: Skills/Trigger/Output-Patterns ===",
        f"Extraktionsdatum: {RUN_DATE}",
        "",
        "Gefundene Skills:",
    ]

    for skill in patterns.get("skills", []):
        lines.append(f"  - {skill.get('name', 'unknown')}")

    lines.append("")
    lines.append("Gefundene Trigger:")
    for trigger in patterns.get("triggers", []):
        lines.append(f"  - {trigger.get('script', 'unknown')}/{trigger.get('file', 'unknown')}")

    lines.append("")
    lines.append("Generisches Output-Template:")
    lines.append("  - Script-ID: <eindeutige-id>")
    lines.append("  - Name: <beschreibender-name>")
    lines.append("  - Routine: openbot.run_routine <routine-name>")
    lines.append("  - Output-Format: JSON mit Zeitstempel, Ergebnis, Metriken")
    lines.append("  - Mem0-Tracking: add_memory mit Budget-Tracking")

    return "\n".join(lines)


def main():
    """Führt die Hermes-Agent-Pattern-Extraktion aus."""
    print("=== Hermes-Agent: Skills/Trigger/Output-Patterns ===")
    print(f"Laufdatum: {RUN_DATE}")
    print()

    # Patterns extrahieren
    patterns = extract_hermes_patterns()

    print(f"Gefundene Skills: {len(patterns.get('skills', []))}")
    for skill in patterns.get("skills", []):
        name = skill.get("name", "unknown")
        preview = skill.get("content_preview", "")[:60]
        print(f"  - {name}: {preview}")

    print(f"\nGefundene Trigger: {len(patterns.get('triggers', []))}")
    for trigger in patterns.get("triggers", []):
        script = trigger.get("script", "unknown")
        fname = trigger.get("file", "unknown")
        print(f"  - {script}/{fname}")

    # Output-Template generieren
    print()
    print(generate_output_template(patterns))

    # Ergebnis speichern
    output_path = os.path.join(AGENT_DIR, f".last-hermes-{RUN_DATE}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Skills found: {len(patterns.get('skills', []))}\n")
        f.write(f"Triggers found: {len(patterns.get('triggers', []))}\n")
        f.write(generate_output_template(patterns))
        f.write("\n")

    print(f"\nErgebnis gespeichert in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: hermes/skills-patterns.py [-h]")
        print("usage: hermes/skills-patterns.py [-h]")
        raise SystemExit(0)
    main()
