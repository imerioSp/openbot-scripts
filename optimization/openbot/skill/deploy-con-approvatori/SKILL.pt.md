---
name: Deploy com aprovadores
description: Leva um deploy para produção após preview verificada, controlos e
  aprovações previstas, com rollback pronto; para a il progetto são necessários os ok
  de Test Engineer e CodeReviewBot. Usa-a para promover uma preview ou um
  deployment Vercel/Cloudflare para produção.
---

# Deploy com aprovadores

## Entrada
- Projeto, ambiente, URL ou id do deployment candidato. Se faltar, pega o último deployment pronto da preview.

## Antes do deploy
1. Identifica o commit e o SHA do candidato. Compara com a produção atual. Regra: não promovas um candidato ambíguo, porque o rollback e a verificação têm de referir-se a um SHA exato.
2. Verifica os checks da CI: nenhum vermelho, nenhum check pendente que bloqueie. Se o bloqueio depende de uma causa externa ao projeto, não faças merge enquanto a causa não estiver resolvida, porque a CI continua a ser a fonte de verdade para o merge.
3. Abre a preview e faz um smoke test curto: home, página principal, assets, consola, mobile. Para o detalhe usa a skill `Smoke test preview`. Regra: não saltes o smoke test, porque um deploy "bem-sucedido" pode ainda servir uma página partida.
4. Confirma que não há migrações destrutivas ou alterações de env não declaradas. Regra: para se aparecerem, porque podem tornar o rollback incompleto ou arriscado.
5. Se a CI estiver bloqueada por causas externas, verifica o build de produção em local e publica ou reutiliza a preview. Regra: o build local verificado só substitui a prova de build, porque a CI continua necessária para o merge mas não deve bloquear a publicação.

## Aprovação
- Prepara um resumo (também com `openbot.ask_ui`) com: o que vai para produção, SHA, URL da preview, riscos, plano de rollback e recomendação. Regra: inclui sempre o plano de rollback, porque é necessária uma saída imediata se a produção degradar.
- Para os deploys da il progetto recolhe os ok explícitos de Test Engineer e CodeReviewBot depois de checks verdes ou, se a CI estiver bloqueada por causas externas, depois de build local verificado e smoke test da preview. Sem os dois ok, para e reporta o bloqueio.
- Uma aprovação vale apenas para esse deployment. Se o SHA mudar, recolhe novamente as aprovações necessárias, porque um novo artefacto pode introduzir regressões diferentes.
- Quando a preview, os controlos (ou a verificação local em caso de bloqueio da CI externa) e as aprovações previstas estiverem em ordem, procede sem esperar outra confirmação do utilizador nem o desbloqueio externo. Regra: não peças confirmações adicionais, porque as aprovações necessárias e o plano de rollback já são o gate previsto.
- Num routine, procede apenas se as aprovações necessárias já estiverem presentes no contexto da routine; caso contrário reporta e para, porque a routine não pode substituir um gate em falta.

## Deploy
1. Promove o deployment com a ferramenta Vercel/Cloudflare ou a CLI do projeto. Regla: promove apenas o deployment candidato aprovado, porque evita publicar um artefacto diferente.
2. Espera o estado final e verifica a URL de produção: status 200, versão/SHA esperado, health check, uma página real. Regra: não declares sucesso apenas pelo estado da plataforma, porque a produção pode responder de forma errada mesmo com o deploy concluído.
3. Verifica o dado real em produção, não só o status: conta e confirma os conteúdos-chave. Regra: confirma o conteúdo, porque o artefacto publicado pode estar incompleto e ainda assim aparecer online.
4. Confirma os logs e os erros de runtime dos primeiros minutos. Regra: monitoriza de imediato, porque os erros de runtime podem aparecer depois do primeiro carregamento.
5. Se algo falhar, executa já o rollback para o deployment anterior e verifica que a produção volte a estar saudável. Regra: faz o rollback antes da análise aprofundada, porque reduz o impacto no utilizador.
6. Se a CI estiver bloqueada por causas externas e tiveres as aprovações previstas, faz o deploy manual, verifica o dado real em produção e deixa a PR aberta. Regra: não feches a PR com o deploy manual, porque o merge continua bloqueado enquanto a causa externa não estiver resolvida.

## Resultado e verificação
- Uma linha: `projeto | ambiente | SHA | URL | check | resultado | rollback`.
- Depois, no máximo 3 pontos: o que mudou, o que fica por confirmar, próximo passo. Indica se foi necessário um deploy manual.
- Se não fizeste deploy, diz claramente e indica o bloqueio.
- Considera o trabalho bem-sucedido apenas se a produção responder corretamente, o SHA/versão corresponder e os conteúdos-chave verificados estiverem presentes; caso contrário reporta o rollback ou o bloqueio.
