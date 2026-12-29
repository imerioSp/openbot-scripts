#!/usr/bin/env python3
"""Script pydantic-ai: typed schemas per prompt e usage records.

Definisce schemi typed (pydantic) per prompt degli agenti e records di consumo token,
abilitando validazione, documentazione auto-generata e riduzione errori di formattazione.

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


# --- Schemi per prompt degli agenti ---


class PromptSchema(BaseModel):
    """Schema typed per un prompt agente."""

    id: str = Field(..., description="ID univoco del prompt")
    name: str = Field(..., description="Nome descrittivo del prompt")
    system: str = Field(..., description="Parte system del prompt")
    user_template: str = Field(..., description="Modello user con placeholder {{input}}")
    version: str = Field(default="1.0", description="Versione del prompt")
    created_at: datetime = Field(default_factory=datetime.now)
    tokens_estimated: int | None = Field(default=None, description="Token stimati (usando tiktoken)")
    tags: list[str] = Field(default_factory=list, description="Tag per categorizzazione")

    @validator("user_template")
    def must_have_placeholder(cls, v):
        """Assicurati che il template user abbia un placeholder {{input}}."""
        if "{{input}}" not in v:
            raise ValueError("user_template must contain {{input}} placeholder")
        return v


class PromptAudit(BaseModel):
    """Risultato audit di un prompt."""

    prompt_id: str
    original_tokens: int
    optimized_tokens: int
    savings_tokens: int
    savings_percent: float
    quality_score: float | None = Field(default=None, description="Score qualità 0-1 (opzionale)")
    notes: str = Field(default="", description="Note dell'audit")


# --- Schemi per usage records ---


class UsageRecordSchema(BaseModel):
    """Schema typed per un record di consumo token."""

    bot_id: str = Field(..., description="ID del bot agente")
    modello: str = Field(..., description="Nome del modello usato")
    input_tokens: int = Field(..., description="Token input")
    output_tokens: int = Field(..., description="Token output")
    data: str = Field(..., description="Data nel formato YYYY-MM-DD")
    costo_usd: float = Field(default=0.0, description="Costo stimato USD")
    costo_eur: float = Field(default=0.0, description="Costo stimato EUR")
    free: bool = Field(default=True, description="Se il modello è free-tier")

    @validator("costo_usd", "costo_eur", always=True)
    def default_zero(cls, v, values):
        """Costo zero per modelli free-tier."""
        if not values.get("free", True):
            # Prezzi semplificati: puoi estendere con tabella prezzi reale
            return 0.0
        return v


# --- Funzioni di utilità ---


def init_prompt_db(db_path: str | None = None) -> dict:
    """Inizializza o carica il database prompt JSON."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"prompts": [], "version": RUN_DATE}, f, indent=2)
    with open(db_path, "r") as f:
        return json.load(f)


def save_prompt(schema: PromptSchema, db_path: str | None = None) -> str:
    """Salva uno schema prompt nel database."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    data = init_prompt_db(db_path)
    # Controlla se già esiste
    for p in data["prompts"]:
        if p["id"] == schema.id:
            # Aggiorna
            p.update(schema.model_dump(exclude={"created_at"}))
            break
    else:
        # Nuovo inserimento
        data["prompts"].append(schema.model_dump(exclude={"created_at"}))
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    return f"Prompt {schema.id} salvato in {db_path}"


def validate_usage_record(record: dict) -> bool:
    """Valida un usage record against schema."""
    try:
        UsageRecordSchema(**record)
        return True
    except Exception as e:  # noqa: BLE001 - qualsiasi errore di validazione rende il record non valido
        print(f"Errore validazione record: {e}")
        return False


def main():
    """Demo: crea e salva uno schema prompt typed."""
    print("=== Pydantic-AI: Schemi typed per prompt e usage records ===")
    print(f"Data run: {RUN_DATE}")
    print()

    # Esempio: crea uno schema prompt
    sample_prompt = PromptSchema(
        id="agent-optimize-prompts-v1",
        name="Ottimizzazione prompt agente",
        system="Sei un assistente Italian. Rispondi in modo conciso e preciso.",
        user_template="Analizza questi dati: {{input}}\n- Punto A: {value}\n- Punto B: {value}",
        tags=["italiano", "ottimizzazione", "conciso"],
    )

    # Salva sul disco
    result = save_prompt(sample_prompt)
    print(result)
    print()

    # Esempio: valida un usage record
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
    print(f"Usage record valido: {is_valid}")
    print()

    # Lista prompt salvati
    data = init_prompt_db()
    print(f"Prompt salvati nel database: {len(data['prompts'])}")
    for p in data["prompts"]:
        print(f"  - {p['id']}: {p['name']} (v{p['version']})")

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-schemas-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Sample prompt saved: {sample_prompt.id}\n")
        f.write(f"Usage record valid: {is_valid}\n")
        f.write(f"Total prompts in DB: {len(data['prompts'])}\n")

    print(f"Risultato salvato in: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
        print("usage: pydantic-ai/schemas.py [-h]")
        raise SystemExit(0)
    main()
