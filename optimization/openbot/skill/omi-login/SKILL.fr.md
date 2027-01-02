---
name: omi-login
description: "Procédure de connexion agent OpenBot : utilisation des outils MCP (openbot_browser.list_logins, submit_secret) pour accéder au site, sans sauvegarder les credentials en mémoire."
---

# Login Omi CLI

## Obiettivo
Autenticare l'utente su Omi CLI usando il flusso device code, raccogliendo il codice e guidando l'approvazione nel browser.

## Procedura
1. Esegui `omi login` in un terminale con pseudo-TTY (es. `script -q -c "omi login" /tmp/omi_login_output.txt`).
2. Il comando stampa un codice (es. `BHZQ-YG4B`) e un link di approvazione (`https://dash.builditomi.com/cli/device?code=...`).
3. Comunica all'utente il codice e il link; il codice viene inviato anche via email all'indirizzo associato all'account.
4. L'utente approva nel browser; il comando termina con "Signed in as ..." quando completo.
5. Verifica l'exit code 0 e il messaggio di successo.

## Verifica
- Output contiene "Signed in as".
- Exit code 0.

## Note
- Non eseguire il login senza richiesta esplicita.
- In ambienti CI, usare la variabile `OMI_TOKEN` invece del login interattivo.
