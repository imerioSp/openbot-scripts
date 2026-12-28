---
name: Conectores Notion, Linear e Jira
description: "Usar os conectores do Composio para ler e escrever no Notion, Linear e Jira quando os conectores MCP diretos não estão expostos ou dão erro, evitando travar e respeitando os formatos exigidos pelo Linear."
---

# Conectores Notion, Linear, Jira

## Procedimento
1. Verifique os conectores MCP diretos (Notion, Linear, Jira). Se não estiverem expostos ou retornarem erro, passe aos conectores do Composio para ler e escrever (não trave).
2. Antes de criar páginas no Notion ou issues no Linear, verifique os nomes exatos dos campos exigidos pelo schema do tool. Não use `title` para `notion_create_pages` (campo desconhecido).
3. Linear: use apenas labels já existentes. Recupere primeiro as labels disponíveis do time e reutilize-as; `addLabels` falha se uma não existir.
4. Linear: passe `teamId` como UUID (um identificador curto/nome não é aceito).
5. Linear: para cores use apenas valores hexadecimais.
6. Se um tool MCP não estiver disponível na sessão, salve os deliverables em `Shared` como rascunho pronto e importe/publique via Composio, sem esperar.
7. Quando notificar outros bots: uma única mensagem por bot, regra do Composio, `priority false`, nenhuma solicitação de resposta.

## Tratamento de erros
- Erro de validação (`unknown field`, `teamId must be a UUID`, `color must be a hexadecimal color`, label não encontrada): corrija o campo e tente uma vez; se persistir, reporte o erro exato e o payload usado.
- Nunca invente IDs/slugs/tópicos: releia-os do schema ou do resultado anterior.

## Verificação
- Nenhum erro de validação nos campos acima.
- Páginas/issues criadas ou atualizadas e link ou ID anotado no deliverable.
- Uma única mensagem enviada por bot (se necessário).
