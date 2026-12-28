---
name: verificacao-do-ambiente-opencode
description: Realiza uma verificação básica do ambiente OpenCode (Python, Node, npm,
  versões do OpenCode e do git, chaves dos provedores, ferramentas disponíveis) sem instalar
  nada, e depois corrige problemas menores como aliases ausentes ou modelo padrão faltando.
  Use-a quando precisar verificar o estado do ambiente ou resolver pequenos problemas de
  configuração.
---

## Procedimento

1. **Reúna as versões**: execute `python3 --version`, `node --version`, `npm --version`, `opencode --version`, `git --version` e anote plataforma e arquitetura.
   - Regra: verifique `command -v python` separadamente; se faltar, mas `python3` existir, registre apenas o alias ausente, não um problema de Python.
2. **Verifique as chaves dos provedores**: leia `opencode.json` e verifique que cada provedor configurado tenha sua chave presente, sem imprimi-la.
   - Regra: um `opencode auth list` vazio não é uma falha se as chaves estão no arquivo de configuração.
3. **Verifique os modelos**: para openrouter e groq não confie nas listas do arquivo, porque os modelos vêm do catálogo dinâmico; confirme cada provedor com uma chamada real.
4. **Liste as ferramentas disponíveis**: ferramentas do harness e servidores MCP ativos; sinalize as esperadas mas ausentes.
5. **Verifique os recursos**: espaço em disco e RAM disponível, apenas se solicitado ou útil para explicar um problema.
6. **Resuma**: liste brevemente os problemas encontrados, distinguindo os bloqueantes e os menores; no modo apenas-verificação não altere nada.

## Se você precisar corrigir coisas

7. **Explique primeiro**: uma linha sobre o que vai mudar; não toque em dados ou arquivos sem necessidade.
8. **Backup**: copie `opencode.json` para um arquivo `.bak` antes de cada mudança.
9. **Alias `python`**: se faltar e `python3` existir, crie-o (ex. symlink em um diretório do PATH) em vez de instalar outro Python.
10. **Modelo padrão**: configure o modelo escolhido em `opencode.json` e depois faça um teste de inicialização do OpenCode.
11. **Confirme os provedores**: refaça uma chamada real; se o provedor responder, não reautentique.
12. **Resuma os pontos resolvidos**, um por linha, com o que estava quebrado e como você verificou.

## Resultado esperado

- Formato: uma lista curta em português com versões, provedores e ferramentas; depois os problemas; depois, após as correções, os pontos resolvidos.
- Verificação: `python --version` responde, o OpenCode inicia com o modelo padrão, cada provedor respondeu a uma chamada real.
- Não mostre nem mova chaves ou segredos.
