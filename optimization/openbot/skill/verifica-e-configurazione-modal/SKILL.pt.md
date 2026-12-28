---
name: Verificação e configuração de Modal
description: "Verifica e configura Modal quando o CLI não é compatível:
  confirma a key no vault, usa a interface web para endpoints e testes, e valida
  inference e batch processing."
---

# Verificação e configuração de Modal

## Quando usar
Usa este procedimento quando o deploy via CLI do Modal encontra problemas de
compatibilidade (p. ex. Python 3.12, entrypoints de FastAPI), ou quando precisas de testar
modelos em inference e batch processing sem depender do CLI.

## Procedimento

1. **Verifica a Modal key no vault**
   - Confirma que a chave Modal esteja presente no vault do perfil de utilizador.
   - Se faltar, pede-a ao utilizador ou faz com que faça o sign-in em modal.com.
   - Nunca exponhas a chave no chat.

2. **Verifica o estado da conta Modal**
   - Acede ao dashboard web do Modal com a chave verificada.
   - Confirma que não haja apps ou endpoints já em deploy em conflito.

3. **Escolhe CLI ou interface web**
   - Se o CLI `modal` funcionar sem erros de entrypoint ou de versão de Python, usa
     `modal deploy` ou `modal serve`.
   - Se o CLI assinalar erros de compatibilidade (p. ex. « no entrypoints », Python 3.12,
     FastAPI), passa à interface web do Modal (modal.com) para criar endpoints e testar
     modelos.

4. **Cria o endpoint ou a função pela interface web**
   - No dashboard do Modal, cria o endpoint para a inferência do modelo, o batch job ou o
     embedding partilhado.
   - Configura o runtime e as dependências necessárias.

5. **Testa o fluxo end-to-end**
   - Invoca o endpoint criado e verifica que responda corretamente.
   - Se o fluxo incluir OpenBot, verifica que o payload chegue e que a assinatura (HMAC ou
     « Use the sender's secret ») esteja configurada.

6. **Documenta os resultados e avalia custo/benefício**
   - Compara o consumo e os custos do Modal com os providers free-tier atuais.
   - Decide se aplicar o Modal a novos fluxos ou ficar pelo webhook já funcional.

## Regras
- Verifica sempre a Modal key no vault antes de continuar → evita falhas de autenticação e
  exposição acidental de segredos.
- Não uses o CLI se assinalar erros de entrypoint ou de versão de Python → o deploy
  falharia e exigiria workarounds complexos.
- Prefere a interface web quando o CLI não é compatível → permite testar inference e batch
  mesmo sem deploy via CLI.
- Nunca exponhas tokens ou chaves no chat → protege as credenciais da conta.
- Compara custos e integração com os providers free-tier antes de alargar o uso do Modal →
  evita despesas inúteis sem benefícios mensuráveis.

## Resultado esperado e verificação
- A Modal key está verificada e ativa no perfil correto.
- O endpoint ou a função Modal está criado (via CLI se compatível, senão via web interface).
- Uma chamada de teste ao endpoint devolve resposta 200 e o payload chega ao destino.
- Os custos estimados são comparados com os providers free-tier e documentados.