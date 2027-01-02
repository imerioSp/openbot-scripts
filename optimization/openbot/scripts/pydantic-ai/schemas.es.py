#!/usr/bin/env python3
"""Script pydantic-ai: esquemas tipados para prompts y registros de uso.

Define esquemas tipados (pydantic) para los prompts de los agentes y registros de consumo
de tokens, permitiendo la validación, la documentación auto-generada y la reducción de
errores de formato.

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


# --- Esquemas para prompts de agentes ---


class PromptSchema(BaseModel):
    """Esquema tipado para un prompt de agente."""

    id: str = Field(..., description="ID único del prompt")
    name: str = Field(..., description="Nombre descriptivo del prompt")
    system: str = Field(..., description="Parte system del prompt")
    user_template: str = Field(..., description="Plantilla user con placeholder {{input}}")
    version: str = Field(default="1.0", description="Versión del prompt")
    created_at: datetime = Field(default_factory=datetime.now)
    tokens_estimated: int | None = Field(default=None, description="Tokens estimados (usando tiktoken)")
    tags: list[str] = Field(default_factory=list, description="Etiquetas para categorización")

    @validator("user_template")
    def must_have_placeholder(cls, v):
        """Asegúrate de que la plantilla user tenga un placeholder {{input}}."""
        if "{{input}}" not in v:
            raise ValueError("user_template must contain {{input}} placeholder")
        return v


class PromptAudit(BaseModel):
    """Resultado de auditoría de un prompt."""

    prompt_id: str
    original_tokens: int
    optimized_tokens: int
    savings_tokens: int
    savings_percent: float
    quality_score: float | None = Field(default=None, description="Puntuación de calidad 0-1 (opcional)")
    notes: str = Field(default="", description="Notas de la auditoría")


# --- Esquemas para registros de uso ---


class UsageRecordSchema(BaseModel):
    """Esquema tipado para un registro de consumo de tokens."""

    bot_id: str = Field(..., description="ID del bot agente")
    modello: str = Field(..., description="Nombre del modelo usado")
    input_tokens: int = Field(..., description="Tokens de entrada")
    output_tokens: int = Field(..., description="Tokens de salida")
    data: str = Field(..., description="Fecha en formato YYYY-MM-DD")
    costo_usd: float = Field(default=0.0, description="Costo estimado USD")
    costo_eur: float = Field(default=0.0, description="Costo estimado EUR")
    free: bool = Field(default=True, description="Si el modelo es free-tier")

    @validator("costo_usd", "costo_eur", always=True)
    def default_zero(cls, v, values):
        """Costo cero para modelos free-tier."""
        if not values.get("free", True):
            # Precios simplificados: puedes ampliar con una tabla de precios real
            return 0.0
        return v


# --- Funciones de utilidad ---


def init_prompt_db(db_path: str | None = None) -> dict:
    """Inicializa o carga la base de datos JSON de prompts."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"prompts": [], "version": RUN_DATE}, f, indent=2)
    with open(db_path, "r") as f:
        return json.load(f)


def save_prompt(schema: PromptSchema, db_path: str | None = None) -> str:
    """Guarda un esquema de prompt en la base de datos."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    data = init_prompt_db(db_path)
    # Comprueba si ya existe
    for p in data["prompts"]:
        if p["id"] == schema.id:
            # Actualiza
            p.update(schema.model_dump(exclude={"created_at"}))
            break
    else:
        # Inserción nueva
        data["prompts"].append(schema.model_dump(exclude={"created_at"}))
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    return f"Prompt {schema.id} guardado en {db_path}"


def validate_usage_record(record: dict) -> bool:
    """Valida un usage record según el esquema."""
    try:
        UsageRecordSchema(**record)
        return True
    except Exception as e:  # noqa: BLE001 - cualquier error de validación hace el registro no válido
        print(f"Error de validación del registro: {e}")
        return False


def main():
    """Demo: crea y guarda un esquema de prompt tipado."""
    print("=== Pydantic-AI: Esquemas tipados para prompts y registros de uso ===")
    print(f"Fecha de ejecución: {RUN_DATE}")
    print()

    # Ejemplo: crea un esquema de prompt
    sample_prompt = PromptSchema(
        id="agent-optimize-prompts-v1",
        name="Ottimizzazione prompt agente",
        system="Sei un assistente Italian. Rispondi in modo conciso e preciso.",
        user_template="Analizza questi dati: {{input}}\n- Punto A: {value}\n- Punto B: {value}",
        tags=["italiano", "ottimizzazione", "conciso"],
    )

    # Guarda en disco
    result = save_prompt(sample_prompt)
    print(result)
    print()

    # Ejemplo: valida un usage record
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
    print(f"Usage record válido: {is_valid}")
    print()

    # Lista de prompts guardados
    data = init_prompt_db()
    print(f"Prompts guardados en la base de datos: {len(data['prompts'])}")
    for p in data["prompts"]:
        print(f"  - {p['id']}: {p['name']} (v{p['version']})")

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-schemas-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Sample prompt saved: {sample_prompt.id}\n")
        f.write(f"Usage record valid: {is_valid}\n")
        f.write(f"Total prompts in DB: {len(data['prompts'])}\n")

    print(f"Resultado guardado en: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
        print("usage: pydantic-ai/schemas.py [-h]")
        raise SystemExit(0)
    main()
