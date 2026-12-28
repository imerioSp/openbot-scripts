---
name: checklist-seo-crescita
description: "Checklist SEO técnico e plano de crescimento orgânico para web app,
  incluindo a pesquisa de keywords com gtfa e o audit com a ferramenta partilhada
  seo-audit. Usa-a quando devers definir ou verificar indexação, keywords,
  conteúdos e medição SEO."
---

# Checklist SEO e crescimento orgânico

## Objetivo
Indicar as ações SEO prioritárias que trazem tráfego qualificado, sem prometer ranking.

## Procedimento
1. **Técnico/indexação**: verifica robots.txt, sitemap.xml, canonical, meta title/description, heading, URLs limpas, Open Graph, dados estruturados, status codes, noindex onde necessário.
   - Para os audits SEO usa primeiro a ferramenta partilhada `/data/OpenBot/Shared/seo-audit/tools/seo-audit.mjs` (Node 18+, zero dependências): `node seo-audit.mjs --url https://sito --max 80 --md report.md --json report.json`.
   - Em CI adiciona `--fail-on P1|P2` para o job falhar nos problemas que contam; usa `--insecure` apenas em staging self-signed, porque desativa a verificação TLS.
   - Interpreta o report por severidade: P1 bloqueia crawl/indexação, P2 página mal representada, P3 higiene; os scores SEO e GEO são separados e as Core Web Vitals ficam excluídas porque vêm dos dados CrUX.
   - Não modifiques o script em Shared: as melhorias são propostas ao utilizador, porque é uma ferramenta partilhada e estável.
2. **Keywords e intent**: mapeia keywords long-tail por intenção (informativo/transacional), uma página = uma intenção principal. Para a pesquisa de keywords usa `gtfa` com `--geo IT` (ou mercado alvo) e `--json`, guardando dados e janela: `compare` para escolher entre variantes long-tail de escala semelhante, `snapshot` para descobrir queries correlacionadas e rising; cruza depois os resultados com a SERP via Tavily.
   - Trata os números como índices relativos 0-100, não como volumes de tráfego.
   - Verifica `status` e `warnings`: os buracos low-sample não são zeros.
   - Não compares snapshots diferentes sem `--calibrate`.
3. **Conteúdo**: título útil, resposta clara no topo, estrutura escaneável, links internos.
4. **Performance/móvel**: CWV e usabilidade móvel (impacto SEO), integra com os dados CrUX porque a ferramenta de audit não os mede.
5. **Medição**: Search Console/analytics, queries/páginas a monitorizar, cadência.
6. **Volta em vários projetos**: quando o trabalho cobre vários projetos, trabalha num de cada vez e guarda já a review em `/data/OpenBot/Shared/giro-test-settimanale/<progetto>-seo-review.md` antes de passar ao seguinte: os turnos longos são interrompidos e sem um guardamento parcial perde-se todo o trabalho. Se o turno correr o risco de ser interrompido, atualiza o arquivo parcial e reporta o estado atingido para recomeçar daí.

## Output
- Lista de prioridades: `azione | impatto | sforzo | evidenza/file`.
- Plano editorial mínimo (máx. 5 conteúdos) com keywords alvo e intenção.
- Se fizeste um audit, reporta o caminho de `report.md`/`report.json`, os P1/P2 com a regra citada e um resumo das correções.
- Traça os problemas surgidos: antes de abrir uma issue verifica se já existe; se o limite de issues gratuitas do Linear está atingido, diz e traça no Jira (projeto MYP) ou Notion.

## Verificação
- Nenhuma promessa de posicionamento; ações verificáveis.
- Keywords com intenção explícita e, se usas `gtfa`, índices relativos em vez de volumes.
- Audit reverificado depois das correções, com `--fail-on P1|P2` se estiver em CI.
- Num giro em vários projetos, cada projeto tem a sua review guardada e os problemas são traçados uma só vez, no tracker disponível.