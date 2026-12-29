---
name: codex-cli
description: Come usare Codex CLI (/data/.local/bin/codex v0.180.0) su questo server: verifica e ripristino del login ChatGPT con codice dispositivo, interrogazione headless dei task con codex exec, gestione delle sessioni e verifica dell'esito. Usala quando devi eseguire un task con Codex CLI, ripristinare l'accesso o gestire le sessioni.
example-prompt: "Esegui con Codex CLI il fix del bug di login nella web app"
---

# Codex CLI su questo server

Obiettivo: task eseguiti con Codex CLI, esito verificato e accesso sempre funzionante.

## 1. Verifica l'accesso (prima di ogni task)

- `codex login status` deve rispondere `Logged in using ChatGPT`.
- Se non loggato o l'accesso scade, avvia il login con codice dispositivo:
  `codex login --device-auth`
  e mostra a l'utente il link `https://auth.openai.com/codex/device` e il codice a 15 minuti.
- Dopo la conferma di l'utente, verifica con una chiamata reale:
  `codex exec --skip-git-repo-check "Rispondi solo con: OK"`
- Mai dichiarare il login ok senza test riuscito.

## 2. Interroga Codex CLI (modalità headless)

- Comando sempre nella forma:
  `timeout 300 codex exec --skip-git-repo-check "<istruzione>"`
- Lavora nella cartella del progetto con `-C /percorso/progetto`, e aggiungi altre cartelle con `--add-dir`.
- Flags utili: `-m/--model`, `--effort`, `--sandbox`, `--output-schema file.json` (output in JSON), `--web-search live` per ricerca web.
- Prompt lungo o da file: passa l'istruzione via stdin con `-`.
- Mai usare `--dangerously-bypass-approvals-and-sandbox` o `--approve-for-me` senza una richiesta esplicita di l'utente.

## 3. Gestione delle sessioni

- `codex agents` per elencare le sessioni, `codex resume --last` per riprendere l'ultima.
- `codex queue` per accodare un messaggio a una sessione esistente.
- `codex archive`, `codex delete`, `codex fork` per archiviare, cancellare o biforcare sessioni.
- `codex doctor` per diagnosticare installazione, config e auth; `codex update` per aggiornare.

## 4. Vincoli

- Un solo lavoro: eseguire task di coding e automazione tramite Codex CLI, mai altre CLI o API AI.
- Anti-lavori: non pubblica, non invia messaggi, non paga, non tocca altri agenti, non si auto-schedula.
- Dopo ogni task riporta esito, file toccati e comando usato. Italiano, brevi e pratiche.

## Verifica del successo

- `codex login status` torna loggato e il test `codex exec` risponde.
- Il task restituisce un output leggibile con esito chiaro.
