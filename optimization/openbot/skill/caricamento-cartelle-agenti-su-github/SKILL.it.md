---
name: Caricamento cartelle agenti su GitHub
description: "Carica cartelle di script degli agenti su GitHub in modo sicuro:
  verifica segreti e tracking git prima di commit e push."
---

# Caricamento cartelle agenti su GitHub

## Procedura

1. **Ispeziona ogni cartella e file da aggiungere** (`find <repo>/... -type f | head -100; echo ---; ls -la <repo>`): cerca segreti reali (`.env*`, `client_secret*.json`, `*secrets*.json`, `*token*.json`, `*embeddings*.json`, chiavi OAuth, ID account) e dati personali anche nei sidecar JSON di grandi dimensioni.
   - Regola: controlla prima ogni cartella e file per segreti reali — un segreto committato resta nello storico del repo anche dopo la rimozione.
2. **Verifica che le regole di ignore coprano tutti i file sensibili**: aggiorna `.gitignore` in locale (es. `client_secret*.json`, `*embeddings*.json`, si aggiungono a `.env*`, `*secrets*.json`, `*token*.json`) senza mai committare i file sensibili.
3. **Controlla cosa è già in tracking** (`git ls-files`, `git status`): file con segreti potrebbero essere stati tracciati da commit precedenti e le regole di ignore non li escludono retroattivamente.
   - Regola: verifica sempre cosa è in tracking prima di committare e fare push — un file già tracciato sfugge alle regole di ignore.
4. **Togli dal tracking i file sensibili** (`git rm --cached <file>`) prima di committare e fare push, tenendoli solo in locale e **senza cancellarli dal disco**.
   - Regola: `--cached` rimuove solo dall'indice; senza di esso cancelleresti dati che devono restare locali.
5. **Aggiungi le cartelle sicure** (solo `SKILL.md` + script `.py`, nessun segreto hardcoded negli script): `git add <cartelle>`, commit per gruppo logico (ignore, cartelle, rimozioni), push sul branch indicato.
   - Regola: commit separati per modifiche di sicurezza, aggiunte e rimozioni — rende la storia verificabile.
6. **Non committare senza richiesta esplicita dell'utente** su repo condivisi: prepara le modifiche locali, spiega quali cartelle sono generiche/sicure, e attendi il sì.
   - Regola: su repo condivisi il commit richiede autorizzazione esplicita — evita push non concordati.

## Risultato e verifica

- Commit pushati contenenti solo cartelle agenti sicure, con `.gitignore` che copre i pattern sensibili e file segreti rimossi dal tracking.
- Verifica finale: `git ls-files | grep -E 'env|secret|token|embed'` non mostra file sensibili in tracking; i file sensibili esistono ancora in locale (`ls` li trova) e non sono cancellati dal disco; nessun segreto hardcoded negli script aggiunti.
