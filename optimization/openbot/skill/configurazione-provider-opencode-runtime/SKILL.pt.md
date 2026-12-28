---
name: Configuração do provedor no runtime OpenCode
description: Configura e verifica um provedor no runtime OpenCode e no
  catálogo OpenBot, adicionando as credenciais de servidor e testando o acesso com
  um modelo. Use-a quando um provedor deva ser habilitado, exposto aos
  agentes ou resultar indisponível no runtime.
---

## Procedimento

1. **Declare a ação**
   - Antes de modificar, explique em uma linha o que fará e qual arquivo ou interface tocará.
   - Regra: não modifique a configuração sem aviso prévio, porque o usuário deve poder confirmar o impacto.

2. **Recupere a credencial com segurança**
   - Obtain a chave ou o token do provedor de uma fonte segura (vault ou módulo de segredos). Não a copie no chat, nos logs, nos commits ou no output.
   - Para um provedor personalizado do catálogo OpenBot, faça inserir a chave em Server settings → Providers: não a peça no chat.
   - Regra: nunca exponha a credencial, porque as credenciais não devem ser divulgadas.

3. **Configure o provedor no runtime OpenCode**
   - Modifique `/data/.config/opencode/opencode.json` adicionando ou atualizando a seção do provedor com as credenciais de servidor requeridas. Aplique uma modificação mínima e preserve a estrutura JSON existente.
   - Regra: insira a credencial no arquivo de configuração de servidor do runtime, não apenas no vault por-agente, porque o runtime OpenCode lê as credenciais do arquivo de configuração de servidor.

4. **Exponha o provedor no catálogo OpenBot**
   - Não escreva `openbot-custom-providers-v1.json` a partir da shell: as chaves são cifradas pelo secure storage e há o risco de quebrar os provedores existentes.
   - Faça adicionar o provedor em Server settings → Providers (apenas owner/admin) com a URL base e os modelos, anexando a chave do Vault.
   - Regra: passe pela interface, porque só o app cifra corretamente a chave e preserva os outros provedores.

5. **Reinicie o runtime OpenCode**
   - Reinicie OpenBot/OpenCode após cada modificação do endpoint.
   - Regra: até reiniciar, `openbot.list_models` mostra `models: []` e o provedor não é atribuível aos agentes, porque o OpenCode carrega a última modificação só no reinício ou no fim do turno corrente.

6. **Verifique a visibilidade do provedor**
   - Execute `opencode models` e controle que o provedor e seus modelos estejam listados. Se útil, filtre: `opencode models | grep <provider>`.
   - Controle também `openbot.list_models`: o provedor personalizado deve aparecer com seus modelos, não `models: []`.
   - Decisão: se o provedor não aparecer, verifique a sintaxe e a estrutura do JSON e os campos requeridos antes de repetir o teste, porque uma configuração malformada impede o runtime de carregar o provedor.

7. **Atribua aos agentes só após o carregamento**
   - Atribua o provedor apenas quando os modelos estiverem visíveis; antes controle quantos modelos a cadeia do agente já tem.
   - Regra: não insira um provedor temporário ou com expiração numa cadeia cheia sem pedido explícito, porque é preciso substituir um modelo já testado e programar a remoção antes da expiração.

8. **Teste com uma chamada real**
   - Execute uma chamada real a um modelo pequeno/econômico do provedor (preferencialmente gratuito) com um prompt mínimo.
   - Decisão: se o provedor estiver visível mas o modelo retornar erro de provedor, tente de novo com outro modelo pequeno do mesmo provedor, porque o erro pode depender do modelo específico e não da validade da chave.
   - Regra: não declare a chave inválida após um único fracasso num modelo específico, porque é necessário um segundo resultado sobre o mesmo provedor.

## Resultado esperado
- Reporte uma única linha com: resultado do teste (provedor visível/não visível no runtime e no catálogo, modelo testado, resposta OK ou erro) e caminho da configuração atualizada, sem mostrar o valor da credencial.

## Controle
- `opencode models` lista o provedor esperado.
- `openbot.list_models` mostra o provedor personalizado com os modelos carregados.
- Uma chamada real a um modelo pequeno do provedor retorna uma resposta válida.
- Nenhuma credencial aparece no chat, nos logs ou no output.
