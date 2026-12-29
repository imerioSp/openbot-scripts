#!/usr/bin/env python3
"""Script hermes-agent: patrones skills/trigger/output para nuevos scripts.
Extrae el modelo skills/trigger/output de patrones de agentes existentes para estructurar
nuevos scripts reutilizables, reduciendo duplicaciones de código (ahorro estimado 20-30% del tiempo de desarrollo)."""

import os
import sys
from datetime import datetime
from typing import Any

AGENT_DIR = os.environ.get("OPENBOT_AGENT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR") or os.path.join(os.path.expanduser("~"), "OpenBot", "Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


def extract_hermes_patterns() -> dict[str, Any]:
    """Extrae patrones skills/trigger/output de agentes existentes."""
    patterns: dict[str, Any] = {
        "skills": [],
        "triggers": [],
        "output_templates": [],
        "notes": "Patrones extrapolaos de agentes OpenBot para reutilización entre agentes",
    }

    # Look for skill files in shared scripts (layout: optimization/grok/skills, optimization/openbot/scripts)
    scripts_dir = os.path.join(SHARED_DIR, "openbot-scripts")
    if not os.path.exists(scripts_dir):
        patterns["note"] = "Directorio de scripts no encontrado"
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
    """Genera un template output reutilizable a partir de los patrones extraídos."""
    lines = [
        "=== Hermes Agent: Patrones Skills/Trigger/Output ===",
        f"Fecha de extracción: {RUN_DATE}",
        "",
        "Skills encontradas:",
    ]

    for skill in patterns.get("skills", []):
        lines.append(f"  - {skill.get('name', 'unknown')}")

    lines.append("")
    lines.append("Triggers encontrados:")
    for trigger in patterns.get("triggers", []):
        lines.append(f"  - {trigger.get('script', 'unknown')}/{trigger.get('file', 'unknown')}")

    lines.append("")
    lines.append("Template output genérico:")
    lines.append("  - ID del script: <id-unico>")
    lines.append("  - Nombre: <nombre-descriptivo>")
    lines.append("  - Routine: openbot.run_routine <nombre-de-routine>")
    lines.append("  - Output format: JSON con timestamp, resultado, métricas")
    lines.append("  - Mem0 tracking: add_memory con seguimiento de budget")

    return "\n".join(lines)


def main():
    """Ejecuta la extracción de patrones hermes-agent."""
    print("=== Hermes-Agent: patrones skills/trigger/output ===")
    print(f"Fecha de ejecución: {RUN_DATE}")
    print()

    # Extraer patrones
    patterns = extract_hermes_patterns()

    print(f"Skills encontradas: {len(patterns.get('skills', []))}")
    for skill in patterns.get("skills", []):
        name = skill.get("name", "unknown")
        preview = skill.get("content_preview", "")[:60]
        print(f"  - {name}: {preview}")

    print(f"\nTriggers encontrados: {len(patterns.get('triggers', []))}")
    for trigger in patterns.get("triggers", []):
        script = trigger.get("script", "unknown")
        fname = trigger.get("file", "unknown")
        print(f"  - {script}/{fname}")

    # Generar template output
    print()
    print(generate_output_template(patterns))

    # Guardar resultado
    output_path = os.path.join(AGENT_DIR, f".last-hermes-{RUN_DATE}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Skills found: {len(patterns.get('skills', []))}\n")
        f.write(f"Triggers found: {len(patterns.get('triggers', []))}\n")
        f.write(generate_output_template(patterns))
        f.write("\n")

    print(f"\nResultado guardado en: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: hermes/skills-patterns.py [-h]")
        print("usage: hermes/skills-patterns.py [-h]")
        raise SystemExit(0)
    main()
