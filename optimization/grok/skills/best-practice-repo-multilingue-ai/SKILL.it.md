---
name: "Best practice repo multilingue AI"
description: "Usala quando crei o riorganizzi un repository GitHub multilingue di script, prompt e skill per modelli AI: definisce struttura, frontmatter SKILL.md, convenzioni i18n, script Python paralleli, catalogo generato dai dati del repo, validazione, review indipendente e flusso di contributo."
---

# Quando usare questa skill

Usala prima di creare, riorganizzare o contribuire a un repository pubblico di script, prompt e skill per modelli AI in più lingue. Ti aiuta a definire una convenzione chiara, mantenere coerenza tra le lingue e rendere il materiale facilmente scaricabile e riusabile da chiunque.

# Passaggi

## 1. Fondamenta del repo

- README per lingua: `README.<lang>.md`, inglese = default/fallback
- Aggiungi `LICENSE`, `CONTRIBUTING.md`, `AGENTS.md`, `.gitignore`
- Attiva sicurezza gratuita per i repo pubblici: Dependabot alerts, secret scanning, push protection, code scanning
- Proteggi il branch `main`: niente push diretto, solo PR con review e status check

## 2. Formato skill e prompt (specifica Agent Skills `SKILL.md`)

- Una cartella per skill: `nome-skill/SKILL.<lang>.md`
- Frontmatter YAML richiesto: `name` (uguale alla cartella, lowercase kebab-case), `description`, `license`, `metadata` (version, author, language)
- Body markdown: scopo/benefici, quando usarla, come usarla, dipendenze, codici di uscita
- Traduci **solo** il testo descrittivo. Mai comandi, blocchi di codice, path, chiavi/parametri tecnici

## 3. Multilingue (convenzione i18n)

- Suffisso lingua prima dell'estensione: `SKILL.it.md`, `SKILL.en.md`, `SKILL.fr.md`, `SKILL.es.md`, `SKILL.de.md`, `SKILL.pt.md`
- Codici ISO 639-1: `it`, `en`, `fr`, `es`, `de`, `pt`
- Stessa struttura, heading e ordine delle sezioni in tutte le lingue
- Chi usa il repo copia solo i file della lingua che gli serve

## 4. Script Python

- `nome.py` canonico + paralleli `nome.<lang>.py` nella stessa cartella
- Stesso comportamento e stessi parametri CLI; cambia solo il testo rivolto all'utente (help, messaggi, docstring/commenti)
- Nessuna dipendenza esterna per traduzione o esecuzione

## 5. Catalogo e sito

- Genera `skills-data.json` dai frontmatter con uno script deterministico, zero dipendenze (due run = byte identiche)
- Il sito statico legge il JSON e renderizza per lingua: gruppi, ricerca, contatore filtrato, fallback offline
- Zero CDN esterni, zero tracker/cookie, WCAG AA, mobile-first

## 6. Validazione e review

- Test (pytest), lint (ruff), mypy, `py_compile`, `node --check`
- Accessibilità: axe-core, zero violazioni serious/critical per tutte le lingue
- Review indipendente prima del push, con segnalazione `file:riga`; sweep di chiusura a zero residui
- Determinismo del generatore verificato

## 7. Flusso di contributo

- PR su branch → review → merge su `main` protetto
- Ogni cambio di stato/decisione replicato su Notion nello stesso giro
- Dopo ogni cambio alle skill: rigenera JSON, allinea `llms.txt`, ridéploya il sito

# Dipendenze

Nessuna. Le best practice si applicano a qualsiasi repo GitHub pubblico.

# Esempio

Vedi il repository `openbot-scripts` (github.com/imerioSp/openbot-scripts) e il sito https://openbot-scripts.pages.dev/ come riferimento applicato.
