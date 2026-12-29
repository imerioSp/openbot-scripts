#!/usr/bin/env bash
# Deploy manuale/CI di Cloudflare Pages (direct upload di una cartella statica).
#
# Serve quando il progetto Pages non è collegato al repo Git (o il collegamento
# non funziona) e si vuole pubblicare la cartella già pronta, senza build remota.
#
# Uso (dalla radice del repo):
#   CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... \
#     ./scripts/deploy-cloudflare-pages.sh
#
# Variabili (obbligatorie salvo default):
#   CLOUDFLARE_API_TOKEN       token Cloudflare con permesso Pages:Edit (oppure
#   CLOUDFLARE_API_TOKEN_FILE  file che lo contiene; MAI nel repo)
#   CLOUDFLARE_ACCOUNT_ID      account Cloudflare
#   CLOUDFLARE_PAGES_PROJECT   nome progetto Pages (default: openbot-scripts)
#   PAGES_DIRECTORY            cartella da pubblicare (default: website)
#   PAGES_BRANCH               branch di produzione (default: main)
#   COMMIT_HASH / COMMIT_MESSAGE / COMMIT_DIRTY  metadati opzionali del deploy
#   DRY_RUN=true               stampa il comando senza eseguire il deploy
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PROJECT="${CLOUDFLARE_PAGES_PROJECT:-openbot-scripts}"
DIR="${PAGES_DIRECTORY:-website}"
BRANCH="${PAGES_BRANCH:-main}"

# Il token può arrivare dall'ambiente o da un file (es. Vault), mai dal repo.
if [[ -z "${CLOUDFLARE_API_TOKEN:-}" && -n "${CLOUDFLARE_API_TOKEN_FILE:-}" ]]; then
  CLOUDFLARE_API_TOKEN="$(tr -d '\n' < "$CLOUDFLARE_API_TOKEN_FILE")"
  export CLOUDFLARE_API_TOKEN
fi

: "${CLOUDFLARE_API_TOKEN:?CLOUDFLARE_API_TOKEN mancante (o imposta CLOUDFLARE_API_TOKEN_FILE)}"
: "${CLOUDFLARE_ACCOUNT_ID:?CLOUDFLARE_ACCOUNT_ID mancante}"
export CLOUDFLARE_ACCOUNT_ID

[[ -d "$DIR" ]] || { echo "Cartella da pubblicare non trovata: $DIR" >&2; exit 1; }

COMMIT_HASH="${COMMIT_HASH:-$(git rev-parse HEAD 2>/dev/null || echo "")}"
COMMIT_MESSAGE="${COMMIT_MESSAGE:-$(git log -1 --pretty=%s 2>/dev/null || echo "manual deploy")}"
COMMIT_DIRTY="${COMMIT_DIRTY:-false}"

CMD=(npx --yes wrangler pages deploy "$DIR" --project-name "$PROJECT" --branch "$BRANCH")
[[ -n "$COMMIT_HASH" ]] && CMD+=(--commit-hash "$COMMIT_HASH")
[[ -n "$COMMIT_MESSAGE" ]] && CMD+=(--commit-message "$COMMIT_MESSAGE")
[[ -n "$COMMIT_DIRTY" ]] && CMD+=(--commit-dirty="$COMMIT_DIRTY")

echo "== Deploy Cloudflare Pages (direct upload)"
echo "   progetto: $PROJECT"
echo "   cartella: $DIR"
echo "   branch:   $BRANCH"
echo "   commit:   ${COMMIT_HASH:-n/d}"

if [[ "${DRY_RUN:-false}" == "true" ]]; then
  printf 'DRY RUN:'; printf ' %q' "${CMD[@]}"; echo
  exit 0
fi

"${CMD[@]}"
echo "Deploy completato."
