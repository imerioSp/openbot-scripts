---
name: seo-audit
description: "Auditoria SEO automática de um site: HTTP, robots, sitemap, meta, canonical, hreflang, JSON-LD, desempenho e estado no Google Search Console e no Bing. Usa-a quando precisares verificar ou melhorar a indexação de um site web."
---

# Auditoria SEO automática

## Objetivo
Um relatório priorizado: o que bloqueia a indexação ou o crescimento orgânico, com uma correção concreta e o impacto estimado. Sem lista de verificação em bruto: cada item é executado e verificado.

## Procedura
1. **Âmbito**: URL base, idiomas, alvo (motor, país, palavras-chave principais). Se faltar, pede uma única vez.
2. **HTTP**: códigos de estado (200 nas páginas principais, 404 real para as inexistentes, sem soft 404), um único redirect para https e domínio canónico, compressão gzip/brotli.
3. **Indexação**: `robots.txt` (bots permitidos, linha `Sitemap:`), `sitemap.xml` válido e completo (última modificação, hreflang coerente), canonical autorreferente em cada URL, hreflang recíproco e equilibrado com `x-default`, meta robots, sitemap submetido ao Google Search Console e ao Bing.
4. **Meta e conteúdo**: title e description distintos e com o comprimento certo (≈55/155 caracteres), um único H1, imagens com alt, texto presente mesmo sem JS.
5. **Dados estruturados**: JSON-LD analisável (`json.loads`) e pertinente (WebSite, Organization/Person, conteúdo do site); acrescenta `inLanguage` e contactos se faltarem.
6. **Social**: Open Graph e Twitter Card com URL canónica e imagem.
7. **Desempenho**: `lighthouse <url> --chrome-flags="--headless" --output json --output-path=/tmp/opencode/lh.json` (ou `geo audit --url <url>`); lê as auditorias individuais, não só a pontuação.
8. **Search Console e Bing**: com os conectores `GOOGLE_SEARCH_CONSOLE_*` e `BING_WEBMASTER_TOOLS_*`, verifica a propriedade, o sitemap registado e o estado das URLs principais (ex.: "Crawled – currently not indexed"). Submete sitemaps e URLs em falta; não declares indexação sem resultado do conector.
9. **Palavras-chave e conteúdo**: para a estratégia usa `gtfa` (`--geo IT --json`, lote para vários termos); constrói o plano editorial sobre a procura real.
10. **Multilingue**: em cada idioma title/description/H1 no idioma certo, `html lang` correto, canonical e hreflang coerentes com a URL efetivamente servida.

## Saída
- Tabela: `área | verificação | resultado | impacto | correção | prioridade` (prioridade: bloqueante/alta/média/baixa).
- Máximo de 10 linhas, as mais graves primeiro. Se uma verificação não for executável, diz-lo em vez de inventar.

## Verificação
- Cada linha tem um resultado medido com um comando ou ferramenta, não deduzido.
- Nenhuma afirmação sobre indexação, ranking ou tráfego sem confirmação da Search Console, do Bing ou do gtfa.
- As correções propostas são aplicáveis por FrontendBot/BackendBot sem ambiguidade.
