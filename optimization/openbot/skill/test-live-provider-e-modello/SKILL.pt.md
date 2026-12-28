---
name: Test live provider e modelo
description: "Verifica em poucos minutos que um provider ou modelo AI responda mesmo
  com a chave configurada: presença da chave, chamada mínima real, controlo da resposta
  e do nome do modelo, gestão de IDs de modelo anómalos no catálogo e relatório com
  resultado. Usa-o quando mudares de modelo ou provider, uma chave estiver suspeita, um
  agente ficar bloqueado ou o catálogo mostrar IDs de modelo estranhos."
---

# Test live provider e modelo

## Objetivo

Distinguir depressa três casos: chave em falta ou errada, provider correto mas modelo
erróneo ou em erro, ou tudo a funcionar. Nada de testes teóricos: uma chamada mínima real.

## Workflow

1. **Identifica a configuração esperada**
   - Provider exato, id do modelo exato (com variante eventual), conta ligada.
   - Cuidado com nomes parecidos: um provider pode alojar modelos com prefixo diferente. Verifica o id no catálogo (`openbot.list_models`) antes do teste.
   - **IDs anómalos no catálogo**: se um ID aparecer corrompido (prefixo alterado, caracteres estranhos), não corrijas os dados de imediato. Testa no runtime ambas as formas: frequentemente chegam ao mesmo modelo e é só um bug de visualização.
   - **Correção**: em Server settings > Providers modifica só o ID que o runtime não resolve, por exemplo um nome truncado a que falta um carácter. Deixa os restantes IDs inalterados, mesmo que o catálogo os mostre mal.

2. **Verifica a chave**
   - As chaves e contas lêem-se do OpenBot Vault ou dos providers configurados (`openbot.list_api_keys`), nunca do chat nem de ficheiros de texto.
   - Nunca imprimas a chave, nem parcial: reporta apenas presente/ausente e a conta.

3. **Chamada mínima real**
   - Um prompt muito curto (« responde só com OK») no modelo indicado.
   - Regista: latência, resposta, eventual erro textual completo (401/403 = chave; 404 = modelo ou base URL; 429 = limite/quota; timeout = rede).
   - Verifica também o conteúdo: um 200 com resposta vazia (reasoning que consome todos os tokens) é um fracasso prático, não um OK.
   - Se existir um endpoint de listing do provider, verifica que o modelo apareça.

4. **Teste do caso de uso**
   - Uma segunda chamada pequena mas típica (p. ex. um tool call ou um JSON estruturado) só se o modelo servir para isso.
   - Confirma que a resposta venha do modelo certo: alguns gateways remapeiam silenciosamente para um default.

5. **Relatório**
   - Resultado: OK / chave / modelo / quota / rede.
   - Provider, modelo, conta, latência.
   - Se falhar: a mensagem de erro exata e a correção proposta (nova chave, outro modelo, outro provider, ID a corrigir em Server settings > Providers).
   - Se funcionar: se é bom candidato primário ou apenas fallback.
   - Se o catálogo mostrar um ID anómalo mas o runtime responder com ambas as formas, assinala como bug de visualização: não proponhas alterações nos dados.

## Regras

- Nunca testees contra serviços externos com efeitos secundários: só chamadas de leitura ou geração mínima.
- Não cole chaves em comandos, logs ou relatório.
- Se o provider estiver no limite do pool free, diz: um teste « falhado » por quota não significa chave partida. Mesmo um modelo "free" pode responder 429 por limite diário ou quota esgotada.
- Para modelos de reasoning define um budget output suficiente no teste: caso contrário o modelo pode gastar todos os tokens no reasoning e devolver conteúdo vazio.
- Não modifiques a configuração dos providers sem confirmação explícita: em Server settings > Providers corrige só o ID que o runtime não resolve.

## Verificação de sucesso

Existe uma chamada real bem sucedida no modelo indicado, ou um erro reproduzido com a
causa exata e a correção proposta.