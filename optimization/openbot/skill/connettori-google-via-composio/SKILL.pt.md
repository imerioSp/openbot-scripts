---
name: Conectores Google via Composio
description: "Gera links de autorização do Composio (connect.composio.dev/link/...) para conectar Gmail, Google Drive e YouTube sem usar o navegador, com expiração curta e verificação da ativação; gerencia múltiplas contas distintas por endereço."
---

# Conectores Google via Composio

## Procedimento
1. Para cada serviço solicitado (Gmail, Google Drive, YouTube) e para cada conta, gere um link do Composio `connect.composio.dev/link/...` via a ferramenta de conexão do Composio.
   - Não tente completar a autorização via navegador: a página do Google deve ser aberta apenas pelo usuário.
2. Envie todos os links numa única mensagem, listados por serviço e por conta. Indique a expiração (em 10 minutos): um link expirado deve ser regenerado, não reutilizado.
3. Peça ao usuário para autorizar cada link com a conta Google correta e responder «feito» após cada autorização.
4. Após cada confirmação, verifique imediatamente com a ferramenta do Composio se o conector está ativo. Confirme quais contas estão ativas antes de declarar concluído.
5. Para cada conta além da primeira, gere novos links dedicados.
   - Não atribua aliases: o conector não os aceita; as contas se distinguem pelo endereço.
   - Não reutilize links de contas já conectadas (cada autorização vale para uma única conta).
   - Peça confirmação de qual conta está ativa após a autorização.
6. Após cada verificação, limpe com a ferramenta do Composio as conexões que ficaram pendentes (links não usados ficam pending e confundem o estado).
7. Ao final, o uso acontece diretamente via conector, sem abrir o navegador.

## Restrições
- Nenhum secret no chat.
- Não declare «conectado» sem verificação do Composio.

## Verificação
- Cada conector está ativo no estado do Composio.
- O usuário confirmou a conta correta para cada conexão.
- Contas identificadas por endereço, sem aliases.
- Conexões pendentes removidas.
