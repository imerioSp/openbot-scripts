---
name: Modal abfragen (Embedding-Endpunkt)
description: "Anweisungen zum Aufruf des gemeinsamen Embedding-Endpunkts auf Modal: URL, POST-Methode, JSON-Body, curl- und Python-Beispiele, Integration in die Memory-Suche und Batch-Jobs. Nicht für LLM-Inferenz verwenden."
version: 1
category: Integration
tags: [modal, embedding, semantische Suche, batch, Vektoren]
---

# Skill: Modal abfragen (Embedding-Endpunkt)

## Zweck
Jedem OpenBot-Agent Anweisungen zum Aufruf des gemeinsamen Embedding-Endpunkts auf Modal zu geben, der zur Erzeugung von Vektoren für die semantische Suche zwischen Memories, Kanälen und Dokumenten verwendet wird.

## Wann sie nutzen
- Wenn ein Agent einen Text in einen Vektor (Embedding) umwandeln muss, um ihn mit anderen Vektoren zu vergleichen.
- Wenn semantische Suche über die OpenBot-Memories nötig ist (search_similar).
- Wenn Batch-Jobs für die parallele Textverarbeitung nötig sind.

## Wann sie NICHT nutzen
- Nicht Modal für die Inferenz von LLM-Modellen nutzen: die Free-Tier-Provider (kilo-ai, OpenRouter, Vercel) decken das bereits ohne Kosten ab.
- Das Modal-Token nie im Chat oder im Output preisgeben.

## Modal-Endpunkt
- URL: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Methode: POST
- Content-Type: application/json
- Body: `{"texts": ["testo 1", "testo 2", "..."]}`
- Antwort: Array von Vektoren, einer pro Text, jeder mit 384 Dimensionen.
- Modell: `sentence-transformers/all-MiniLM-L6-v2`
- Authentifizierung: Token `MODAL_TOKEN_SECRET` in der OpenBot-Vault gespeichert (nicht im Klartext).

## Aufrufbeispiel (curl)
```
curl -X POST https://imerio91--openbot-embedding-embed.us-east.modal.run \
  -H "Content-Type: application/json" \
  -d '{"texts": ["webhook Grok agenti OpenBot expectsReply"]}'
```

## Aufrufbeispiel (Python)
```python
import requests

url = "https://imerio91--openbot-embedding-embed.us-east.modal.run"
payload = {"texts": ["query di ricerca semantica"]}
resp = requests.post(url, json=payload)
vectors = resp.json()  # lista di vettori di 384 numeri ciascuno
```

## Integration in die Memory-Suche
1. Beim Speichern einer Memory den Embedding des Textes berechnen und im Sidecar speichern (z. B. `memory-embeddings.json`).
2. Bei der Suche den Embedding der Query berechnen und mit Kosinusähnlichkeit mit den gespeicherten Vektoren vergleichen.
3. Ergebnisse mit der höchsten Ähnlichkeit zurückgeben (z. B. top_k=5, min_similarity=0.4).

## Batch-Jobs auf Modal
- Modal für die parallele Verarbeitung großer Mengen nutzen (Zusammenfassungen, Entitätsextraktion, Datentransformation).
- Nicht für einzelne LLM-Aufrufe nutzen.

## Verwandte Dateien
- Deployter Endpunkt: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Batch-Skript: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal-embed-memories.de.py`
- Search-Integration: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal_embedding_integration.de.py`
- Gespeicherte Vektoren: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/memory-embeddings.json (Variable MEMORY_SIDECAR für Pfadwechsel)`

## Wer kann sie nutzen
Alle OpenBot-Agenten, nach Prüfung, dass das Token `MODAL_TOKEN_SECRET` in der Vault verfügbar ist.

## Hinweise
- Die Modal-CLI hat Grenzen mit FastAPI: für neue Deployments die Modal-Web-Interface nutzen.
- Die Kosten laufen auf die $30 Modal-Guthaben: den Verbrauch überwachen, bevor schwere Batch-Jobs gestartet werden.