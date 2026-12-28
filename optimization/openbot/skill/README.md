# Skill OpenBot (indice)

Le skill OpenBot sono nelle rispettive cartelle sotto `../scripts/<nome>/SKILL.it.md` (originale in italiano; esiste anche `SKILL.en.md` in inglese per 13 routine).

| Skill | Percorso | Cosa fa | Uso |
|---|---|---|---|
| activepieces-ottimizza-flussi | `../scripts/activepieces/SKILL.it.md` | Elenca automazioni Activepieces e verifica overlap con altri servizi. | `openbot.run_routine activepieces-ottimizza-flussi` |
| agno-memory-integrazione | `../scripts/agno/SKILL.it.md` | Verifica coerenza memorie Mem0 cross-turn e stima token/tag. | `openbot.run_routine agno-memory-integrazione` |
| hermes-extraction-patterns | `../scripts/hermes/SKILL.it.md` | Estrae pattern ricorrenti da prompt/istruzioni agenti. | `openbot.run_routine hermes-extraction-patterns` |
| langgraph-ridisegno-chain | `../scripts/langgraph/SKILL.it.md` | Ridisegna catene agenti in grafo DAG con fallback/retry. | `openbot.run_routine langgraph-ridisegno-chain` |
| monitoraggio-consumi-token-giornaliero | `../scripts/monitoraggio_token/SKILL.it.md` | Riepilogo consumi token da `openbot.db` e salva riassunto Mem0. | `openbot.run_routine monitoraggio-consumi-token-giornaliero` |
| n8n-workflow-ottimizzazione | `../scripts/n8n/SKILL.it.md` | Analizza workflow n8n per nodi ridondanti/accorpamenti. | `openbot.run_routine n8n-workflow-ottimizzazione` |
| openclaw-route-messages | `../scripts/openclaw/SKILL.it.md` | Routing intenti messaggi chat per keyword verso handler. | `openbot.run_routine openclaw-route-messages` |
| pydantic-schema-prompt | `../scripts/pydantic-ai/SKILL.it.md` | Genera/valida schemi typed per prompt e usage records. | `openbot.run_routine pydantic-schema-prompt` |
| smolagents-ottimizza-prompt | `../scripts/smolagents/SKILL.it.md` | Compatta prompt e stima risparmio token. | `openbot.run_routine smolagents-ottimizza-prompt` |
| triage-jira-myp-veloce | `../scripts/triage_jira/SKILL.it.md` | Triage rapido issue Jira MYP (assegna/commenta/blocca). | `openbot.run_routine triage-jira-myp-veloce` |

Script OpenBot senza SKILL (né .it né .en): `../scripts/modal-embed-memories.py`, `../scripts/modal_embedding_integration.py` (vedi `docs/modal-embed-memories.md` e `docs/modal_embedding_integration.md`).
