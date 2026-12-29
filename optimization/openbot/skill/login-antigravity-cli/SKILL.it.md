---
name: Login Antigravity CLI (agy)
description: Procedura di login/ri-login headless e verifica di Antigravity CLI (agy) per l'account Google AI Pro. Usala quando agy non è autenticato, la chiamata fallisce per autenticazione, o prima di dichiarare che il login è ok.
---

# Login Antigravity CLI (agy)

## Quando usarla
Quando `agy` non è autenticato o serve ri-login per l'account Google AI Pro (l'account Google AI Pro dell'utente).

## Regola
Usa sempre e solo Antigravity CLI (`agy`, /data/.local/bin/agy). Mai usare `gemini` CLI o altri provider per il lavoro principale.

## Procedura
1. Verifica auth: `cd /data && GEMINI_CLI_TRUST_WORKSPACE=true timeout 60 agy -p "Rispondi solo con: OK"`
2. Se chiede login, avvia (con stdin/PTY aperto, perché attende il codice): `cd /data && GEMINI_CLI_TRUST_WORKSPACE=true agy login --no-browser`
3. Apri l'URL Google OAuth mostrato nel browser, accedi con l'account Google AI Pro dell'utente e consenti.
4. Copia il codice dalla pagina di callback e incollalo nel processo in attesa, poi Invio.
5. Atteso: `Signed in as l'account Google AI Pro dell'utente ...`
6. Verifica reale: ripeti passo 1 → deve rispondere `OK`. Non dichiarare ok senza verifica reale.

## Note
- Non esporre mai token/chiavi/credenziali.
- Gemini CLI non supporta più account individuali Google AI Pro.
