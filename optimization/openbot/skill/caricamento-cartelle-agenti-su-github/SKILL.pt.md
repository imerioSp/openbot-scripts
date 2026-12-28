---
name: Carregamento de pastas de agentes no GitHub
description: "Carrega pastas de scripts dos agentes para o GitHub em segurança:
  verifica segredos e tracking git antes do commit e do push."
---

# Carregamento de pastas de agentes no GitHub

## Procedimento

1. **Inspeciona cada pasta e ficheiro a adicionar** (`find <repo>/... -type f | head -100; echo ---; ls -la <repo>`): procura segredos reais (`.env*`, `client_secret*.json`, `*secrets*.json`, `*token*.json`, `*embeddings*.json`, chaves OAuth, ID de conta) e dados pessoais mesmo em sidecar JSON de grande dimensão.
   - Regra: verifica primeiro cada pasta e ficheiro quanto a segredos reais — um segredo comitado permanece no histórico do repo mesmo após a remoção.
2. **Verifica se as regras de ignore cobrem todos os ficheiros sensíveis**: atualiza `.gitignore` localmente (ex. `client_secret*.json`, `*embeddings*.json`, adicionados a `.env*`, `*secrets*.json`, `*token*.json`) sem jamais comitar os ficheiros sensíveis.
3. **Confere o que já está em tracking** (`git ls-files`, `git status`): ficheiros com segredos podem ter sido rastreados por commits anteriores e as regras de ignore não os excluem retroativamente.
   - Regra: verifica sempre o que está em tracking antes de comitar e fazer push — um ficheiro já rastreado escapa às regras de ignore.
4. **Tira do tracking os ficheiros sensíveis** (`git rm --cached <file>`) antes de comitar e fazer push, mantendo-os só localmente e **sem os apagar do disco**.
   - Regra: `--cached` remove apenas do índice; sem ele apagarias dados que devem ficar locais.
5. **Adiciona as pastas seguras** (apenas `SKILL.md` + scripts `.py`, nenhum segredo hardcoded nos scripts): `git add <pastas>`, commit por grupo lógico (ignore, pastas, remoções), push na branch indicada.
   - Regra: commits separados para alterações de segurança, adições e remoções — torna o histórico verificável.
6. **Não faças commit sem pedido explícito do utilizador** em repos compartilhados: prepara as alterações locais, explica que pastas são genéricas/seguras, e espera o sim.
   - Regra: em repos compartilhados o commit exige autorização explícita — evita push não combinados.

## Resultado e verificação

- Commits com push contendo apenas pastas de agentes seguras, com um `.gitignore` que cobre os patterns sensíveis e ficheiros de segredos retirados do tracking.
- Verificação final: `git ls-files | grep -E 'env|secret|token|embed'` não mostra ficheiros sensíveis em tracking; os ficheiros sensíveis continuam a existir localmente (`ls` encontra-os) e não foram apagados do disco; nenhum segredo hardcoded nos scripts adicionados.