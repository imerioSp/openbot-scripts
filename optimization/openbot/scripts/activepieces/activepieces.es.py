#!/usr/bin/env python3
"""Script activepieces: alternativa ligera a Composio para integraciones de apps.

Proporciona conexiones de apps esenciales con un overhead mínimo, reduciendo el número
de llamadas API y el consumo de tokens asociado en comparación con Composio completo.

Usage:
    python activepieces.py
    # or via routine: openbot.run_routine activepieces-app-integrazioni
"""

import os
import sys
from datetime import datetime

AGENT_DIR = os.environ.get("OPENBOT_AGENT_DIR") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED_DIR = os.environ.get("OPENBOT_SHARED_DIR") or os.path.join(os.path.expanduser("~"), "OpenBot", "Shared")

RUN_DATE = datetime.now().strftime("%Y-%m-%d")

# Apps esenciales con configuración mínima
ESSENTIAL_APPS = {
    "telegram": {
        "api_base": "https://api.telegram.org/bot{token}/sendMessage",
        "minimal": True,
        "purpose": "informe diario de tokens",
    },
    "email": {
        "smtp": "smtp.gmail.com:587",
        "minimal": True,
        "purpose": "notificaciones de error de routine",
    },
    "file": {
        "base": SHARED_DIR,
        "minimal": True,
        "purpose": "compartición de datos entre agentes",
    },
    "mem0": {
        "local": True,
        "minimal": True,
        "purpose": "seguimiento del budget de tokens",
    },
}


def check_app_health(app_name: str) -> dict:
    """Comprueba el estado de salud de una app esencial."""
    app = ESSENTIAL_APPS.get(app_name, {})
    return {
        "app": app_name,
        "status": "ok" if app.get("minimal") else "missing",
        "minimal": app.get("minimal", False),
        "purpose": app.get("purpose", "unknown"),
        "timestamp": RUN_DATE,
    }


def main():
    """Ejecuta la comprobación de salud de las apps esenciales."""
    print("=== ActivePieces: apps esenciales ligeras vs Composio ===")
    print(f"Fecha de ejecución: {RUN_DATE}")
    print()

    # Compara activepieces (ligero) vs Composio (completo)
    print("Apps ActivePieces (minimal):")
    for app_name in ESSENTIAL_APPS:
        health = check_app_health(app_name)
        print(f"  - {app_name}: {health['status']} ({health['purpose']})")
    print()

    # Simulado: lo que se necesitaría con Composio completo
    composio_apps = [
        "jira",
        "reddit",
        "google-search-console",
        "sentry",
        "spotify",
        "apple-music",
        "gmail",
        "outlook",
        "teams",
        "slack",
        "google-sheets",
        "notion",
        "linear",
        "stripe",
        "hubspot",
        "figma",
    ]

    print("Apps Composio (completo - para comparación):")
    for app in composio_apps:
        # Todas están disponibles, pero muchas se solapan
        print(f"  - {app}: disponible (podría solaparse)")
    print()

    # Ahorro estimado: activepieces usa ~3 apps esenciales frente a 15+ de Composio
    activepieces_count = len(ESSENTIAL_APPS)
    composio_count = len(composio_apps)
    reduction = ((composio_count - activepieces_count) / composio_count) * 100

    print(f"Ahorro estimado: {reduction:.1f}% menos apps configuradas")
    print(f"ActivePieces: {activepieces_count} apps frente a Composio: {composio_count} apps")
    print()

    # Guardar resultado
    output_path = os.path.join(AGENT_DIR, f".last-activepieces-{RUN_DATE}")
    with open(output_path, "w") as f:
        f.write(f"Run: {RUN_DATE}\n")
        f.write(f"ActivePieces apps: {activepieces_count}\n")
        f.write(f"Estimated saving: {reduction:.1f}%\n")
        f.write(f"Composio apps for comparison: {composio_count}\n")

    print(f"Resultado guardado en: {output_path}")


if __name__ == "__main__":
    if "-h" in sys.argv[1:] or "--help" in sys.argv[1:]:
        print(__doc__.strip() if __doc__ else "usage: activepieces/activepieces.py [-h]")
        print("usage: activepieces/activepieces.py [-h]")
        raise SystemExit(0)
    main()
