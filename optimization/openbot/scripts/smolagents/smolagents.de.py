#!/usr/bin/env python3
"""smolagents-Skript: Toolset minimieren, um Tokens in Prompts zu reduzieren.

Verwendet ein reduziertes Set wesentlicher Tools, um kompaktere Prompts zu erstellen,
und reduziert damit die Anzahl der API-Aufrufe und die insgesamt verbrauchten Tokens.

Usage:
    python smolagents.py
    # or via routine: openbot.run_routine smolagents-ottimizza-prompt
"""

import os
import sys
from datetime import datetime

AGENT_DIR = os.environ.get("OPENBOT_AGENT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR") or os.path.join(os.path.expanduser("~"), "OpenBot", "Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


def get_essential_tools():
    """Gibt die Liste der wesentlichen Tools zurück (minimales Necessary)."""
    return [
        "db_query",  # Grundlegende DB-Abfrage
        "token_count",  # Grundlegendes Token-Zählen
        "format_output",  # JSON-Output-Formatierung
    ]


def optimize_prompt(prompt_text, max_tokens=2000):
    """Optimiert einen Prompt durch Entfernen von Redundanzen und unnötigen Tools."""
    # Entferne Duplikate und übermäßige Platzhalter
    lines = prompt_text.split("\n")
    seen = set()
    optimized_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped and stripped not in seen:
            seen.add(stripped)
            optimized_lines.append(stripped)
        elif not stripped:
            optimized_lines.append("")

    # Truncate a max_tokens (approximate: 1 token ≈ 4 chars in Italian)
    char_limit = max_tokens * 4
    current_chars = sum(len(l) for l in optimized_lines)
    if current_chars > char_limit:
        # Keep only the first part
        truncated = []
        running = 0
        for line in optimized_lines:
            if running + len(line) <= char_limit:
                truncated.append(line)
                running += len(line)
            else:
                break
        optimized_lines = truncated

    return "\n".join(optimized_lines)


def main():
    """Führt Prompt-Optimierung mit einem reduzierten Toolset aus."""
    # Beispiel: typischer Agenten-Prompt
    sample_prompt = """System: Sei un assistente helpful.
User: Analizza questi dati e rispondi in italiano.
- Punto 1: valore A
- Punto 2: valore B
- Punto 3: valore C
- Punto 4: valore D
- Punto 5: valore E
- Punto 6: valore F
- Punto 7: valore G
- Punto 8: valore H
- Punto 9: valore I
- Punto 10: valore J"""

    print("=== Smolagents: Prompt-Arbeit mit essentiorem Toolset ===")
    print(f"Run-Datum: {RUN_DATE}")
    print()

    # Zählt ungefähre Tokens vor der Optimierung
    original_chars = len(sample_prompt)
    original_tokens = original_chars / 4
    print(f"Originaler Prompt: ~{original_tokens:.0f} Tokens ({original_chars} Zeichen)")

    # Optimieren
    optimized = optimize_prompt(sample_prompt)
    opt_chars = len(optimized)
    opt_tokens = opt_chars / 4
    reduction = original_tokens - opt_tokens
    pct_reduction = (reduction / original_tokens) * 100 if original_tokens > 0 else 0

    print(f"Optimierter Prompt: ~{opt_tokens:.0f} Tokens ({opt_chars} Zeichen)")
    print(f"Ersparnis: {reduction:.0f} Tokens ({pct_reduction:.1f}% Reduzierung)")
    print()
    print("Optimierter Prompt:")
    print(optimized)

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-smolagents-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Original tokens: ~{original_tokens:.0f}\n")
        f.write(f"Optimized tokens: ~{opt_tokens:.0f}\n")
        f.write(f"Savings: {reduction:.0f} token ({pct_reduction:.1f}%)\n")
        f.write(optimized)

    print()
    print(f"Ergebnis gespeichert in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: smolagents/smolagents.py [-h]")
        print("usage: smolagents/smolagents.py [-h]")
        raise SystemExit(0)
    main()
