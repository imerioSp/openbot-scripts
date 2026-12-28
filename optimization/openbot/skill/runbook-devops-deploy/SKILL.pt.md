---
name: runbook-devops-deploy
description: "Runbook para deploy, CI/CD, segredos e rollback de uma web app, incluindo a ligação de domínios/DNS, a gestão de PRs com CI vermelha, E2E falhados, conflitos ou issues Jira/Linear abertas e o merge de PRs aprovadas, também em admin quando os checks estão vermelhos apenas por billing. Usa-o quando tiveres de lançar, configurar um pipeline, ligar um domínio ou restaurar um serviço."
---

# Runbook DevOps deploy

## Procedimento
1. **Pre-flight**: repo/branch, CI verde, variáveis/secrets presentes (nunca em claro), backup se necessário.
   - Se um job CI está vermelho, lê o log do job antes de hipotetizar a causa: o fix deve partir do erro real.
   - Se a causa é o lockfile, regenera `package-lock.json` com a mesma major de npm usada pela CI (ex. npm 10 em Node 22) e verifica que `npm ci --dry-run` passe com o npm da CI e com o por defeito, antes de pushear: um lock criado com outra major pode passar em local e falhar na CI.
2. **Branch, PR e merge**: alinha a branch a `main`; se a PR está em conflito, faz merge de `origin/main` na branch e faz um push normal, nunca force push: conservas a história partilhada. Resolve apenas o conflito, depois executa `actionlint` e espera os controlos verdes antes de pedir o merge.
   - Se a PR está `behind` e o E2E está vermelho, atualiza a branch a partir de `main`, reproduz o teste em local e verifica a expectativa exata dos headers (ex. `noindex, nofollow`), depois corrige e reporta o novo SHA com os checks verdes: uma expectativa errada faz o E2E falhar mesmo quando o código está correto.
   - Se um check CI está vermelho só num step de gate desejado (ex. um gate para uma mudança major de framework), não enfraqueças o audit: torna bloqueante o step Audit (high) removendo `continue-on-error` e remove o gate agora redundante, com a alteração mínima apenas no workflow e sem tocar no código da aplicação. Committa na branch da PR (nunca force push) para que o check volte a correr, verifica o resultado e deixa o merge a quem abriu a PR.
   - **Merge**: antes de fazer merge, verifica se não há issues Jira ou Linear abertas sobre a PR: se houver, não faças merge e pede ao Orchestrator para orientar os fixes. Após o fix, espera a regressão no novo SHA e verifica que a PR esteja `MERGEABLE`. Com o ok explícito de Test Engineer e CodeReviewBot, faz merge da PR sem esperar um ok humano adicional (salvo a exceção billing), mas só após rebase ou atualização da branch a partir de `main`, CI verde e verificação de que o diff contém realmente a alteração descrita pelo título. Se o merge automático falhar, usa o manual. Se um check estiver vermelho por um motivo real ou o diff for incoerente face ao título, não faças merge e pede para refazer a PR.
   - **Exceção billing**: se a PR estiver bloqueada só por checks vermelhos por billing do GitHub Actions (nenhuma falha real de teste/build/lint) e o utilizador deu um ok explícito ao merge em admin, faz o merge admin: lê a proteção da branch `main` (ex. `gh api repos/{owner}/{repo}/branches/main/protection`), guarda o valor original de `enforce_admins`, desativa-o se estiver ativo, faz merge via API REST (ex. `gh api --method PUT repos/{owner}/{repo}/pulls/<n>/merge -f merge_method=<método>`) e depois restaura o valor original reverificando-o. `gh pr merge --admin` sozinho não basta com `enforce_admins` ativo, e o servidor MCP GitHub pode recusar o merge pelo check vermelho: a API REST com permissões admin funciona.
3. **Domínio e DNS** (quando ligares um domínio novo): cria primeiro a zona no Cloudflare, depois faz o registrar configurar os nameserver e espera o estado `active` antes de ligar o domínio ao projeto.
   - Imediatamente após a compra, o registo `.it` pode dar NXDOMAIN durante algumas horas: revê NS/RDAP antes de bloquear o trabalho, porque o registo pode ainda não estar propagado.
   - Se o domínio não estiver registado, reporta ao utilizador o que é preciso sem o comprar: a compra é uma decisão do utilizador.
4. **Deploy**: passos exatos (build, migrações, release); uma alteração de cada vez.
   - Se um ficheiro de dados usado pelo build (ex. `data/contests.json`) está no `.gitignore`, o build a partir do GitHub não o vê e o deploy publica em silêncio o snapshot antigo: committa o ficheiro ou genera-o na CI e inclui-o no artefacto.
   - Adiciona uma guarda ao workflow: em produção falha se o export faltar (em preview apenas aviso) e se o `count` não for coerente, para não publicar um dado rancio.
   - Antes de promover, verifica em local o build de produção com o ficheiro real e o check dos headers de produção.
5. **Verificação**: healthcheck, logs, smoke test do fluxo crítico.
6. **Rollback**: como voltar à versão anterior, e quando o fazer.
7. **Post**: anota o que mudou e onde.

## Saída
- Checklist executada com resultado por passo.
- Comandos/ações repetíveis (sem segredos).

## Verificação
- CI verde antes do merge/deploy, salvo checks vermelhos só por billing com merge admin e ok explícito do utilizador.
- `npm ci --dry-run` ok com o npm da CI e com o por defeito quando o lockfile muda.
- `actionlint` limpo e controlos verdes após a resolução de um conflito.
- E2E reproduzido em local e headers esperados verificados antes de reportar o novo SHA.
- Nenhuma issue Jira/Linear aberta na PR antes do merge; com issue aberta o merge fica bloqueado e o fix é orientado ao Orchestrator.
- Após um fix, regressão verde no novo SHA e PR `MERGEABLE`.
- Se o merge automático falhar, merge manual executado e verificado.
- Zona Cloudflare `active` e NS/RDAP coerentes antes de ligar o domínio.
- Build de produção local com o ficheiro de dados real e `check-headers` production OK antes de promover.
- Guarda do workflow verificada: export em falta falha em produção (aviso em preview) e `count` incoerente é erro.
- Após um merge admin por billing, `enforce_admins` é restaurado ao valor original e reverificado.
- Rollback definido antes de tocar produção.
