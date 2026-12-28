---
name: E2E Playwright com PostgreSQL
description: Executa testes end-to-end com Playwright em um app que exige
  PostgreSQL e uma sessão admin, usando o cluster compartilhado pgtest e um
  banco de dados dedicado apenas com dados fictícios. Use quando os E2E falharem
  ou não iniciarem por falta de banco ou de login admin, ou quando for revisar
  uma PR que toca fluxos autenticados.
---

# Procedimento

## 1. Prepare o ambiente
- Confira os comandos do projeto (package.json, Makefile, CI) e use os previstos para unit, lint, typecheck e build.
- Leia `/data/tools/pgtest/README.md` antes de tocar no cluster.
- Use uma preview local (`astro preview`, `next dev/start` em build local, `vercel preview`) ou um deployment da Vercel do tipo preview.
- Regra: nunca abra domínios de produção; se faltar uma preview, sinalize e pule o teste de navegador.

## 2. Inicie o cluster compartilhado
- `pgtest status`.
- Se estiver desligado: `pgtest start`.
- Anote o estado inicial: serve para a limpeza final.
- Conexão: `postgresql://postgres:<password>@127.0.0.1:5433/<db>`.
- Regra: não reutilize o banco de dados de outros agentes, porque os testes se contaminam entre si; crie um banco dedicado.

## 3. Crie o banco de dados dedicado
- `createdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- Popule com seed ou fixtures apenas com dados fictícios.
- Regra: nada de dados de produção, pessoais ou credenciais reais, porque o banco é compartilhado e temporário.

## 4. Configure a sessão admin
- Gere um hash bcrypt para a senha admin de teste e insira-o no seed ou no banco.
- Verifique a conexão da app ao banco antes de investigar o login.
- Regra: se o login admin falhar, confira primeiro o banco correto e o hash bcrypt válido, pois a sessão não é o problema quando esses estão certos; não contorne a autenticação da app.

## 5. Inicie a app em local
- Aponte a app para o banco dedicado por meio de variável de ambiente (ex. `DATABASE_URL`).
- Aguarde a porta ou o healthcheck responder antes de lançar o Playwright.
- Regra: não altere a lógica de produção, exceto o mínimo para tornar o código testável.

## 6. Execute os E2E
- Smoke: `npx playwright test <spec-smoke> --project=chromium`.
- Spec específico: `npx playwright test <spec> --project=chromium`.
- Para excluir flaky: `npx playwright test <spec> --repeat-each=3`.
- Salve os logs numa pasta temporária (`--reporter=list` ou saída em arquivo).
- Para os fluxos 401 verifique: diálogo de re-login, rascunho e seleção preservados, re-login real.
- Regra: use Chromium como no CI, porque outras engines podem não estar instaladas no job.
- Para testes de iPhone com WebKit use o wrapper que configura Xvfb e deixa `headless: false`, pois sem display o navegador não inicia.

## 7. Limpeza
- Pare a app.
- `dropdb -h 127.0.0.1 -p 5433 -U postgres <progetto>_te_<contesto>`
- `pgtest stop` apenas se o cluster estava desligado antes do run; caso contrário, deixe-o ligado.
- Regra: não pare um cluster já ativo, porque interrompe o trabalho de outros agentes.

# Resultado
- Report por ticket ou projeto: PASS/FAIL, comando executado, número de testes, evidência essencial e logs.
- Se um teste ficou vermelho, reporte o comando que falhou e a saída essencial, sem seguir em frente em silêncio.
- Não faça merge, deploy, PR nem issue sem ok explícito.
- Se não há nada a reportar, use `routine_no_update`.

# Verificação
- O spec específico passa 3 de 3 vezes sem flaky.
- O banco dedicado é eliminado e o cluster está no estado inicial.
- O report cita os links para logs ou PR e a contagem de testes verdes.
