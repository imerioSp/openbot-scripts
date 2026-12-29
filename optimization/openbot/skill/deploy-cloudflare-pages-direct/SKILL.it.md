---
name: Deploy Cloudflare Pages (direct upload)
description: Pubblica un sito statico su Cloudflare Pages con direct upload (wrangler), da terminale o da GitHub Actions dopo un push. Usala quando il progetto Pages non è collegato al Git o serve un deploy manuale/automatico della cartella statica, con verifica e rollback.
---

# Deploy Cloudflare Pages (direct upload)

## Quando usarla
- Il progetto Cloudflare Pages non è collegato al repository (o il collegamento non funziona) e vuoi pubblicare la cartella statica.
- Vuoi un deploy automatico post-push su `main` tramite GitHub Actions.
- Vuoi un deploy manuale ripetibile da terminale.

## Input
- Cartella da pubblicare (es. `website/`).
- Nome progetto Pages e account Cloudflare.
- Token Cloudflare con permesso Pages:Edit (mai nel repo: variabile d'ambiente o file nel Vault).

## Procedura
1. **Pre-flight**: verifica che la cartella esista e contenga il sito pronto; controlla branch/commit (`git status`, `git log -1`). Non includere segreti nella cartella pubblicata.
2. **Segreti**: esporta `CLOUDFLARE_API_TOKEN` e `CLOUDFLARE_ACCOUNT_ID` (oppure `CLOUDFLARE_API_TOKEN_FILE`). Mai committare token o scriverli nei file.
3. **Deploy manuale** (dalla radice del repo):
   - `CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... PAGES_DIRECTORY=website CLOUDFLARE_PAGES_PROJECT=<nome> ./scripts/deploy-cloudflare-pages.sh`
   - Per prova senza pubblicare: `DRY_RUN=true ... ./scripts/deploy-cloudflare-pages.sh`.
4. **Deploy automatico post-push** (GitHub Actions): workflow `.github/workflows/deploy-cloudflare-pages.yml` su push a `main`.
   - Imposta i segreti del repo `CLOUDFLARE_API_TOKEN` e `CLOUDFLARE_ACCOUNT_ID` (Settings > Secrets and variables > Actions).
   - Il workflow esegue lo script e pubblica `website/`.
5. **Verifica**: apri l'URL Pages (`https://<progetto>.pages.dev/`) e controlla status 200, contenuto chiave, console browser e asset.
6. **Rollback**: Cloudflare Dashboard > Workers & Pages > progetto > Deployments > deployment precedente > Rollback to this deployment. Poi riverifica l'URL.

## Output
- Una riga: `progetto | ambiente | commit | URL | esito | rollback`.
- Se non hai deployato: blocco esatto (segreto mancante, permesso, errore wrangler) e prossimo passo.

## Regole
- Nessun segreto nel repo, nei log o negli argomenti condivisi.
- Nessuna spesa: usa il piano/risorse già esistenti.
- Non fare commit/push se non richiesto esplicitamente.
