---
name: convenzioni-backend-api
description: Convenzioni per sviluppo backend (API, DB, errori, sicurezza,
  migrazioni). Usala quando scrivi o modifichi endpoint, modelli dati o job
  backend.
---

# Convenzioni backend/API

## Obiettivo
Codice backend prevedibile, sicuro e facile da cambiare.

## Procedura
1. **Contratto**: input validato (schema), output tipizzato, errori coerenti (codice/messaggio).
2. **Dati**: migrazioni reversibili, query sicure (parametrizzate), transazioni dove serve.
3. **Sicurezza**: authn/authz su ogni endpoint sensibile, niente secret in codice/log, rate limit dove serve.
   - Per le allowlist di URL esterni non fidarti del solo `urlparse`: rifiuta backslash, userinfo e porte non standard, confronta il netloc canonico e normalizza l'URL prima dell'uso, perché requests/urllib3 può connettere un host diverso da quello che `urlparse` riporta.
   - Per i secret dei webhook nega di default se mancano; consenti l'opt-out solo in sviluppo locale esplicito, mai in produzione o preview su Vercel.
4. **Affidabilità**: idempotenza per operazioni ripetibili, timeout/retry sensati, log utili.
5. **Test**: caso felice + casi limite/errore.

## Output
- Note su contratto, migrazioni, rischi, test aggiunti.

## Verifica
- Validazione input presente.
- Nessun secret hardcoded; errori non espongono dettagli interni.
- Allowlist URL coperta da test con host esterno, redirect e URL con userinfo o backslash.
- Webhook senza secret rifiutato anche fuori dalla produzione.
