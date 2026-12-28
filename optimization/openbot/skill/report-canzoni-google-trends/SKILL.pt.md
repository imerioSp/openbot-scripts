---
name: Report canções Google Trends
description: "Gera o relatório diário das 4 canções mais procuradas em Itália, Alemanha, França, Inglaterra e República Checa: usa o fork gtfa-fork como primeiro sinal para os números normalizados, Google Trends via browser como fallback, integra fontes verificáveis, tradução, motivação e pistas ItPhonk/spim/Traduções. Usa-o quando o utilizador pede o relatório trend canções."
---

## Procedimento

Regra fixa: se o utilizador voltar a colar a procedimento do relatório, não a reescrevas nem lhe peças confirmações; executa-a, aplica de imediato cada regra nova ou diferente e atualiza a rotina, porque a procedimento guardada é a fonte operacional.

### 1. Primeiro sinal: CLI gtfa (nosso fork)
- Usa o nosso fork `gtfa-fork` (ou `node /data/OpenBot/Shared/gtfa-fork/dist/cli.js`), não `npx google-trends-for-agent`. É o primeiro sinal para os números normalizados.
- Usa SEMPRE `--geo` do mercado alvo (IT, DE, FR, GB, CZ) e `--json`; guarda a saída com data e janela temporal.
- Comandos: `ask` para o momentum de um termo; `compare` para 2-5 termos de escala semelhante; `snapshot` para curva completa e queries correlacionadas; `now` para o trending em tempo real. Para mais termos numa petição usa `batch "termo 1" "termo 2" --format tsv`.
- Executa uma query por par país/canção com o geo correspondente (IT, DE, FR, GB, CZ), limitando-te a 5 pares.
- Os números são 0-100 RELATIVOS, não contagens absolutas: não compares snapshots diferentes sem `--calibrate`.
- Lê sempre `status` (ok/partial) e `warnings`: os buracos low-sample não são zeros.
- `relatedQueries` pode ir para rate limit: tenta mais tarde, não o interpretes como ausência de interesse.
- O cache em disco está ativo com expiração por janela: usa `--fresh` apenas para dados atualizados, `--no-cache` para um teste. Não marteles o Google Trends; em 429 espera e tenta de novo (o fork respeita Retry-After), não leias o vazio como ausência de trend.
- Usa gtfa como primeiro sinal, nunca como verdade absoluta: escala relativa e amostras pequenas enganam.

### 1bis. Fallback: Google Trends via browser
- Se gtfa não estiver disponível ou falhar, tenta o browser UMA única vez: abre um separador limpo no `openbot_browser` em `https://trends.google.com/trends/explore?geo=IT&time=now%207-d`, depois geo=DE, FR, GB, CZ.
- Se a página mostrar 429 ou 401/reCAPTCHA nos dados das séries, não insistas nem repeties a tentativa; passa ao ponto 3 e declara que os números do Trends não estão verificados hoje.

### 2. Leitura de dados via browser (se o Trends responder)
- Usa `evaluate()` no `openbot_browser.run_script`, não curl nem Python.
- GET `https://trends.google.com/trends/api/explore?hl=en-US&tz=120&req=<JSON>` com `comparisonItem=[{keyword:<canção>,geo:<geo>,time:'now 7-d'}]`, `category:0`, `property:''`.
- Do widget `TIMESERIES` tira `token` e `request`.
- GET `https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=120&req=<request com resolution:'DAY'>&token=<token>`.
- Lê `timelineData[].value[0]` como interesse normalizado 0-100 e explica sempre que não é uma contagem absoluta, porque é uma escala relativa de popularidade.
- Limite: no máximo 5 pares país/canção, com 2 segundos de pausa entre chamadas, porque exceder o limite causa o bloqueio.

### 3. Fontes de apoio verificáveis
- Procura sempre fontes públicas atualizadas: ytop.lt, ppc.land, recotop.com, YouTube Charts e Tavily para a pesquisa web.
- Cruza sempre com YouTube/TikTok/Spotify para perceber o porquê: gtfa só dá o quanto.
- Cita link e data de leitura para cada dado.
- Não inventes números, percentagens ou classificações.
- Se faltarem os números normalizados tanto do gtfa como do browser, escreve número de procuras não verificável hoje em vez de uma cifra, porque uma cifra sem suporte seria inventada.

### 4. Saída no chat, em italiano para o utilizador
- Escreve uma frase de síntese.
- Tabela de 4 linhas: canção | país | interesse ou variação % | porquê | tradução IT.
- As linhas devem vir dos 5 países pedidos (Itália, Alemanha, França, Inglaterra, República Checa); se um país não tem um tema verificado, exclui-o em vez de forçar um dado, porque a tabela tem de continuar verificável.
- Gráfico de barras em bloco `chart` apenas se os números estão verificados via gtfa ou browser; caso contrário omite-o, porque um gráfico com dados não verificados é enganador.
- O gráfico de barras deve ter exatamente as mesmas linhas da tabela: mesmas canções, mesmos países e mesma ordem; não acrescentes barras para dados fora da tabela, porque um gráfico diferente da tabela parece um dado extra e confunde.
- Acrescenta uma linha por canal com pista concreta: ItPhonk, spim, Traduções.
- Fecha com as fontes, links e data de leitura.

### 5. Limites
- Não crie música, não publique, não escreva a outros agentes.
- Não atualize a Page de trends: escreva apenas aqui no chat, porque o relatório tem de ser entregue ao utilizador.

### 6. Nenhum dado verificado
- Se nem gtfa nem o browser derem números e não houver fontes verificadas, reporta nenhum dado verificado hoje e pronto, porque não existem bases para um relatório.

## Verificação do resultado
- Verifica que existam exatamente 4 linhas, cada uma com tradução IT e motivação suportada por uma fonte com link e data.
- Verifica que a coluna de interesse seja um valor normalizado 0-100 verificado via gtfa ou browser, nunca um volume absoluto, e diga não verificável apenas se ambas as fontes estiverem sem dados.
- Verifica que o gráfico respeite os critérios do ponto 4.
- Verifica que as comparações usem `gtfa compare`, que `status` e `warnings` tenham sido lidos e que nenhum snapshot tenha sido comparado sem `--calibrate`.
- Verifica que as pistas ItPhonk/spim/Traduções estejam presentes e que não tenha sido criada nem publicada música nem escrito a outros agentes.
- Executa o relatório todos os dias.
