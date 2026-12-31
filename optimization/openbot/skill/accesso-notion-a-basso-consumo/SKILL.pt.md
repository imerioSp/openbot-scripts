---
name: Acesso ao Notion de baixo consumo
description: "Procedimento para encontrar e ler páginas do Notion com as ferramentas MCP (notion-search, notion-fetch), reduzindo o consumo de tokens: uma página de cada vez, extração dirigida, sem re-fetch e gravação da saída enorme num ficheiro local."
example-prompt: Lê a página do Notion 'il progetto (Kurodoko) — Análise detalhada e business case' usando apenas as ferramentas MCP, sem usar o navegador.
---

# Acesso ao Notion de baixo consumo

## Objetivo
Recuperar o conteúdo de uma página do Notion (URL, título, conteúdo) com as ferramentas MCP do Notion, sem desperdiçar tokens: a página é lida no máximo uma vez por turno, só as secções úteis são extraídas, e uma saída enorme é guardada num ficheiro local em vez de ser relida.

## Procedimento
1. Verificar a ligação: em execute, `search({query:"notion"})` para listar as ferramentas `tools.notion[...]`. Se faltarem, usa os conectores Composio (ver a skill "Connettori Notion Linear Jira").
2. Encontrar a página: `tools.notion["notion-search"]({query:"..."})` com o título ou palavras-chave. Obtém-se o URL ou o ID. Não se usa webfetch em URLs `app.notion.com`: essas páginas são privadas e inacessíveis via webfetch.
3. Ler a página: `tools.notion["notion-fetch"]({id: <url o id>})`. Verificar os flags de omissão (`truncated`, `unknown_block_count`, `unknown_block_ids`) e a coerência entre URL e título.
4. Reduzir os tokens:
   - Uma página de cada vez: não repetir o fetch da mesma página no mesmo turno.
   - Da resposta "text" (Notion-flavored Markdown) extrair apenas as secções pedidas; não reler toda a saída.
   - Se a página for enorme e o resultado estiver truncado, guardar toda a saída num ficheiro local (shell/python) e trabalhar no ficheiro.
5. Atualizar: `tools.notion["notion-update-page"]` com o ID da página, depois de verificar os campos a partir do fetch.

## Restrições
- O conteúdo é Notion-flavored Markdown: não o interpretar nem o reescrever com sintaxe Markdown standard inventada.
- Não inventar IDs, propriedades ou valores: reler a partir do esquema ou do resultado.
- Cada dado extraído deve poder ser citado na fonte (página do Notion ou URL verificada).

## Verificação
- A página encontrada tem URL/ID coerente com a pesquisa.
- Os flags de truncation estão verificados.
- O conteúdo extraído provém de um único fetch da página.