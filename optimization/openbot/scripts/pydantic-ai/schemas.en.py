#!/usr/bin/env python3
"""pydantic-ai script: typed schemas for prompts and usage records.

Defines typed schemas (pydantic) for agent prompts and token-usage records,
enabling validation, auto-generated documentation, and reduction of formatting errors.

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


# --- Schemas for agent prompts ---


class PromptSchema(BaseModel):
    """Typed schema for an agent prompt."""

    id: str = Field(..., description="Unique prompt ID")
    name: str = Field(..., description="Descriptive prompt name")
    system: str = Field(..., description="System part of the prompt")
    user_template: str = Field(..., description="User template with {{input}} placeholder")
    version: str = Field(default="1.0", description="Prompt version")
    created_at: datetime = Field(default_factory=datetime.now)
    tokens_estimated: int | None = Field(default=None, description="Estimated tokens (using tiktoken)")
    tags: list[str] = Field(default_factory=list, description="Tag for categorization")

    @validator("user_template")
    def must_have_placeholder(cls, v):
        """Ensure the user template has a {{input}} placeholder."""
        if "{{input}}" not in v:
            raise ValueError("user_template must contain {{input}} placeholder")
        return v


class PromptAudit(BaseModel):
    """Audit result of a prompt."""

    prompt_id: str
    original_tokens: int
    optimized_tokens: int
    savings_tokens: int
    savings_percent: float
    quality_score: float | None = Field(default=None, description="Quality score 0-1 (optional)")
    notes: str = Field(default="", description="Audit notes")


# --- Schemas for usage records ---


class UsageRecordSchema(BaseModel):
    """Typed schema for a token-usage record."""

    bot_id: str = Field(..., description="Agent bot ID")
    modello: str = Field(..., description="Name of the model used")
    input_tokens: int = Field(..., description="Input tokens")
    output_tokens: int = Field(..., description="Output tokens")
    data: str = Field(..., description="Date in YYYY-MM-DD format")
    costo_usd: float = Field(default=0.0, description="Estimated cost USD")
    costo_eur: float = Field(default=0.0, description="Estimated cost EUR")
    free: bool = Field(default=True, description="Whether the model is free-tier")

    @validator("costo_usd", "costo_eur", always=True)
    def default_zero(cls, v, values):
        """Zero cost for free-tier models."""
        if not values.get("free", True):
            # Simplified prices: you can extend with a real price table
            return 0.0
        return v


# --- Utility functions ---


def init_prompt_db(db_path: str | None = None) -> dict:
    """Initialize or load the prompt JSON database."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"prompts": [], "version": RUN_DATE}, f, indent=2)
    with open(db_path, "r") as f:
        return json.load(f)


def save_prompt(schema: PromptSchema, db_path: str | None = None) -> str:
    """Save a prompt schema in the database."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    data = init_prompt_db(db_path)
    # Check whether it already exists
    for p in data["prompts"]:
        if p["id"] == schema.id:
            # Update
            p.update(schema.model_dump(exclude={"created_at"}))
            break
    else:
        # New insertion
        data["prompts"].append(schema.model_dump(exclude={"created_at"}))
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    return f"Prompt {schema.id} saved in {db_path}"


def validate_usage_record(record: dict) -> bool:
    """Validate a usage record against the schema."""
    try:
        UsageRecordSchema(**record)
        return True
    except Exception as e:  # noqa: BLE001 - any validation error makes the record invalid
        print(f"Record validation error: {e}")
        return False


def main():
    """Demo: create and save a typed prompt schema."""
    print("=== Pydantic-AI: Typed schemas for prompts and usage records ===")
    print(f"Run date: {RUN_DATE}")
    print()

    # Example: create a prompt schema
    sample_prompt = PromptSchema(
        id="agent-optimize-prompts-v1",
        name="Ottimizzazione prompt agente",
        system="Sei un assistente Italian. Rispondi in modo conciso e preciso.",
        user_template="Analizza questi dati: {{input}}\n- Punto A: {value}\n- Punto B: {value}",
        tags=["italiano", "ottimizzazione", "conciso"],
    )

    # Save to disk
    result = save_prompt(sample_prompt)
    print(result)
    print()

    # Example: validate a usage record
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
    print(f"Usage record valid: {is_valid}")
    print()

    # List of saved prompts
    data = init_prompt_db()
    print(f"Prompts saved in the database: {len(data['prompts'])}")
    for p in data["prompts"]:
        print(f"  - {p['id']}: {p['name']} (v{p['version']})")

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-schemas-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Sample prompt saved: {sample_prompt.id}\n")
        f.write(f"Usage record valid: {is_valid}\n")
        f.write(f"Total prompts in DB: {len(data['prompts'])}\n")

    print(f"Result saved in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
        print("usage: pydantic-ai/schemas.py [-h]")
        raise SystemExit(0)
    main()
