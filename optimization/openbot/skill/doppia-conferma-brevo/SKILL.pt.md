---
name: Dupla confirmação Brevo
description: "Configura a dupla confirmação (DOI) da Brevo para as
  inscrições do site: cria o template com o link de confirmação, conecta o
  endpoint DOI ao código, define as variáveis em produção e verifica o fluxo.
  Use-a quando o usuário pedir para ativar a dupla confirmação ou quando uma
  inscrição precisar ser confirmada por email."
---

# Dupla confirmação Brevo

## Procedimento
1. Verifique o acesso à conta Brevo. Use a sessão já aberta; se faltar, peça ao usuário para fazer login (até com Google) e não peça credenciais no chat. Confira se o domínio do remetente está verificado; se não estiver, pare e reporte o que falta. Não envolva o Configurador: é uma configuração da conta, não do PC.
2. Não procure um interruptor de « dupla confirmação » na UI: não existe. Crie em vez disso um template Brevo para a DOI, com assunto e corpo claros e o link de confirmação exatamente `{{ params.DOIurl }}`.
   - Regra: use apenas esse placeholder para o link, caso contrário o contato não é realmente confirmado.
3. Anote o ID numérico do template e passe-o para a aplicação por meio da variável de ambiente `BREVO_DOI_TEMPLATE_ID`; defina também `SITE_URL` com a URL pública do ambiente.
   - Regra: não fixe ID ou URL no código, porque mudam por ambiente e são atualizados sem um novo deploy do código.
4. No código da inscrição, chame o endpoint oficial DOI da Brevo (API v3, `POST /v3/contacts/doubleOptinConfirmation`) passando email, `templateId`, lista de destino e URL de redirecionamento. Leia a chave API de um secret de ambiente.
   - Regra: nunca commite a chave API nem a escreva nos logs.
   - Regra: se `templateId` ou a URL faltarem, o endpoint responde com erro; valide os parâmetros antes da chamada.
5. Mantenha o comportamento anterior quando `BREVO_DOI_TEMPLATE_ID` não estiver configurado: inscreva como antes e registre um aviso.
   - Regra: o fallback evita quebrar ambientes ainda não configurados.
6. Adicione testes com Brevo simulado: verifique que o endpoint DOI seja chamado com o template correto, que o link use `{{ params.DOIurl }}` e que o fallback funcione. Execute testes, lint e typecheck.
   - Regra: não envie emails reais nos testes.
7. Faça commit num branch dedicado e abra a PR. Não faça merge nem deploy sem aprovação explícita do usuário.
8. Após o merge e o deploy autorizados, defina no projeto Cloudflare Pages as variáveis `BREVO_DOI_TEMPLATE_ID` e `SITE_URL` (valores ocultos) e redistribua.
   - Regra: sem redistribuição ficam os valores antigos, mesmo quando as variáveis acabaram de ser adicionadas.
   - Regra: confira os valores antes de salvá-los e não os mostre no chat nem nos logs.
9. Verifique se o domínio responde 200 e se `www` redireciona (301) para a URL pública.
   - Regra: se uma das verificações falhar, pare e reporte, porque a DOI não está acessível.
10. Após verificar o domínio, teste uma inscrição real com um endereço de teste fornecido pelo usuário: verifique o recebimento do email, a abertura do link e a passagem a contato confirmado na lista Brevo.
   - Regra: sem deploy a DOI fica inativa, então não a declare ativa antes deste teste.
   - Regra: se o usuário não fornecer um endereço de teste, declare que o teste não foi feito em vez de dar a DOI como ativa.

## Resultado esperado
Responda em português, conciso. Indique: o que foi criado na Brevo, variáveis de ambiente necessárias, arquivos e PR alterados, verificações executadas e o que espera do usuário (merge, deploy, teste). Use `Cuidado de você:` apenas se houver de fato uma ação do usuário. Evite detalhes inúteis e não repita o que outros bots já disseram.

## Controle final
Antes de encerrar verifique: template com `{{ params.DOIurl }}`; ID em `BREVO_DOI_TEMPLATE_ID`; `SITE_URL` correto; chamada DOI com API key de secret; fallback presente; testes verdes; nenhum merge ou deploy não autorizado; variáveis definidas no projeto Pages e redistribuição feita; domínio 200 e `www` redirecionando; teste de inscrição executado ou declarado como ausente.
