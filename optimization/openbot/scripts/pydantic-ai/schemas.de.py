#!/usr/bin/env python3
"""pydantic-ai-Skript: typisierte Schemas für Prompts und Usage-Records.

Definiert typisierte Schemas (pydantic) für Agenten-Prompts und Token-Verbrauchs-Records
und ermöglicht Validierung, automatisch generierte Dokumentation und weniger Formatfehler.

Usage:
    python schemas.py
    # or via routine: openbot.run_routine pydantic-schema-prompt
"""

import sys

if __name__ == "__main__" and ("-h" in sys.argv[1:] or "--help" in sys.argv[1:]):
    print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
    print("usage: pydantic-ai/schemas.py [-h]")
    raise SystemExit(0)

import json
import os
from datetime import datetime

from pydantic import BaseModel, Field, validator

AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR", "/data/OpenBot/Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")


# --- Schemas für Agenten-Prompts ---


class PromptSchema(BaseModel):
    """Typisiertes Schema für einen Agenten-Prompt."""

    id: str = Field(..., description="Eindeutige Prompt-ID")
    name: str = Field(..., description="Beschreibender Prompt-Name")
    system: str = Field(..., description="System-Teil des Prompts")
    user_template: str = Field(..., description="User-Template mit {{input}}-Platzhalter")
    version: str = Field(default="1.0", description="Version des Prompts")
    created_at: datetime = Field(default_factory=datetime.now)
    tokens_estimated: int | None = Field(default=None, description="Geschätzte Tokens (mit tiktoken)")
    tags: list[str] = Field(default_factory=list, description="Tags zur Kategorisierung")

    @validator("user_template")
    def must_have_placeholder(cls, v):
        """Stellen Sie sicher, dass das User-Template einen {{input}}-Platzhalter hat."""
        if "{{input}}" not in v:
            raise ValueError("user_template must contain {{input}} placeholder")
        return v


class PromptAudit(BaseModel):
    """Audit-Ergebnis eines Prompts."""

    prompt_id: str
    original_tokens: int
    optimized_tokens: int
    savings_tokens: int
    savings_percent: float
    quality_score: float | None = Field(default=None, description="Qualitäts-Score 0-1 (optional)")
    notes: str = Field(default="", description="Notizen des Audits")


# --- Schemas für Usage-Records ---


class UsageRecordSchema(BaseModel):
    """Typisiertes Schema für einen Token-Verbrauchs-Record."""

    bot_id: str = Field(..., description="ID des Agenten-Bots")
    modello: str = Field(..., description="Name des verwendeten Modells")
    input_tokens: int = Field(..., description="Input-Tokens")
    output_tokens: int = Field(..., description="Output-Tokens")
    data: str = Field(..., description="Datum im Format YYYY-MM-DD")
    costo_usd: float = Field(default=0.0, description="Geschätzte Kosten USD")
    costo_eur: float = Field(default=0.0, description="Geschätzte Kosten EUR")
    free: bool = Field(default=True, description="Ob das Modell free-tier ist")

    @validator("costo_usd", "costo_eur", always=True)
    def default_zero(cls, v, values):
        """Nullkosten für free-tier-Modelle."""
        if not values.get("free", True):
            # Vereinfachte Preise: kann mit einer echten Preistabelle erweitert werden
            return 0.0
        return v


# --- Hilfsfunktionen ---


def init_prompt_db(db_path: str | None = None) -> dict:
    """Initialisiert oder lädt die Prompt-JSON-Datenbank."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"prompts": [], "version": RUN_DATE}, f, indent=2)
    with open(db_path, "r") as f:
        return json.load(f)


def save_prompt(schema: PromptSchema, db_path: str | None = None) -> str:
    """Speichert ein Prompt-Schema in der Datenbank."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    data = init_prompt_db(db_path)
    # Prüfen, ob es bereits existiert
    for p in data["prompts"]:
        if p["id"] == schema.id:
            # Aktualisieren
            p.update(schema.model_dump(exclude={"created_at"}))
            break
    else:
        # Neuer Eintrag
        data["prompts"].append(schema.model_dump(exclude={"created_at"}))
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    return f"Prompt {schema.id} gespeichert in {db_path}"


def validate_usage_record(record: dict) -> bool:
    """Validiert einen Usage-Record anhand des Schemas."""
    try:
        UsageRecordSchema(**record)
        return True
    except Exception as e:  # noqa: BLE001 - jeder Validierungsfehler macht den Record ungültig
        print(f"Validierungsfehler des Records: {e}")
        return False


def main():
    """Demo: erstellt und speichert ein typisiertes Prompt-Schema."""
    print("=== Pydantic-AI: Typisierte Schemas für Prompts und Usage-Records ===")
    print(f"Run-Datum: {RUN_DATE}")
    print()

    # Beispiel: erstellt ein Prompt-Schema
    sample_prompt = PromptSchema(
        id="agent-optimize-prompts-v1",
        name="Ottimizzazione prompt agente",
        system="Sei un assistente Italian. Rispondi in modo conciso e preciso.",
        user_template="Analizza questi dati: {{input}}\n- Punto A: {value}\n- Punto B: {value}",
        tags=["italiano", "ottimizzazione", "conciso"],
    )

    # Auf Datenträger speichern
    result = save_prompt(sample_prompt)
    print(result)
    print()

    # Beispiel: validiert einen Usage-Record
    sample_record = {
        "bot_id": "OptimizerBot",
        "modello": "nemotron-3.5-lightning-free",
        "input_tokens": 150,
        "output_tokens": 80,
        "data": RUN_DATE,
        "costo_usd": 0.0,
        "costo_eur": 0.0,
        "free": True,
    }

    is_valid = validate_usage_record(sample_record)
    print(f"Usage-Record gültig: {is_valid}")
    print()

    # Liste der gespeicherten Prompts
    data = init_prompt_db()
    print(f"In der Datenbank gespeicherte Prompts: {len(data['prompts'])}")
    for p in data["prompts"]:
        print(f"  - {p['id']}: {p['name']} (v{p['version']})")

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-schemas-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Sample prompt saved: {sample_prompt.id}\n")
        f.write(f"Usage record valid: {is_valid}\n")
        f.write(f"Total prompts in DB: {len(data['prompts'])}\n")

    print(f"Ergebnis gespeichert in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
        print("usage: pydantic-ai/schemas.py [-h]")
        raise SystemExit(0)
    main()
