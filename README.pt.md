# openbot-scripts

Scripts CLI reutilizáveis e skills OpenBot / Grok. Instaláveis por idioma — **padrão: inglês**.

## 1. Baixe o repo

```bash
git clone https://github.com/imerioSp/openbot-scripts.git
cd openbot-scripts
```

## 2. Instale

```bash
# Linux/macOS
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install -e .            # base: requests
python3 -m pip install -e ".[all]"     # todos os extras (opcional)
```

```powershell
# Windows
py -m venv .venv; .venv\Scripts\Activate.ps1
py -m pip install -e ".[all]"
```

Requer Python 3.10 ou posterior. Também é possível executar os scripts sem instalá-los: `python3 <script> --help` (basta `pip install requests`).

## 3. Escolha um idioma (padrão: inglês)

Os arquivos são publicados por idioma com um sufixo. Idioma padrão = inglês (`en`).

| O quê | Canônico / padrão | Outros idiomas |
|---|---|---|
| Scripts Python | `nome.py` (italiano, retrocompatível) | `nome.en.py`, `nome.fr.py`, `nome.es.py`, `nome.de.py`, `nome.pt.py` |
| Skills | `SKILL.it.md` | `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md` |
| README / docs | `README.md` (padrão EN) | `README.en.md`, `README.it.md`, `README.fr.md`, `README.es.md`, `README.de.md`, `README.pt.md` |

Para usar um idioma, copie apenas os arquivos com esse sufixo (mais os módulos compartilhados `common/openbot_io.py` e `common/cli_wrap.py` se um script os exigir):

```bash
# Exemplo: usar arquivos de skill em francês
cp optimization/openbot/skill/<slug>/SKILL.fr.md <target>/
```

```bash
# Exemplo: usar arquivos de script em inglês
cp common/llm/free_llm.en.py <target>/
```

Convenção completa: `i18n/README.md`. Os scripts mantêm comportamento e parâmetros CLI idênticos em todos os idiomas; apenas o texto voltado ao usuário muda. Lógica, chaves JSON, nomes de variáveis de ambiente, nomes de tools/agentes/variáveis e caminhos nunca são traduzidos.

## 4. Catálogo de scripts — baixe, instale, use

Cada linha: script, o que faz, comando rápido de instalação/uso. Os detalhes completos (benefícios, como usar, quando usar, códigos de saída) estão em `docs/<nome>.md`.

