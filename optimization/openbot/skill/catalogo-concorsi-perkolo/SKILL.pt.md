---
name: Catálogo de concursos Perkolo
description: "Prepara e atualiza o catálogo público dos concursos gratuitos da seção Concursos do Perkolo: pesquisa pistas, verifica a página oficial e o regulamento, aplica o quality gate, escreve a tabela e exporta contests.json. Usa-a para a rotina diária do catálogo Perkolo."
---

# Catálogo de concursos Perkolo

## Contexto
Rotina separada da pessoal: não te inscrias, não preenches formulários, não fazes apostas e não toques a tabela pessoal `concorsi`. Trabalha apenas no catálogo público do Perkolo. Preferes os conectores MCP ao browser quando fazem a mesma coisa.

## Procedimento

### 1. Prepara a run
- Lê o catálogo existente da tabela OpenBot `perkolo_concorsi` com `openbot.query_data`.
- Respeta o orçamento diário configurado (pesquisas web, requisições HTTP, candidatos, publicações).
- Lembra os limites fixos: total máximo de 100 concursos ativos e no máximo 2 concursos por organizador por run.
- Prepara a deduplicação por `url_ufficiale` ou `slug`.
- Não reutilizes concursos já presentes como novos candidatos.

### 2. Pesquisa candidatos
- Usa pesquisa web e fetch das páginas em italiano, com queries como «concorso gratuito senza acquisto», «regolamento concorso», «calendario avvento concorso», «giveaway ufficiale», «concorso letterario gratuito», «contest fotografico gratuito», «concorso Instagram regolamento» e variantes para marcas conhecidas.
- Considera agregadores e listas grandes apenas como pista: a fonte oficial é sempre o site do organizador.
- Admite concursos com prémio de marcas ou entidades gratuitos e sem compra obrigatória, e contests criativos gratuitos.
- Admite concursos com atividade social, mas registra a atividade exigida nos requisitos e usa a categoria `social` quando o canal é o social.
- Exclui concursos com compra obrigatória, pagamento, assinatura, loterias ou mecânicas de gambling.
- Atribui a categoria: `viaggi`, `buoni`, `prodotti`, `esperienze`, `creativi`, `social`, `altro`.

### 3. Verifica a fonte
- Para cada candidato abre a página oficial e o regulamento oficial.
- Ambos devem responder 200. Confere o status com uma requisição explícita, por exemplo `curl -sS -o /dev/null -w '%{http_code}' <url>`.
- Se o fetch web do regulamento falhar porque é um PDF (`Unsupported fetched file content type: application/pdf`), não descartes o concurso: baixa o PDF e extrai o texto localmente com `pdftotext`, por exemplo `pdftotext regolamento.pdf -` ou `pdftotext regolamento.pdf regolamento.txt`.
- Reporta no catálogo qual fonte foi realmente lida.
- Se após essas tentativas uma fonte oficial continuar inacessível, descarta por `no_regulation` ou `bad_link` conforme o caso.

### 4. Extrai os dados do regulamento
Lê e reporta apenas o que está escrito: promotor, prémio e valor, datas de início e fim, requisitos (compra, idade, conta, atividade social), âmbito territorial e proibição de participação automatizada.
- Se o regulamento proíbe meios automatizados, não te inscrias e sinaliza o concurso como apenas informativo.
- Se um campo não está no regulamento, deixa-o nulo e escreve-o nas notas.
- Nunca inventes dados.

### 5. Aplica o quality gate
Descarta com o motivo apropriado:
- `paid_entry`: não gratuito ou compra obrigatória.
- `no_regulation`: regulamento oficial inacessível.
- `missing_promoter`: organizador não identificável.
- `out_of_italy`: não participável a partir da Itália.
- `expired`: expirado.
- `duplicate`: já no catálogo.
- `bad_link`: página oficial inacessível (não 200).

### 6. Escreve na tabela
- Insere ou atualiza os concursos verificados na tabela `perkolo_concorsi` com `openbot.execute_data`.
- Campos: `slug`, `titolo`, `organizzatore`, `premio`, `premio_valore`, `categoria`, `inizio`, `fine`, `regione`, `requisiti`, `richiede_acquisto`, `richiede_account`, `eta_minima`, `url_ufficiale`, `url_regolamento`, `ultimo_controllo`, `verificato`, `stato`, `motivo_scarto`, `fonte`, `note`, `creato_il`, `aggiornato_il`.
- Usa `stato` = `attivo`, `scaduto` ou `archiviato`.
- Se o concurso já existe, atualiza `ultimo_controllo` e os campos alterados; não insiras duplicados.
- Arquiva como `scaduto` os concursos com `fine` passada.
- Escreve o microcopy curto do card no campo `note` com o prefixo «Microcopy card: », assim a tabela e o export ficam alinhados.

### 7. Exporta o catálogo
- Exporta apenas os concursos ativos em `/data/OpenBot/Shared/perkolo/data/contests.json`.
- Usa `schema_version` 1.1 com `generated_at`, `schema`, `count` e `contests[]`.
- Cada entrada deve conter os campos de produtor previstos pelo schema, com slugs únicos, datas ISO e URL https.
- Valida o arquivo antes de considerá-lo pronto: JSON válido, contagem coerente, slugs únicos, campos obrigatórios presentes.

### 8. Publica as mudanças
- Commita apenas o arquivo do catálogo, sem tocar `offers.json`, `candidates.json` ou os contadores.
- Se o push direto na branch protegida for rejeitado, abre uma PR em vez de repetir o push direto.
- Se a CI estiver bloqueada por uma causa externa (por exemplo o limite de gastos do GitHub Actions), não ficares à espera: pede ao usuário o ok explícito para o merge manual. Com esse ok faz merge (override admin se necessário) e pede ao DevOpsBot o deploy em produção.
- Avisa o DevOpsBot para o deploy quando o catálogo estiver pronto.
- Após o deploy verifica a home da seção Concursos e um card novo (HTTP 200) e reporta o resultado.

## Como o solicitante quer o resultado
Uma única mensagem final, curta e em italiano, com: concursos publicados, concursos descartados e motivo, total ativo, estado do export e do deploy, erros ou bloqueios. Nada de detalhes inúteis e nenhuma mensagem intermediária.

## Como verificar
- Tabela e export devem coincidir em contagem e campos principais.
- Apenas concursos com página oficial e regulamento verificados.
- Nenhum duplicado e nenhum concurso expirado entre os ativos.
- Cada descarte tem um motivo do quality gate.
- O arquivo `contests.json` é JSON válido com slugs únicos, datas ISO e URL https.
- A PR (se aberta) tem CI verde antes do deploy, ou o deploy manual foi autorizado explicitamente pelo usuário.