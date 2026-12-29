#!/usr/bin/env python3
"""Script pydantic-ai: schemas tipados para prompts e registros de uso.

Define schemas tipados (pydantic) para prompts dos agentes e registros de consumo de
tokens, permitindo validação, documentação auto-gerada e redução de erros de formatação.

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


# --- Schemas para prompts dos agentes ---


class PromptSchema(BaseModel):
    """Schema tipado para um prompt de agente."""

    id: str = Field(..., description="ID único do prompt")
    name: str = Field(..., description="Nome descritivo do prompt")
    system: str = Field(..., description="Parte system do prompt")
    user_template: str = Field(..., description="Template user com placeholder {{input}}")
    version: str = Field(default="1.0", description="Versão do prompt")
    created_at: datetime = Field(default_factory=datetime.now)
    tokens_estimated: int | None = Field(default=None, description="Tokens estimados (usando tiktoken)")
    tags: list[str] = Field(default_factory=list, description="Tags para categorização")

    @validator("user_template")
    def must_have_placeholder(cls, v):
        """Assegure que o template user tenha um placeholder {{input}}."""
        if "{{input}}" not in v:
            raise ValueError("user_template must contain {{input}} placeholder")
        return v


class PromptAudit(BaseModel):
    """Resultado de auditoria de um prompt."""

    prompt_id: str
    original_tokens: int
    optimized_tokens: int
    savings_tokens: int
    savings_percent: float
    quality_score: float | None = Field(default=None, description="Score de qualidade 0-1 (opcional)")
    notes: str = Field(default="", description="Notas da auditoria")


# --- Schemas para usage records ---


class UsageRecordSchema(BaseModel):
    """Schema tipado para um registro de consumo de tokens."""

    bot_id: str = Field(..., description="ID do bot agente")
    modello: str = Field(..., description="Nome do modelo usado")
    input_tokens: int = Field(..., description="Tokens de entrada")
    output_tokens: int = Field(..., description="Tokens de saída")
    data: str = Field(..., description="Data no formato YYYY-MM-DD")
    costo_usd: float = Field(default=0.0, description="Custo estimado USD")
    costo_eur: float = Field(default=0.0, description="Custo estimado EUR")
    free: bool = Field(default=True, description="Se o modelo é free-tier")

    @validator("costo_usd", "costo_eur", always=True)
    def default_zero(cls, v, values):
        """Custo zero para modelos free-tier."""
        if not values.get("free", True):
            # Preços simplificados: pode estender com uma tabela de preços real
            return 0.0
        return v


# --- Funções de utilidade ---


def init_prompt_db(db_path: str | None = None) -> dict:
    """Inicializa ou carrega o banco de dados JSON de prompts."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"prompts": [], "version": RUN_DATE}, f, indent=2)
    with open(db_path, "r") as f:
        return json.load(f)


def save_prompt(schema: PromptSchema, db_path: str | None = None) -> str:
    """Salva um schema de prompt no banco de dados."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    data = init_prompt_db(db_path)
    # Verifica se já existe
    for p in data["prompts"]:
        if p["id"] == schema.id:
            # Atualiza
            p.update(schema.model_dump(exclude={"created_at"}))
            break
    else:
        # Nova inserção
        data["prompts"].append(schema.model_dump(exclude={"created_at"}))
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    return f"Prompt {schema.id} salvo em {db_path}"


def validate_usage_record(record: dict) -> bool:
    """Valida um usage record conforme o schema."""
    try:
        UsageRecordSchema(**record)
        return True
    except Exception as e:  # noqa: BLE001 - qualquer erro de validação torna o registro inválido
        print(f"Erro de validação do registro: {e}")
        return False


def main():
    """Demo: cria e salva um schema de prompt tipado."""
    print("=== Pydantic-AI: Schemas tipados para prompts e usage records ===")
    print(f"Data de execução: {RUN_DATE}")
    print()

    # Exemplo: cria um schema de prompt
    sample_prompt = PromptSchema(
        id="agent-optimize-prompts-v1",
        name="Ottimizzazione prompt agente",
        system="Sei un assistente Italian. Rispondi in modo conciso e preciso.",
        user_template="Analizza questi dati: {{input}}\n- Punto A: {value}\n- Punto B: {value}",
        tags=["italiano", "ottimizzazione", "conciso"],
    )

    # Salva no disco
    result = save_prompt(sample_prompt)
    print(result)
    print()

    # Exemplo: valida um usage record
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

    # Lista de prompts salvos
    data = init_prompt_db()
    print(f"Prompts salvos no banco de dados: {len(data['prompts'])}")
    for p in data["prompts"]:
        print(f"  - {p['id']}: {p['name']} (v{p['version']})")

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-schemas-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Sample prompt saved: {sample_prompt.id}\n")
        f.write(f"Usage record valid: {is_valid}\n")
        f.write(f"Total prompts in DB: {len(data['prompts'])}\n")

    print(f"Resultado salvo em: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
        print("usage: pydantic-ai/schemas.py [-h]")
        raise SystemExit(0)
    main()