| Área | Script | O que faz | Uso rápido |
|---|---|---|---|
| LLM | `common/llm/free_llm.py` | Chama um LLM gratuito (OpenRouter, Gemini, Groq, Cloudflare, Vercel, OVH) via CLI | `python3 common/llm/free_llm.py --provider openrouter --prompt "..."` |
| LLM | `common/llm/headroom_compress.py` | Comprime logs / JSON / texto para reduzir tokens | `python3 common/llm/headroom_compress.py file.log --stats` |
| Docs | `common/docs/trafilatura_extract.py` | Extrai o texto principal de URL / arquivo HTML / stdin | `python3 common/docs/trafilatura_extract.py --url https://example.com` |
| Docs | `common/docs/normattiva_md.py` | Converte leis italianas (XML Akoma Ntoso / normattiva.it) em Markdown | `python3 common/docs/normattiva_md.py --input legge.xml --output legge.md` |
| Docs | `common/docs/markitdown_convert.py` | Converte PDF / DOCX / XLSX / HTML / CSV em Markdown | `python3 common/docs/markitdown_convert.py doc.pdf --output doc.md` |
| Docs | `common/docs/docling_convert.py` | Converte PDF com tabelas complexas em Markdown ou JSON | `python3 common/docs/docling_convert.py tabella.pdf --format json` |
| Docs | `common/docs/context7_docs.py` | Baixa docs atualizadas de uma biblioteca pública do Context7 | `python3 common/docs/context7_docs.py --library zod --topic schema` |
| Dados | `common/data/duckdb_query.py` | Executa queries SQL DuckDB em CSV / JSON / Parquet | `python3 common/data/duckdb_query.py --input d.csv --query "SELECT * FROM input"` |
| SEO | `common/seo/seo_audit.py` | Audit técnico SEO + GEO de um site | `python3 common/seo/seo_audit.py https://example.com` |
| SEO | `common/seo/siteone_crawler.py` | Faz crawl e análise de um site | `python3 common/seo/siteone_crawler.py https://example.com` |
| SEO | `common/seo/lighthouse_audit.py` | Audit Lighthouse de uma página | `python3 common/seo/lighthouse_audit.py https://example.com` |
| QA | `common/qa/axe_audit.py` | Audit de acessibilidade WCAG com axe-core | `python3 common/qa/axe_audit.py https://example.com` |
| Social | `common/social_api.py` | Publica / gerencia YouTube, Instagram, TikTok | `python3 common/social_api.py youtube status VIDEO_ID` |
| Trend | `common/trend/youtube_trends.py` | Busca vídeos e sugestões do YouTube | `python3 common/trend/youtube_trends.py suggest "query"` |
| Trend | `common/trend/google_trends.py` | Compara o interesse de busca entre keywords | `python3 common/trend/google_trends.py ...` |
| Trend | `common/trend/collect_public_feeds.py` | Coleta Hacker News / GitHub / Reddit / feeds RSS | `python3 common/trend/collect_public_feeds.py --days 1` |
| Trend | `common/trend/tavily_search.py` | Busca e extração Tavily | `python3 common/trend/tavily_search.py --mode search --query "..."` |
| Música | `common/musica/master_audio.py` | Masteriza uma faixa em WAV PCM 24 bits | `python3 common/musica/master_audio.py -i in.wav -o out.wav` |
| Música | `common/musica/transcribe_audio.py` | Transcreve áudio com timestamp por palavra | `python3 common/musica/transcribe_audio.py -i in.wav -o out.json` |
| Música | `common/musica/render_lyric_video.py` | Cria um lyric video (16:9 / 9:16 / 1:1) | `python3 common/musica/render_lyric_video.py --audio a.wav --lyrics l.srt` |
| Fisco | `common/fisco/simulazione_royalty_2026.py` | Simula IRPEF e adicionalidades sobre rendimentos extra (sem P.IVA) | `python3 common/fisco/simulazione_royalty_2026.py --lordi 1000 3000` |
| Fisco | `common/fisco/simulazione_piva_ordinaria_2026.py` | Compara o líquido com e sem P.IVA ordinária italiana | `python3 common/fisco/simulazione_piva_ordinaria_2026.py --utili 3000 5000` |
| Grok | `optimization/grok/config/audit_grokbot.py` | Audit em somente leitura de bots, skills, ambiente, repo git | `python3 optimization/grok/config/audit_grokbot.py --json` |
| OpenBot | `optimization/openbot/scripts/monitoraggio_token/monitoraggio_token.py` | Monitoramento diário dos consumos de tokens | `python3 .../monitoraggio_token.py` |
| OpenBot | `optimization/openbot/scripts/activepieces/activepieces.py` | Otimização de fluxos Activepieces | `python3 .../activepieces.py` |
| OpenBot | `optimization/openbot/scripts/agno/agno-memory.py` | Memória Mem0 + schema de prompt | `python3 .../agno-memory.py` |
| OpenBot | `optimization/openbot/scripts/hermes/skills-patterns.py` | Extrai padrões recorrentes de prompts | `python3 .../skills-patterns.py` |
| OpenBot | `optimization/openbot/scripts/langgraph/chain-redesign.py` | Redesenha cadeias de agentes em DAG | `python3 .../chain-redesign.py` |
| OpenBot | `optimization/openbot/scripts/openclaw/openclaw.py` | Direciona intenções de chat para os handlers | `python3 .../openclaw.py` |
| OpenBot | `optimization/openbot/scripts/pydantic-ai/schemas.py` | Schemas tipados para prompts / uso | `python3 .../schemas.py` |
| OpenBot | `optimization/openbot/scripts/smolagents/smolagents.py` | Otimização / compactação de prompts | `python3 .../smolagents.py` |
| OpenBot | `optimization/openbot/scripts/triage_jira/triage_jira.py` | Triagem rápida de issues Jira MYP | `python3 .../triage_jira.py` |
| OpenBot | `optimization/openbot/scripts/modal-embed-memories.py` | Regenera embeddings de memórias em sidecar JSON | `python3 .../modal-embed-memories.py` |
| OpenBot | `optimization/openbot/scripts/modal_embedding_integration.py` | Salva / busca embeddings de memórias (Modal + cosseno) | `python3 .../modal_embedding_integration.py` |
| OpenBot | `optimization/openbot/skill/report-consumi-agenti/scripts/usage_report.py` | Relatório de uso dos agentes | `python3 .../usage_report.py` |
| Comum | `common/prompt_audit_periodic.py` | Auditoria periódica do tamanho de prompts/AGENTS.md (caracteres, tokens estimados) | `python3 common/prompt_audit_periodic.py --help` |
| Compartilhados | `common/cli_wrap.py` | Módulo wrapper CLI (resolução de binários, códigos de saída, timeout) | importado por outros scripts |
| Compartilhados | `common/openbot_io.py` | Módulo de E/S compartilhado (CSV seguro, escrita atômica) | importado por outros scripts |

