---
name: Deploy manual do fix SEO
description: "Coordena o deploy manual em produção de um fix SEO quando a CI está
  bloqueada: faz preparar e verificar o fix no FrontendBot, faz publicar pelo
  DevOpsBot uma preview noindex, controla 301, sitemap e feed, e só com os OK dos
  revisores pede o go-live e a riverificação com seo-audit. Usa-o quando um fix
  SEO tem de ir para o ar sem um pipeline de CI funcional."
---

## Procedimento

1. **Enquadra o fix e o bloqueio.**
- Parte do relatório de auditoria: identifica a anomalia, o seu nível P e os URLs envolvidos.
- Confirma que a CI está bloqueada e que o utilizador pediu explicitamente o deploy manual; sem pedido explícito não atives nenhum deploy.
- Se o fix não estiver claro ou faltar uma branch/patch, para e pergunta.

2. **Escreve o brief para o FrontendBot.**
- Indica diagnóstico, comportamento esperado e critérios de aceitação: uma só página canónica para o duplicado, 301 do URL perdedor para o mantido (com e sem a barra final), exclusão dos quase-duplicados, testes.
- Pede em resposta a branch, o commit, o patch aplicável e as evidências de verificação.
- Não escrevas código: o fix é produzido pelo FrontendBot.

3. **Verifica a entrega do FrontendBot.**
- Executa `npm run build`, `npx vitest run`, `npx astro check`.
- Confirma que o URL perdedor não aparece no sitemap nem no feed e que há uma só página para o par.
- Se o build, os testes ou o check falharem, devolve o erro ao FrontendBot e não continues: o deploy manual salta os controlos automáticos da CI.

4. **Faz o handoff para o DevOpsBot.**
- Passa a branch/o commit/o patch e as evidências, pedindo explicitamente: primeiro uma preview com noindex, a produção só depois dos OK explícitos do Test Engineer e do CodeReviewBot, nenhuma alteração na produção antes.
- Faz-te confirmar que ainda não fez deploy: o código tem de existir antes do deploy.

5. **Valida a preview noindex.**
- Verifica o noindex (header ou meta), que o URL antigo responda 301 e que o destino tenha a barra final: um 301 para o URL sem barra produz um segundo 308.
- Verifica uma só entrada no sitemap e no feed e que as outras páginas não tenham mudado.
- Comandos úteis: `curl -sI <url>`, `curl -s <url>/sitemap.xml`, `curl -s <url>/feed.xml`.
- Se o 301 ou os duplicados não estiverem corretos, reporta ao FrontendBot/DevOpsBot e não peças o go-live.

6. **Recolhe os OK explícitos.**
- São necessários os OK do Test Engineer e do CodeReviewBot, além do do utilizador; sem todos não peças a produção.
- Se um revisor pedir alterações, volta ao ponto 3.

7. **Depois do deploy, riverifica o live.**
- Confirma o 200 nas páginas principais e no feed, o 301 desde o URL antigo, uma só entrada no sitemap/feed, os headers de segurança presentes, nenhum noindex.
- Relança o `seo-audit` no live e compara as contagens P1/P2/P3 com a auditoria inicial.
- Usa `check-headers --production` se estiver disponível para os headers.

8. **Fecha o ciclo.**
- Reporta o resultado, o SHA, os URLs da preview e do live, as verificações efetuadas.
- Sinaliza que o deploy manual não fecha a pull request: a branch está em produção mas o main não, por isso deve ser mergeada quando a CI voltar a ficar verde.

## Resultado esperado
- Um resumo breve em italiano para o utilizador: o que foi corrigido, estado do deploy, verificações no live com as contagens P1/P2/P3, o que fica em aberto e o próximo passo.
- Nenhum deploy ou alteração em produção sem pedido explícito e sem os OK dos revisores.

## Como verificar
- **Preview:** noindex ativo, URL antigo em 301 para a página mantida com a barra final, uma só entrada no sitemap e no feed.
- **Live:** páginas e feed em 200, 301 correto, nenhum noindex, headers presentes, `seo-audit` sem regressões e P1 em 0 ou justificadas.
- **Relatório:** cada ação declarada tem uma evidência (comando, URL, contagem).
