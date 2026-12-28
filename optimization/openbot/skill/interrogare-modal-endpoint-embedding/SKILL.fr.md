---
name: Interroger Modal (endpoint d'embedding)
description: "Instructions pour appeler l'endpoint d'embedding partagé sur Modal : URL, méthode POST, corps JSON, exemples curl et Python, intégration dans la recherche de mémoires et batch job. Ne pas utiliser pour l'inférence LLM."
version: 1
category: intégration
tags: [modal, embedding, recherche sémantique, batch, vecteurs]
---

# Skill : Interroger Modal (endpoint d'embedding)

## Objectif
Fournir à chaque agent OpenBot les instructions pour appeler l'endpoint d'embedding partagé sur Modal, utilisé pour générer des vecteurs de recherche sémantique entre mémoires, canaux et documents.

## Quand l'utiliser
- Quand un agent doit convertir un texte en vecteur (embedding) pour le comparer à d'autres vecteurs.
- Quand il faut une recherche sémantique sur les mémoires OpenBot (search_similar).
- Quand il faut des batch job de traitement parallèle de textes.

## Quand NE PAS l'utiliser
- N'utilise pas Modal pour l'inférence de modèles LLM : les providers free-tier (kilo-ai, OpenRouter, Vercel) la couvrent déjà à coût nul.
- N'expose jamais le token Modal dans le chat ni en output.

## Endpoint Modal
- URL : `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Méthode : POST
- Content-Type : application/json
- Corps : `{"texts": ["texte 1", "texte 2", "..."]}`
- Réponse : tableau de vecteurs, un par texte, chacun de 384 dimensions.
- Modèle : `sentence-transformers/all-MiniLM-L6-v2`
- Authentification : token `MODAL_TOKEN_SECRET` sauvegardé dans la Vault d'OpenBot (pas en clair).

## Exemple d'appel (curl)
```
curl -X POST https://imerio91--openbot-embedding-embed.us-east.modal.run \
  -H "Content-Type: application/json" \
  -d '{"texts": ["webhook Grok agenti OpenBot expectsReply"]}'
```

## Exemple d'appel (Python)
```python
import requests

url = "https://imerio91--openbot-embedding-embed.us-east.modal.run"
payload = {"texts": ["query di ricerca semantica"]}
resp = requests.post(url, json=payload)
vectors = resp.json()  # lista di vettori di 384 numeri ciascuno
```

## Comment intégrer dans la recherche de mémoires
1. Au moment de sauvegarder une mémoire, calcule l'embedding du texte et sauvegarde-le dans le sidecar (ex. `memory-embeddings.json`).
2. À la recherche, calcule l'embedding de la requête et compare-le aux vecteurs sauvegardés avec une similarité cosinus.
3. Retourne les résultats avec la similarité la plus haute (ex. top_k=5, min_similarity=0.4).

## Batch job sur Modal
- Utilise Modal pour le traitement parallèle de grands volumes (résumés, extraction d'entités, transformation de données).
- Ne l'utilise pas pour des appels LLM unitaires.

## Fichiers liés
- Endpoint déployé : `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Script batch : `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal-embed-memories.fr.py`
- Intégration search : `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal_embedding_integration.fr.py`
- Vecteurs sauvegardés : `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/memory-embeddings.json (variable MEMORY_SIDECAR pour changer de chemin)`

## Qui peut l'utiliser
Tous les agents OpenBot, après vérification que le token `MODAL_TOKEN_SECRET` est disponible dans la Vault.

## Notes
- La CLI Modal a des limites avec FastAPI : utilise l'interface web de Modal pour les nouveaux déploiements.
- Les coûts portent sur les $30 de crédit Modal : surveille la consommation avant de lancer des batch lourds.