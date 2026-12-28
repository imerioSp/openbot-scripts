---
name: IndexNow para site estático
description: Ativa o IndexNow num site estático com ficheiro de chave público, script que envia apenas os URLs novos ou alterados e steps de CI após o deploy. Usa-a quando tiveres de notificar a Bing ou outros motores em cada publicação.
example-prompt: Ativa o IndexNow no site estático e verifica que a chave é servida e que o envio funciona.
---

# IndexNow para site estático

Resultado: o site serve `https://<host>/<chave>.txt` e em cada deploy notifica o motor apenas os URLs novos ou alterados; uma segunda execução sem alterações não envia nada.

## 1. Identifica a raiz estática e o deploy

- Encontra o diretório que acaba mesmo no deploy (ex. `public/` do Astro/Vite, `dist/` do build) e o workflow que publica.
- A chave deve ficar na raiz servida: um ficheiro em `src/` não é publicado.
- Regra: não notifiques URLs de preview ou noindex, porque consomem quota sem poder ser indexados.

## 2. Gera a chave e o ficheiro

- 32-128 caracteres hexadecimais: `openssl rand -hex 32`.
- Cria `<raiz-estática>/<chave>.txt` contendo apenas a chave.
- Regra: a chave é pública por definição; não a trates como um segredo e não inventes tokens ou credenciais.

## 3. Escreve o script de envio

Cria `scripts/indexnow.mjs` que:

1. lê os URLs do sitemap do build (ou da lista das páginas publicadas);
2. carrega o estado guardado (`.indexnow-state.json`, mapa URL -> hash ou timestamp);
3. compara e mantém apenas os URLs novos ou com conteúdo alterado;
4. se a lista estiver vazia, sai sem chamar a API;
5. caso contrário faz POST para `https://api.indexnow.org/indexnow` com header `Content-Type: application/json; charset=utf-8` e body `{ host, key, keyLocation, urlList }`;
6. guarda o estado atualizado apenas após uma resposta 200/202.

- `host` é o domínio sem esquema nem path; `keyLocation` é o URL absoluto HTTPS do ficheiro de chave; `urlList` contém URLs absolutos.
- Regra: não envies todos os URLs cada vez, caso contrário a comparação é inútil e o motor recebe apenas ruído.
- Regra: não guardes o estado se a API falhar, caso contrário os URLs perdidos nunca voltarão a ser enviados.

## 4. Adiciona o step em CI após o deploy

- No job de produção, após o deploy: restaura o estado da cache com `key: indexnow-state-${{ github.run_id }}` e `restore-keys: indexnow-state-`, executa o script e depois guarda a cache com a mesma key.
- Regra: uma key única por run mais um prefixo em `restore-keys` é necessário porque uma cache já existente não pode ser sobrescrita.
- Regra: o step corre apenas em produção, nunca nas preview.

## 5. Verificação

- `curl -s https://<host>/<chave>.txt` devolve a chave e a resposta é 200.
- Executa o script: a API responde 200/202.
- Executa de novo sem alterações: não deve partir nenhum pedido.
- Regra: 200/202 confirma o envio, não a indexação; o motor pode ainda assim decidir não indexar.