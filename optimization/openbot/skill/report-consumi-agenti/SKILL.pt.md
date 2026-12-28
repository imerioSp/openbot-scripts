---
name: report-consumi-agenti
description: "Usa-a quando o utilizador ou o Orchestrador perguntam quantos tokens e créditos os agentes consumiram (hoje, ontem, por bot ou por modelo), uma comparação entre dias ou quão fiável é um modelo. Lê a base de dados local do OpenBot com um script Python e devolve uma tabela sintética com um índice de fiabilidade por modelo."
---

# Relatório de consumos dos agentes

Objetivo: dar números reais sobre os consumos, sem os inventar e sem abrir o browser.

## Fonte dos dados
- DB local: Linux `/data/.config/OpenBot/openbot.db` (ou `~/.config/OpenBot/openbot.db`); Windows `%APPDATA%\OpenBot\openbot.db`. Tabela `agent_usage_records` (apenas leitura). Override: variável `OPENBOT_DB`.
- Colunas: `agent_id`, `provider`, `model`, `occurred_at` (UTC), `tokens_json`, `estimated_cost_usd`, `rate_basis`.
- `tokens_json` chaves: `uncachedInput`, `cachedInput`, `cacheCreation`, `output` (total = soma das quatro).
- Fiabilidade: também `projection_turns` (estado dos turnos) e `agent_usage_activity` (modelo por turno).
- Nenhum tool OpenBot expõe estes números: usa sempre estas tabelas.

## Passos
1. Executa `python3 scripts/usage_report.pt.py` (no Windows: `py`). Imprime totais de hoje e de ontem (fuso Europe/Rome), por bot e por modelo, e no fim a fiabilidade dos modelos.
2. Período diferente: passa as datas `YYYY-MM-DD YYYY-MM-DD`.
3. Converte `agent_id` em nomes legíveis com `openbot.list_agents`.
4. Sinaliza sempre: os tokens incluem o input em cache; os custos são 0 quando os modelos são gratuitos.

## Fiabilidade dos modelos (índice IA)
Medida nos últimos 30 dias (variável `RELIABILITY_DAYS` para mudar a janela), por modelo:

- **Chamadas vazias**: registo de consumo com 0 tokens, ou seja chamadas sem resposta útil. Taxa = vazias / chamadas.
- **Turnos falhados**: turnos com estado `failed` atribuídos ao modelo ativo na última atividade do turno. Taxa = falhados / turnos. Os turnos `interrupted` (parados pela pessoa) não contam.
- **Abandonos**: turnos em que o modelo foi substituído por outro modelo (fallback). Taxa = abandonos / turnos.

Fórmula: `IA = 100 - %chamadas vazias - %turnos falhados - 0.5 x %abandonos`, limitada a 0-100.

- **ALTA**: IA >= 90, **MÉDIA**: 70-89, **BAIXA**: < 70.
- Abaixo de 10 amostras (chamadas + turnos) o modelo é "dados insuficientes": sem juízo.
- Um turno com vários modelos conta para cada um; o falhado vai só para o último.
- É um proxy: um turno falhado pode depender também de erros de ferramentas ou do contexto, não só do modelo. Com poucas amostras o índice é ruidoso.

## Restrições
- Nenhuma escrita na base de dados (apenas SELECT).
- Uma única mensagem ao utilizador, tabela curta (máx. 10 linhas), em italiano.
- Não releia chat ou transcript: os números saem da base de dados.
- Se o DB ou o script faltar, reporta-o com o caminho esperado e para (não inventes números).
