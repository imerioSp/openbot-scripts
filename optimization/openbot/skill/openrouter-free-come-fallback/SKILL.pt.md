---
name: OpenRouter como fallback
description: Configure os modelos gratuitos OpenRouter como fallback no OpenCode por meio de um proxy local que reescreve /v1 para /api/v1 e um provider personalizado na interface, sem modificar o runtime nem gastar nada.
---

# OpenRouter como fallback

## Procedimento

1. Verifique o acesso direto à API do OpenRouter usando a chave já presente no Vault (`OPENROUTER_API_KEY`), sem Mostrá-la. Teste cada modelo candidato `:free` com uma chamada real e conserve apenas aqueles que respondam corretamente.
   - Regra: nunca inclua modelos não testados ou aqueles com 429, timeout, erro 400 ou resposta vazia.

2. Inicie um proxy local persistente em `127.0.0.1:8788`.
   - Deve encaminhar para `https://openrouter.ai`.
   - Deve reescrever o prefixo do caminho `/v1` para `/api/v1`.
   - Deve preservar o header `Authorization` e outros headers da requisição.
   - Regra: não modifique o binário ou runtime do OpenCode; o proxy é a única correção de caminho.

3. Verifique o proxy antes de mexer na configuração.
   - Verifique se o processo está ativo.
   - Execute um teste de chamada para o proxy e confirme HTTP 200.
   - Regra: se o proxy não responder, pare e restaure o estado anterior; não adicione providers não funcionais.

4. Adicione OpenRouter como provider personalizado da interface OpenCode, sem modificar manualmente o `opencode.json`.
   - Caminho UI: Configurações do servidor > Providers > Provider personalizado > Adicionar.
   - Nome: `openrouter-proxy`.
   - Tipo: OpenAI-compatible.
   - Base URL: `http://127.0.0.1:8788/v1`.
   - API key: selecione `OPENROUTER_API_KEY` do Vault; não cole em texto claro.
   - Modelos: apenas os modelos `:free` já testados e funcionando.
   - Regra: uma entrada escrita à mão no arquivo não é lida sem reinício e sem secret cifrado; use sempre a UI.

5. Apresente os elementos em formato copiável: nome do provider, tipo, URL de base, referência à chave no Vault e lista exata de modelos.
   - Regra: nunca expose o valor da chave.

6. Verifique se o provider aparece no catálogo (`list_models`).
   - Se não aparecer, o runtime carrega providers no início e não atualiza dinamicamente.
   - Regra: não reinicie o processo principal sem OK explícito do usuário, pois interrompe os agentes em produção.

7. Teste cada modelo através do runtime, não apenas via curl ou proxy.
   - Use o formato `openrouter-proxy/<modelo>`.
   - Aceite apenas modelos que retornem uma resposta válida.
   - Regra: exclua modelos com rate limit, timeout ou erro 400, mesmo que funcionem via API direta.

8. Atualize as cadeias de agentes apenas após a verificação runtime.
   - Adicione modelos funcionando como fallbacks.
   - Mantenha as cadeias operacionais existentes até o novo provider estar confirmado no catálogo.
   - Regra: sem gastos; use apenas modelos `:free`.

9. Mantenha o proxy em execução.
   - Verifique periodicamente se o processo está em execução e retorna HTTP 200.
   - Regra: se o proxy parar, os modelos `openrouter-proxy` ficarão inutilizáveis; não remova fallbacks existentes antes de confirmar a restauração.