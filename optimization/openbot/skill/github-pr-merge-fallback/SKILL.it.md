---
name: GitHub PR merge fallback
description: "Esegue la merge di una pull request quando l'integrazione GitHub restituisce 403, usando le API REST con token prelevato dalla Vault. Usalo quando la merge automatica fallisce per permessi dell'integrazione su una PR con CI verde."
---

# GitHub PR merge fallback

## Quando usarla
- Merge automatica fallita con `403 Resource not accessible by integration` su una PR con CI verde.
- Non usarla per forzare una PR non mergiabile o con CI rossa.

## Procedura
1. **Verifica CI** (GitHub Actions/Vercel o altri check). Prosegui solo se tutti i check richiesti sono verdi e la PR è mergiabile.
   - CI rossa/in corso o conflitti: fermati e segnala (la merge via API non aggira i controlli).
2. **Prova la merge normale** via integrazione GitHub.
   - `403 Resource not accessible by integration` → passa al fallback.
   - `405` non mergiabile → controlla conflitti/stato check, non riprovare a caso.
3. **Token dalla Vault** (secret manager), mai dalla chat. Assegnalo a una variabile d'ambiente (`$TOKEN`) e non stamparlo mai (né in output, né in log, né nel messaggio finale).
4. **Merge via REST** (metodo `merge` di default; usa `squash` o `rebase` solo se richiesto dalla repo o dall'utente):
   ```bash
   curl -s -X PUT "https://api.github.com/repos/{owner}/{repo}/pulls/{n}/merge" \
     -H "Authorization: token $TOKEN" \
     -H "Accept: application/vnd.github+json" \
     -d '{"merge_method":"merge"}'
   ```
   - Se un tool MCP non è nel catalogo, caricalo prima con `tool_search` e usa il nome qualificato esatto.
5. **Conferma**: leggi la risposta JSON (`merged: true` e `sha`). Se `merged: false`, leggi il messaggio e correggi la causa prima di ritentare (una volta).
6. **Tracciamento**: aggiorna issue/task collegato a Done; crea issue residue se serve.
7. **Report**: un solo messaggio all'utente (italiano) con PR mergiata, SHA, CI verde, cosa resta.

## Verifica
- `merged: true` e SHA presente nella risposta API.
- PR chiusa e mergiata su GitHub.
- CI verde sul branch di destinazione dopo la merge.
- Issue collegata a Done.
- Nessun secret in chat/log.
