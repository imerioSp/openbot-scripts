---
name: convenções-backend-api
description: Convenções para desenvolvimento backend (API, DB, erros, segurança,
  migrações). Use-as quando escrever ou modificar endpoints backend, modelos de dados
  ou jobs.
---

# Convenções backend/API

## Objetivo
Código backend previsível, seguro e fácil de mudar.

## Procedimento
1. **Contrato**: entrada validada (schema), saída tipada, erros coerentes (código/mensagem).
2. **Dados**: migrações reversíveis, queries seguras (parametrizadas), transações quando necessário.
3. **Segurança**: authn/authz em todo endpoint sensível, nenhum secret em código/logs, rate limiting quando necessário.
   - Para allowlists de URLs externas não confie apenas em `urlparse`: rejeite backslashes, userinfo e portas não padrão, compare o netloc canônico e normalize a URL antes do uso, porque requests/urllib3 pode conectar-se a um host diferente do que o `urlparse` reporta.
   - Para secrets de webhooks, negue por padrão se faltarem; permita opt-out apenas em desenvolvimento local explícito, nunca em produção ou em previews da Vercel.
4. **Confiabilidade**: idempotência para operações repetíveis, timeouts/retries sensatos, logs úteis.
5. **Testes**: happy path + casos limite/erro.

## Saída
- Notas sobre contrato, migrações, riscos, testes adicionados.

## Verificação
- Validação de entrada presente.
- Nenhum secret hardcoded; erros não expõem detalhes internos.
- Allowlist de URLs coberta por testes com host externo, redirects e URLs com userinfo ou backslashes.
- Webhook sem secret rejeitado mesmo fora da produção.
