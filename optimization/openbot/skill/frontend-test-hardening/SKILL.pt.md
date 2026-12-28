---
name: Frontend test hardening
description: "Endurece os testes frontend em jsdom: seletores por papel e rótulo
  acessível, timers falsos para contagens regressivas e testes temporais, href
  independentes do fuso horário e da locale, DOM e init recriados para cada teste,
  asserções sobre o estado real (aria-busy, aria-invalid, focus). Use-a quando
  escrever ou corrigir testes UI jsdom frágeis ou flaky."
---

# Frontend test hardening (jsdom)

## Procedimento

1. **Inspecione a suite existente.** Abra o arquivo de teste e classifique cada teste por tipo de fragilidade: seletores CSS, dependência do tempo, dependência de fuso/locale, estado compartilhado, asserções sobre classes. Decida para cada um se deve ser reescrito.

2. **Substitua os seletores frágeis.** Use primeiro `getByRole` com o nome acessível, depois `getByLabelText` para os campos, `getByText` para o conteúdo; adicione `data-testid` somente quando não existir um nome acessível estável.
   - Regra: não usar classes nem `nth-child`, elas quebram a cada refatoração do markup.

3. **Isole o tempo.** Em `beforeEach`: `vi.useFakeTimers()`. Para contagens regressivas e prazos: `vi.advanceTimersByTime(ms)` e asseria o valor esperado. Em `afterEach`: `vi.useRealTimers()`.
   - Regra: sem a restauração em `afterEach`, os testes seguintes ficam pendentes ou falham aleatoriamente.

4. **Torne os href independentes da máquina.** Construa o esperado com strings literais e asseria os parâmetros do link um por um (data, título, location com valores fixos).
   - Regra: não gere o esperado com `new Date()` ou `toLocaleDateString()`, o resultado muda com fuso horário e locale.

5. **Recrie o DOM e o init para cada teste.** Em `beforeEach`: zere `document.body.innerHTML`, reinicialize o módulo com seus listeners, restaure os mocks (`vi.clearAllMocks()` / `vi.restoreAllMocks()`).
   - Regra: sem resetar os listeners e o estado do init, eles se acumulam e os testes tornam-se flaky.

6. **Asserie o estado real, não as classes.** Verifique `aria-busy`, `aria-invalid`, `disabled`, e para onde vai o focus (`document.activeElement` no primeiro campo com erro ou no resumo). Para o envio duplo: simule dois submits e verifique se a guarda bloqueia o segundo (apenas uma chamada ao handler ou ao fetch).
   - Regra: as classes CSS não refletem o estado acessível efetivo.

7. **Alinhe os comentários ao comportamento.** Se um comentário em um arquivo de produção (ex. `js/calendar.js`) descreve antes/durante o init, verifique o que o código realmente faz e corrija apenas o comentário se estiver errado.
   - Regra: não altere a lógica de produção para fazer um teste passar, salvo o mínimo indispensável para torná-la testável.

8. **Execute as verificações.** `npm test`, depois os validadores do projeto (`validate-html`, `validate-ics` ou equivalentes). Repita a suite com fusos diferentes, ex. `TZ=UTC npm test` e `TZ=Europe/Rome npm test`.
   - Regra: considere feito apenas o que passa com todos os fusos testados.

9. **Feche limpo.** Pare as previews e processos lançados; se você iniciou loops ou servidores, salve os PIDs em um array (`pids+=($!)`) e mate-os, depois verifique com `pgrep -af "..."` que não sobre nada. Não faça merge nem deploy.

## Como o usuário quer o resultado

- Testes verdes e não flaky, independentes de máquina, fuso e locale.
- Alterações de produção mínimas e apenas para testabilidade.
- Uma única mensagem final com: novas alterações, novo SHA do commit, resultado dos testes (e dos validadores).
- Sem merge, sem deploy, sem issue aberta sem consentimento explícito.

## Como verificar

- `npm test` verde, com a contagem de testes indicada.
- Validadores do projeto verdes.
- A mesma suite verde com pelo menos dois `TZ` diferentes.
- `git log -1` mostra o SHA do commit no branch certo.
- `pgrep` não encontra processos órfãos.
