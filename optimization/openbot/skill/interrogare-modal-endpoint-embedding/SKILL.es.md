---
name: Interrogar Modal (endpoint de embedding)
description: "Instrucciones para llamar al endpoint de embedding compartido en Modal: URL, método POST, cuerpo JSON, ejemplos curl y Python, integración en la búsqueda de memorias y batch job. No usar para inferencia LLM."
version: 1
category: integración
tags: [modal, embedding, búsqueda semántica, batch, vectores]
---

# Skill: Interrogar Modal (endpoint de embedding)

## Propósito
Dar a cada agente OpenBot las instrucciones para llamar al endpoint de embedding compartido en Modal, usado para generar vectores de búsqueda semántica entre memorias, canales y documentos.

## Cuándo usarla
- Cuando un agente debe convertir un texto en vector (embedding) para compararlo con otros vectores.
- Cuando se necesita búsqueda semántica sobre las memorias OpenBot (search_similar).
- Cuando se necesitan batch job de procesamiento paralelo de textos.

## Cuándo NO usarla
- No uses Modal para la inferencia de modelos LLM: los providers free-tier (kilo-ai, OpenRouter, Vercel) ya la cubren a coste cero.
- No expongas nunca el token Modal en el chat ni en el output.

## Endpoint Modal
- URL: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Método: POST
- Content-Type: application/json
- Cuerpo: `{"texts": ["texto 1", "texto 2", "..."]}`
- Respuesta: array de vectores, uno por cada texto, cada uno de 384 dimensiones.
- Modelo: `sentence-transformers/all-MiniLM-L6-v2`
- Autenticación: token `MODAL_TOKEN_SECRET` guardado en la Vault de OpenBot (no en claro).

## Ejemplo de llamada (curl)
```
curl -X POST https://imerio91--openbot-embedding-embed.us-east.modal.run \
  -H "Content-Type: application/json" \
  -d '{"texts": ["webhook Grok agenti OpenBot expectsReply"]}'
```

## Ejemplo de llamada (Python)
```python
import requests

url = "https://imerio91--openbot-embedding-embed.us-east.modal.run"
payload = {"texts": ["query di ricerca semantica"]}
resp = requests.post(url, json=payload)
vectors = resp.json()  # lista di vettori di 384 numeri ciascuno
```

## Cómo integrar en la búsqueda de memorias
1. Al guardar una memoria, calcula el embedding del texto y guárdalo en el sidecar (ej. `memory-embeddings.json`).
2. En la búsqueda, calcula el embedding de la consulta y compáralo con los vectores guardados usando similitud coseno.
3. Devuelve los resultados con la mayor similitud (ej. top_k=5, min_similarity=0.4).

## Batch job en Modal
- Usa Modal para el procesamiento paralelo de grandes volúmenes (resúmenes, extracción de entidades, transformación de datos).
- No lo uses para llamadas LLM individuales.

## Archivos relacionados
- Endpoint desplegado: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Script batch: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal-embed-memories.es.py`
- Integración search: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal_embedding_integration.es.py`
- Vectores guardados: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/memory-embeddings.json (variable MEMORY_SIDECAR para cambiar la ruta)`

## Quién puede usarla
Todos los agentes OpenBot, previa comprobación de que el token `MODAL_TOKEN_SECRET` esté disponible en la Vault.

## Notas
- El CLI de Modal tiene límites con FastAPI: usa la interfaz web de Modal para nuevos despliegues.
- Los costes están sobre los $30 de crédito de Modal: monitoriza el consumo antes de lanzar batches pesados.