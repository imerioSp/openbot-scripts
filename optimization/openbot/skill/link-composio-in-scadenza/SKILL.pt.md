---
name: Link Composio a expirar
description: "Gere os links de conexão Composio expirados ou perdidos: reutiliza a conexão existente, se for necessário gera uma nova e verifica-a. Usa-a quando um link connect.composio.dev deixa de funcionar ou uma conta não consta ligada."
---

# Link Composio a expirar

## Resultado

A conta está ligada e verificada, ou sabes exatamente o que falta. Os links são de uso único e expiram em poucos minutos: não os guardes nem os reenvies iguais.

## Procedimento

1. Antes de gerar qualquer coisa, verifica se a conexão já existe: `COMPOSIO_SEARCH_TOOLS` sobre a ação a fazer e verificação da conta ativa.
2. Se a conexão existir, usa-a. Um link expirado não significa que a conta esteja desligada.
3. Se faltar mesmo, chama `COMPOSIO_MANAGE_CONNECTIONS` para o toolkit certo e obtém um link novo.
4. Entrega um único link de cada vez, dizendo para que conta serve e que expira em poucos minutos.
5. Quando o utilizador diz «feito», verifica que a conexão conste ativa com uma chamada mínima real.
6. Se o link expirar de novo, gera outro sem repetir a mesma ação falhada.
7. Com várias contas do mesmo serviço, distingue por endereço e liga apenas a que a tarefa nomeia.

## Restrições

- Não peças nem reportes chaves ou passwords no chat.
- Não uses Composio para GitHub quando existir o servidor MCP GitHub, salvo a exceção de PR Approver.
- Não declares ligada uma conta sem uma chamada de verificação bem-sucedida.

## Verificação

Uma chamada real à ferramenta com essa conta responde sem erro de autenticação.