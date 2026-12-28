---
name: Instalações npm no Windows
description: Instala pacotes npm no Windows contornando o bloqueio da policy de
  execução do PowerShell usando npm.cmd, atualizando package.json e
  package-lock.json.
---

# Instalações npm no Windows

## Quando usar
Quando precisas instalar ou atualizar dependências npm no Windows e o comando `npm` falha por causa da policy de execução do PowerShell, mesmo com direitos de administrador.

## Procedimento
1. Coloca-te na pasta do projeto (repo target).
2. Usa sempre `npm.cmd` em vez de `npm`:
   - dependência normal: `npm.cmd install <pacote>`
   - devDependency: `npm.cmd install <pacote> --save-dev`
   - versão específica: `npm.cmd install <pacote>@<versão>`
3. Aguarda a conclusão e verifica que `package.json` e `package-lock.json` estejam atualizados.
4. Confere a instalação com `npm.cmd ls <pacote>` ou inspecionando `node_modules`.

## Regras
- Não uses o comando `npm` padrão quando a policy PowerShell o bloqueia; usa diretamente `npm.cmd`.
- Não modifiques credenciais ou contas; limita-te à instalação e atualização dos manifests.
- As vulnerabilidades pré-existentes não se tocam, salvo pedido explícito.

## Verificação do resultado
- O pacote aparece em `package.json` (e em `devDependencies` se pedido).
- `package-lock.json` está atualizado.
- `npm.cmd ls <pacote>` confirma a versão instalada.