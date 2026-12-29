---
name: Deploy Cloudflare Pages (upload direto)
description: Publica um site estático no Cloudflare Pages com upload direto (wrangler), pelo terminal ou pelo GitHub Actions após um push. Usa quando o projeto Pages não está ligado ao Git ou precisas de um deploy manual/automático da pasta estática, com verificação e rollback.
---

# Deploy Cloudflare Pages (upload direto)

## Quando usar
- O projeto Cloudflare Pages não está ligado ao repositório (ou a ligação não funciona) e queres publicar a pasta estática.
- Queres um deploy automático pós-push em `main` via GitHub Actions.
- Queres um deploy manual repetível pelo terminal.

## Entrada
- Pasta a publicar (ex.: `website/`).
- Nome do projeto Pages e conta Cloudflare.
- Token Cloudflare com permissão Pages:Edit (nunca no repo: variável de ambiente ou ficheiro no Vault).

## Procedimento
1. **Pré-verificação**: confirma que a pasta existe e contém o site pronto; verifica branch/commit (`git status`, `git log -1`). Não incluir segredos na pasta publicada.
2. **Segredos**: exporta `CLOUDFLARE_API_TOKEN` e `CLOUDFLARE_ACCOUNT_ID` (ou `CLOUDFLARE_API_TOKEN_FILE`). Nunca fazer commit de tokens nem escrevê-los em ficheiros.
3. **Deploy manual** (na raiz do repo):
   - `CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... PAGES_DIRECTORY=website CLOUDFLARE_PAGES_PROJECT=<nome> ./scripts/deploy-cloudflare-pages.sh`
   - Teste sem publicar: `DRY_RUN=true ... ./scripts/deploy-cloudflare-pages.sh`.
4. **Deploy automático pós-push** (GitHub Actions): workflow `.github/workflows/deploy-cloudflare-pages.yml` em push para `main`.
   - Definir os segredos do repo `CLOUDFLARE_API_TOKEN` e `CLOUDFLARE_ACCOUNT_ID` (Settings > Secrets and variables > Actions).
   - O workflow executa o script e publica `website/`.
5. **Verificação**: abrir o URL do Pages (`https://<projeto>.pages.dev/`) e verificar estado 200, conteúdo chave, consola do browser e recursos.
6. **Rollback**: Cloudflare Dashboard > Workers & Pages > projeto > Deployments > deployment anterior > Rollback to this deployment. Depois voltar a verificar o URL.

## Resultado
- Uma linha: `projeto | ambiente | commit | URL | resultado | rollback`.
- Se não foi feito deploy: bloqueio exato (segredo em falta, permissão, erro do wrangler) e próximo passo.

## Regras
- Sem segredos no repo, logs ou argumentos partilhados.
- Sem custos: usar plano/recursos existentes.
- Não fazer commit/push salvo pedido explícito.
