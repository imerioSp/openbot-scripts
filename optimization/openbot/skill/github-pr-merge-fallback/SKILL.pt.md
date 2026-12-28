---
name: GitHub PR merge fallback
description: "Executa o merge de uma pull request quando a integração GitHub retorna 403, usando as API REST com token obtido da Vault. Usa-a quando o merge automático falha por permissões da integração numa PR com CI verde."
---

# GitHub PR merge fallback

## Quando usá-la
- Merge automático falhado com `403 Resource not accessible by integration` numa PR com CI verde.
- Não usar para forçar uma PR não mergeável ou com CI vermelho.

## Procedimento
1. **Verifica o CI** (GitHub Actions/Vercel ou outros checks). Prossegue apenas se todos os checks exigidos estão verdes e a PR é mergeável.
   - CI vermelho/em curso ou conflitos: para e reporta (o merge via API não evita os controlos).
2. **Tenta o merge normal** via integração GitHub.
   - `403 Resource not accessible by integration` → passa para o fallback.
   - `405` não mergeável → verifica conflitos/estado dos checks, não tentes por tentativa e erro.
3. **Token da Vault** (secret manager), nunca do chat. Atribui-o a uma variável de ambiente (`$TOKEN`) e nunca o imprimas (nem no output, nem no log, nem na mensagem final).
4. **Merge via REST** (método `merge` por omissão; usa `squash` ou `rebase` apenas se a repo ou o utilizador o pedir):
   ```bash
   curl -s -X PUT "https://api.github.com/repos/{owner}/{repo}/pulls/{n}/merge" \
     -H "Authorization: token $TOKEN" \
     -H "Accept: application/vnd.github+json" \
     -d '{"merge_method":"merge"}'
   ```
   - Se um tool MCP não estiver no catálogo, carrega-o primeiro com `tool_search` e usa o nome qualificado exato.
5. **Confirmação**: lê a resposta JSON (`merged: true` e `sha`). Se `merged: false`, lê a mensagem e corrige a causa antes de repetir (uma vez).
6. **Rastreabilidade**: passa a issue/task ligada a Done; cria uma issue residual se necessário.
7. **Reporte**: uma única mensagem ao utilizador (italiano) com a PR mergeada, SHA, CI verde, o que resta.

## Verificação
- `merged: true` e SHA presente na resposta da API.
- PR fechada e mergeada no GitHub.
- CI verde na branch de destino após o merge.
- Issue ligada a Done.
- Nenhum secret no chat/log.