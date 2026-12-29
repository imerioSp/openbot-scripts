#!/usr/bin/env python3
"""Script pydantic-ai : schémas typés pour prompts et records d'usage.

Définit des schémas typés (pydantic) pour les prompts des agents et les records de
consommation de tokens, permettant la validation, la documentation auto-générée et la
réduction des erreurs de formatage.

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


# --- Schémas pour les prompts des agents ---


class PromptSchema(BaseModel):
    """Schéma typé pour un prompt d'agent."""

    id: str = Field(..., description="ID unique du prompt")
    name: str = Field(..., description="Nom descriptif du prompt")
    system: str = Field(..., description="Partie system du prompt")
    user_template: str = Field(..., description="Modèle user avec placeholder {{input}}")
    version: str = Field(default="1.0", description="Version du prompt")
    created_at: datetime = Field(default_factory=datetime.now)
    tokens_estimated: int | None = Field(default=None, description="Tokens estimés (via tiktoken)")
    tags: list[str] = Field(default_factory=list, description="Tags pour la catégorisation")

    @validator("user_template")
    def must_have_placeholder(cls, v):
        """Assurez-vous que le template user contient un placeholder {{input}}."""
        if "{{input}}" not in v:
            raise ValueError("user_template must contain {{input}} placeholder")
        return v


class PromptAudit(BaseModel):
    """Résultat d'audit d'un prompt."""

    prompt_id: str
    original_tokens: int
    optimized_tokens: int
    savings_tokens: int
    savings_percent: float
    quality_score: float | None = Field(default=None, description="Score de qualité 0-1 (optionnel)")
    notes: str = Field(default="", description="Notes de l'audit")


# --- Schémas pour les records d'usage ---


class UsageRecordSchema(BaseModel):
    """Schéma typé pour un record de consommation de tokens."""

    bot_id: str = Field(..., description="ID du bot agent")
    modello: str = Field(..., description="Nom du modèle utilisé")
    input_tokens: int = Field(..., description="Tokens input")
    output_tokens: int = Field(..., description="Tokens output")
    data: str = Field(..., description="Date au format YYYY-MM-DD")
    costo_usd: float = Field(default=0.0, description="Coût estimé USD")
    costo_eur: float = Field(default=0.0, description="Coût estimé EUR")
    free: bool = Field(default=True, description="Le modèle est-il free-tier")

    @validator("costo_usd", "costo_eur", always=True)
    def default_zero(cls, v, values):
        """Coût nul pour les modèles free-tier."""
        if not values.get("free", True):
            # Prix simplifiés : vous pouvez étendre avec une vraie table de prix
            return 0.0
        return v


# --- Fonctions utilitaires ---


def init_prompt_db(db_path: str | None = None) -> dict:
    """Initialise ou charge la base de données JSON des prompts."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    if not os.path.exists(db_path):
        with open(db_path, "w") as f:
            json.dump({"prompts": [], "version": RUN_DATE}, f, indent=2)
    with open(db_path, "r") as f:
        return json.load(f)


def save_prompt(schema: PromptSchema, db_path: str | None = None) -> str:
    """Enregistre un schéma de prompt dans la base de données."""
    if db_path is None:
        db_path = os.path.join(SHARED_DIR, "prompt_schema.json")
    data = init_prompt_db(db_path)
    # Vérifie s'il existe déjà
    for p in data["prompts"]:
        if p["id"] == schema.id:
            # Mise à jour
            p.update(schema.model_dump(exclude={"created_at"}))
            break
    else:
        # Nouvel insert
        data["prompts"].append(schema.model_dump(exclude={"created_at"}))
    with open(db_path, "w") as f:
        json.dump(data, f, indent=2)
    return f"Prompt {schema.id} enregistré dans {db_path}"


def validate_usage_record(record: dict) -> bool:
    """Valide un usage record par rapport au schéma."""
    try:
        UsageRecordSchema(**record)
        return True
    except Exception as e:  # noqa: BLE001 - toute erreur de validation rend le record invalide
        print(f"Erreur de validation du record : {e}")
        return False


def main():
    """Démo : crée et enregistre un schéma de prompt typé."""
    print("=== Pydantic-AI : Schémas typés pour prompts et records d'usage ===")
    print(f"Date d'exécution : {RUN_DATE}")
    print()

    # Exemple : crée un schéma de prompt
    sample_prompt = PromptSchema(
        id="agent-optimize-prompts-v1",
        name="Ottimizzazione prompt agente",
        system="Sei un assistente Italian. Rispondi in modo conciso e preciso.",
        user_template="Analizza questi dati: {{input}}\n- Punto A: {value}\n- Punto B: {value}",
        tags=["italiano", "ottimizzazione", "conciso"],
    )

    # Enregistre sur le disque
    result = save_prompt(sample_prompt)
    print(result)
    print()

    # Exemple : valide un usage record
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
    print(f"Usage record valide : {is_valid}")
    print()

    # Liste des prompts enregistrés
    data = init_prompt_db()
    print(f"Prompts enregistrés dans la base : {len(data['prompts'])}")
    for p in data["prompts"]:
        print(f"  - {p['id']}: {p['name']} (v{p['version']})")

    # Save result
    output_path = os.path.join(AGENT_DIR, f".last-schemas-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"Sample prompt saved: {sample_prompt.id}\n")
        f.write(f"Usage record valid: {is_valid}\n")
        f.write(f"Total prompts in DB: {len(data['prompts'])}\n")

    print(f"Résultat enregistré dans : {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: pydantic-ai/schemas.py [-h]")
        print("usage: pydantic-ai/schemas.py [-h]")
        raise SystemExit(0)
    main()