## 5. Catálogo de skills — baixe, instale, use

148 skills reutilizáveis OpenBot / Grok, cada uma em `optimization/openbot/skill/<slug>/` (ou `optimization/grok/skills/`). Cada pasta de skill tem `SKILL.<lang>.md` (6 idiomas) e um guia em `docs/skill-<slug>.md`. A documentação dos scripts em `optimization/openbot/scripts/<slug>/` usa `README.<lang>.md` (não são skills).

Instale uma skill:

```bash
cp -r optimization/openbot/skill/<slug>/ <target-workspace>/
# depois leia SKILL.<lang>.md e siga os passos
```

Tabela completa de skills: `optimization/openbot/skill/README.md` (nome, caminho, o que faz, quando usar).

## 6. Como usar um script

```bash
python3 <script> --help          # shows options (where supported)
python3 <script> <args>          # run it
```

Os scripts leem segredos apenas de variáveis de ambiente ou de um `.env` local (nunca do repo). Códigos de saída: 0 ok, 1 erro, 2 argumentos inválidos, 124 timeout.

## 7. Como usar uma skill

1. Copie a pasta da skill `optimization/openbot/skill/<slug>/` (ou `optimization/grok/skills/<slug>/`) para o espaço de trabalho do seu agente.
2. Leia `SKILL.<lang>.md` (padrão `en`) e siga os passos em ordem.
3. Adapte as referências ao seu contexto (usuários, serviços, nomes).
4. Opcionalmente peça a um agente: "use a skill `<slug>` para esta tarefa".

## 8. Documentação detalhada (docs/)

Cada script e skill tem um arquivo detalhado legível por humanos em `docs/`:
- script: `docs/<nome>.md` — objetivo, benefícios, dependências, como usar, quando usar, exemplos, códigos de saída.
- skill: `docs/skill-<slug>.md` — objetivo, quando usar, como usar, exemplo.

Leia a tabela de skills para os links: `optimization/openbot/skill/README.md`.

## Variáveis de ambiente (apenas os nomes; os valores vão no env ou `.env`, nunca no repo)

`YT_CLIENT_SECRETS_FILE`, `YT_TOKEN_FILE`, `YT_API_KEY`, `IG_ACCESS_TOKEN`, `IG_BUSINESS_ACCOUNT_ID`, `IG_GRAPH_VERSION`, `IG_GRAPH_BASE`, `TIKTOK_ACCESS_TOKEN`, `TIKTOK_API_BASE`, `TIKTOK_PRIVACY_LEVEL`, `SOCIAL_QUEUE_FILE`, `YOUTUBE_API_KEY`, `GITHUB_TOKEN`, `GH_TOKEN`, `COLLECT_USER_AGENT`, `AGENT_DATA_DIR`, `AUDIT_*`, `OPENROUTER_API_KEY`, `GEMINI_API_KEY`, `GROQ_API_KEY`, `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, `AI_GATEWAY_API_KEY`, `VERCEL_OIDC_TOKEN`, `OVH_AI_ENDPOINTS_ACCESS_TOKEN`, `TAVILY_API_KEY`, `CONTEXT7_API_KEY`, `DOCLING_BIN`, `OPENBOT_DB`, `RELIABILITY_DAYS`.

## Segurança

- Nenhum token hardcoded: apenas variáveis de ambiente ou `--env-file`.
- Os tokens são mascarados nos erros.
- `.env`, tokens, fila e arquivos de lock são excluídos do git.
- As publicações são reais: use `--dry-run` para testar.
