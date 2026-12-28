---
name: "Script Python partilhados"
description: "Usa-a antes de executar uma atividade repetitiva ou quando criares um script Python: procura primeiro scripts existentes (free_llm.pt.py, duckdb_query.pt.py, docling_convert.pt.py, context7_docs.pt.py, markitdown_convert.pt.py, tavily_search.pt.py, transcribe_audio.pt.py), torna os novos scripts genéricos e versioná-los no repositório dos scripts partilhados."
---
# Quando usar um script Python

Usa um script Python em vez de repetir passos manuais para atividades repetitivas: controlos periódicos, cálculos, análises SQL sobre CSV/JSON/Parquet, conversões PDF/documentos, mastering de áudio, transcrições, geração de vídeo, relatórios, chamadas a modelos free, pesquisas/extracções web e leituras ou sincronizações a partir de API.

## Passos

1. **Procura primeiro se já existe um script.**
   - Verifica o repositório partilhado de scripts (clone local ou leitura remota) e verifica se já cobre o trabalho ou se basta adicionar um parâmetro.
   - **Modelos LLM gratuitos (`llm/free_llm.pt.py`):**
     - `--provider openrouter` (env `OPENROUTER_API_KEY`): parte de um modelo free e aplica um **fallback automático em 429/5xx e respostas vazias** para os outros modelos free da cadeia, até `openrouter/free`.
     - `--provider ovh`: tier anónimo UE, sem API key, útil como fallback de emergência para textos curtos públicos.
     - `--provider groq` (env `GROQ_API_KEY`).
     - `--provider cloudflare` (env `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`): Cloudflare Workers AI.
     - `--provider vercel` (env `AI_GATEWAY_API_KEY` ou `VERCEL_OIDC_TOKEN`): Vercel AI Gateway.
     - `--provider gemini` (env `GEMINI_API_KEY`).
     - **Privacidade:** usa os free tier externos **apenas com dados não privados e não sensíveis** (nunca dados fiscais ou pessoais).
   - **Pesquisas web e documentação de libraries:**
     - Para pesquisas/extracções web usa um conector de pesquisa, ou `trend/tavily_search.pt.py`, `trend/collect_public_feeds.pt.py`, `docs/trafilatura_extract.pt.py`.
     - Para documentação atualizada de libraries/frameworks públicos usa um conector de documentação ou `docs/context7_docs.pt.py` (funciona sem chave com a API pública).
   - **Documentos e PDF:**
     - Usa `docs/markitdown_convert.pt.py` para HTML, DOCX, XLSX e PDF simples.
     - Usa `docs/docling_convert.pt.py` quando o PDF contém **tabelas complexas** a extrair fielmente para Markdown ou JSON.
   - **Análise de dados sobre CSV/JSON/Parquet:**
     - Usa `data/duckdb_query.pt.py` (`--input`, `--query` ou `--sql-file`, `--format table|json|csv`) para agregações SQL rápidas.
   - **Transcrição de áudio:** usa `musica/transcribe_audio.pt.py`; com `--backend groq` (env `GROQ_API_KEY`) a transcrição é muito mais rápida do que a CPU local.
   - Se já existir um script útil, reutiliza-o ou estende-o em vez de escrever um duplicado.

2. **Projeta o script de forma reutilizável.**
   - Aceita inputs, caminhos e opções da linha de comandos (`argparse`) e suporta `--dry-run` quando executa ações externas ou alterações.
   - Não insiras caminhos fixos de um único projeto, nem nomes de ficheiros rígidos, nem chaves API ou credenciais no código: lê os segredos apenas de variáveis de ambiente.
   - Coloca o script na pasta temática mais adequada do repositório (por exemplo `llm/`, `data/`, `docs/`, `musica/`, `trend/`, `fisco/`, `seo/`, `qa/`).

3. **Verifica antes de versionar.**
   - Executa `python3 -m py_compile` e um teste unitário ou smoke test em `tests/`.
   - Verifica com `git diff` que não haja tokens, palavras-passe, ficheiros temporários, dados pessoais/fiscais ou output pesado.

4. **Versiona para uso futuro.**
   - Atualiza o `README.md` com uma linha clara (o que o script faz e comando de exemplo).
   - Faz commit com uma mensagem clara. O push e qualquer mudança de visibilidade ficam sujeitos às regras de aprovação do proprietário.
   - Não faças push de segredos, ficheiros binários grandes ou dados pessoais/fiscais.
