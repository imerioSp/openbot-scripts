#!/usr/bin/env python3
"""Script hermes-agent : patterns skills/trigger/output pour nouveaux scripts.
Extrait le modèle skills/trigger/output des patterns d'agents existants pour structurer
de nouveaux scripts réutilisables, réduisant les duplications de code (économie estimée 20-30% du temps de développement)."""

import os
import sys
from datetime import datetime
from typing import Any

AGENT_DIR = os.environ.get("OPENBOT_AGENT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR") or os.path.join(os.path.expanduser("~"), "OpenBot", "Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


def extract_hermes_patterns() -> dict[str, Any]:
    """Extrait les patterns skills/trigger/output des agents existants."""
    patterns: dict[str, Any] = {
        "skills": [],
        "triggers": [],
        "output_templates": [],
        "notes": "Patterns extrapolés des agents OpenBot pour le réemploi inter-agents",
    }

    # Look for skill files in shared scripts (layout: optimization/grok/skills, optimization/openbot/scripts)
    scripts_dir = os.path.join(SHARED_DIR, "openbot-scripts")
    if not os.path.exists(scripts_dir):
        patterns["note"] = "Répertoire de scripts non trouvé"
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
    """Génère un template output réutilisable à partir des patterns extraits."""
    lines = [
        "=== Hermes Agent : Patterns Skills/Trigger/Output ===",
        f"Date d'extraction : {RUN_DATE}",
        "",
        "Skills trouvés :",
    ]

    for skill in patterns.get("skills", []):
        lines.append(f"  - {skill.get('name', 'unknown')}")

    lines.append("")
    lines.append("Triggers trouvés :")
    for trigger in patterns.get("triggers", []):
        lines.append(f"  - {trigger.get('script', 'unknown')}/{trigger.get('file', 'unknown')}")

    lines.append("")
    lines.append("Template output générique :")
    lines.append("  - ID du script : <id-unique>")
    lines.append("  - Nom : <nom-descriptif>")
    lines.append("  - Routine : openbot.run_routine <nom-de-routine>")
    lines.append("  - Format output : JSON avec horodatage, résultat, métriques")
    lines.append("  - Suivi Mem0 : add_memory avec suivi du budget")

    return "\n".join(lines)


def main():
    """Exécute l'extraction des patterns hermes-agent."""
    print("=== Hermes-Agent : patterns skills/trigger/output ===")
    print(f"Date d'exécution : {RUN_DATE}")
    print()

    # Extraire les patterns
    patterns = extract_hermes_patterns()

    print(f"Skills trouvés : {len(patterns.get('skills', []))}")
    for skill in patterns.get("skills", []):
        name = skill.get("name", "unknown")
        preview = skill.get("content_preview", "")[:60]
        print(f"  - {name} : {preview}")

    print(f"\nTriggers trouvés : {len(patterns.get('triggers', []))}")
    for trigger in patterns.get("triggers", []):
        script = trigger.get("script", "unknown")
        fname = trigger.get("file", "unknown")
        print(f"  - {script}/{fname}")

    # Générer le template output
    print()
    print(generate_output_template(patterns))

    # Enregistrer le résultat
    output_path = os.path.join(AGENT_DIR, f".last-hermes-{RUN_DATE}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Skills found: {len(patterns.get('skills', []))}\n")
        f.write(f"Triggers found: {len(patterns.get('triggers', []))}\n")
        f.write(generate_output_template(patterns))
        f.write("\n")

    print(f"\nRésultat enregistré dans : {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: hermes/skills-patterns.py [-h]")
        print("usage: hermes/skills-patterns.py [-h]")
        raise SystemExit(0)
    main()
