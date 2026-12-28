---
name: Installazioni npm su Windows
description: Installa pacchetti npm su Windows bypassando il blocco della policy
  di esecuzione di PowerShell usando npm.cmd, aggiornando package.json e
  package-lock.json.
---

# Installazioni npm su Windows

## Quando usare
Quando devi installare o aggiornare dipendenze npm su Windows e il comando `npm` fallisce per la policy di esecuzione di PowerShell, anche con diritti di amministratore.

## Procedura
1. Portati nella cartella del progetto (repo target).
2. Usa sempre `npm.cmd` al posto di `npm`:
   - dipendenza normale: `npm.cmd install <pacchetto>`
   - devDependency: `npm.cmd install <pacchetto> --save-dev`
   - versione specifica: `npm.cmd install <pacchetto>@<versione>`
3. Attendi il completamento e verifica che `package.json` e `package-lock.json` siano aggiornati.
4. Controlla l'installazione con `npm.cmd ls <pacchetto>` o ispezionando `node_modules`.

## Regole
- Non usare il comando `npm` standard quando la policy PowerShell lo blocca; usa direttamente `npm.cmd`.
- Non modificare credenziali o account; limitati a installazione e aggiornamento dei manifest.
- Le vulnerabilità pre-esistenti non vanno toccate salvo richiesta esplicita.

## Verifica del risultato
- Il pacchetto compare in `package.json` (e `devDependencies` se richiesto).
- `package-lock.json` è aggiornato.
- `npm.cmd ls <pacchetto>` conferma la versione installata.
