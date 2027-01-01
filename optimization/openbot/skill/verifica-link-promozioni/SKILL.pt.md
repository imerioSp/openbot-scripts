---
name: Verificação de links de promoções
description: "Verifica os links das promoções e dos agrados abrindo realmente a
  página: confirma que a oferta exista, descarta páginas genéricas ou não pertinentes e
  marca como não verificadas as bloqueadas. Usa-a antes de guardar qualquer candidato."
---

# Verificação de links de promoções

## Procedimento
1. Partir do candidato com URL, marca, título e tipo obtidos da pesquisa.
2. Canonicalizar a URL (remover parâmetros de tracking e fragmentos) e usá-la como chave de deduplicação.
3. Abrir a URL com um pedido HTTP real à página: não confies apenas no snippet da pesquisa, porque o snippet pode descrever uma oferta expirada ou diferente da publicada.
4. Fazer um pedido por domínio de cada vez, com pausa de 2-5 segundos, e respeitar o robots.txt.
5. Seguir os redirects e anotar o status final e a URL final.
6. Interpretar o status: 200 → continuar; 404/410 → descartar; 429, captcha, bloqueio ou timeout → não contornar, marcar `source_unverified` com `confidence` low ou descartar, e assinalar o bloqueio.
7. Verificar a URL final: tem de ser a página da promo, não a homepage, o login, a área de conta ou uma página genérica de categoria.
8. Ler o conteúdo da página: verifica que a oferta exista realmente (produto, preço ou gratuidade, condições, envio, prazo, utilizável a partir de Itália). Um 200 com « non trovato » ou conteúdo não pertinente é um soft-404: descartar.
9. Se a promo estiver presente e válida, construir o record Offer + CashbackDetails (`cashback_details` aninhado) usando só os dados lidos na página.
10. Campo não verificável → `null` + `confidence` low; nunca inventes dados, preços ou links. `notes_flags` aceites: `price_to_verify`, `manual_review`, `shipping_risk_low`, `source_unverified`, `trial_renewal`.
11. Antes de guardar, procura no DB partilhado OpenBot o mesmo `source_id`, a URL canónica ou marca+título+tipo; se existir, salta, ou atualiza só com melhores dados verificados, para que uma segunda run não crie duplicados.
12. Guarda na tabela il progetto de candidatos se existir, senão cria só `progetto_candidates` com os campos do record mais `candidate_id`, `source_id`, `run_id`, `saved_at`. Não modifiques nem apagues outras tabelas.
13. Não preenchas os campos atribuídos pelo batch: `id`, `slug`, `status`, `published_at`, `archived_at`, `created_at`, `updated_at`.
14. Não escrevas `data/offers.json`, não publiques e não modifiques o site.

## Exclusões
- Descarta concursos e sorteios, cashback abaixo de 100%, descontos e coupons, ofertas expiradas ou não utilizáveis a partir de Itália, e duplicados.
- Se provider, pesquisa, browser ou DB estiverem ausentes ou em erro, não guardes resultados parciais: assinala e para.
- Sem compras, inscrições, pagamentos ou envio de formulários; sem dados pessoais.

## Resultado esperado
- Só candidatos verificados guardados no DB; cada descarte com URL e motivo.
- Relatório no chat em italiano, seco, máximo 15 linhas: data, provider usado, pedidos HTTP e pesquisas web face ao budget, encontrados/válidos/duplicados/descartados/erros, físicos/digitais/cashback 100%, tabela e `run_id`, bloqueios. Se não encontrares nada, uma linha com 0 ofertas e o motivo.

## Verificação
- Cada record guardado tem URL final 200, página da promo e oferta efetivamente presente.
- Nenhum campo preenchido sem ter sido lido; os não verificáveis são `null` com confidence low.
- Uma segunda run no mesmo dia produz zero duplicados.
- O relatório indica o budget efetivamente usado e cada bloqueio encontrado.