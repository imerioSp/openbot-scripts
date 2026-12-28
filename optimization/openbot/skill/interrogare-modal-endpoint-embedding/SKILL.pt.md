---
name: Interrogar Modal (endpoint de embedding)
description: "Instruções para chamar o endpoint de embedding partilhado no Modal: URL, método POST, corpo JSON, exemplos curl e Python, integração na pesquisa de memórias e batch job. Não usar para inferência LLM."
version: 1
category: integração
tags: [modal, embedding, pesquisa semântica, batch, vetores]
---

# Skill: Interrogar Modal (endpoint de embedding)

## Objetivo
Dar a cada agente OpenBot as instruções para chamar o endpoint de embedding partilhado no Modal, usado para gerar vetores de pesquisa semântica entre memórias, canais e documentos.

## Quando usá-la
- Quando um agente tem de converter um texto em vetor (embedding) para o comparar com outros vetores.
- Quando é necessária pesquisa semântica sobre as memórias OpenBot (search_similar).
- Quando são necessários batch job de processamento paralelo de textos.

## Quando NÃO usá-la
- Não uses o Modal para inferência de modelos LLM: os providers free-tier (kilo-ai, OpenRouter, Vercel) já a cobrem a custo zero.
- Nunca exponhas o token Modal no chat nem no output.

## Endpoint Modal
- URL: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Método: POST
- Content-Type: application/json
- Corpo: `{"texts": ["texto 1", "texto 2", "..."]}`
- Resposta: array de vetores, um por cada texto, cada um com 384 dimensões.
- Modelo: `sentence-transformers/all-MiniLM-L6-v2`
- Autenticação: token `MODAL_TOKEN_SECRET` guardado na Vault do OpenBot (não em texto simples).

## Exemplo de chamada (curl)
```
curl -X POST https://imerio91--openbot-embedding-embed.us-east.modal.run \
  -H "Content-Type: application/json" \
  -d '{"texts": ["webhook Grok agenti OpenBot expectsReply"]}'
```

## Exemplo de chamada (Python)
```python
import requests

url = "https://imerio91--openbot-embedding-embed.us-east.modal.run"
payload = {"texts": ["query di ricerca semantica"]}
resp = requests.post(url, json=payload)
vectors = resp.json()  # lista di vettori di 384 numeri ciascuno
```

## Como integrar na pesquisa de memórias
1. Ao guardar uma memória, calcula o embedding do texto e guarda-o no sidecar (ex. `memory-embeddings.json`).
2. Na pesquisa, calcula o embedding da query e compara-o com os vetores guardados usando similaridade de cosseno.
3. Devolve os resultados com a maior similaridade (ex. top_k=5, min_similarity=0.4).

## Batch job no Modal
- Usa o Modal para processamento paralelo de grandes volumes (resumos, extração de entidades, transformação de dados).
- Não o uses para chamadas LLM individuais.

## Ficheiros relacionados
- Endpoint deployato: `https://imerio91--openbot-embedding-embed.us-east.modal.run`
- Script batch: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal-embed-memories.pt.py`
- Integração search: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/modal_embedding_integration.pt.py`
- Vetores guardados: `/data/OpenBot/Shared/openbot-scripts/optimization/openbot/scripts/memory-embeddings.json (variável MEMORY_SIDECAR para mudar o caminho)`

## Quem pode usá-la
Todos os agentes OpenBot, previa verificação de que o token `MODAL_TOKEN_SECRET` esteja disponível na Vault.

## Notas
- O CLI do Modal tem limites com FastAPI: usa a interface web do Modal para novos deploys.
- Os custos estão sobre os $30 de crédito do Modal: monitoriza o consumo antes de lançar batches pesados.