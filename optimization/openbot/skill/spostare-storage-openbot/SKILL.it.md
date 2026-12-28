---
name: Spostare storage OpenBot
description: "Sposta lo storage di OpenBot su un altro disco in modo sicuro:
  chiude i processi, verifica la copia, rinomina la vecchia cartella e crea una
  junction, confermando il percorso reale prima di dichiarare l'esito."
---

# Spostare storage OpenBot

## Procedura
1. **Verifica la copia.** Copia i dati sul nuovo disco con `robocopy $old $new /E /XD .venv node_modules` dopo aver impostato `$old = Join-Path $env:USERPROFILE 'OpenBot'` e `$new = 'F:\OpenBot'`. Escludi solo cache ricreabili. Controlla il codice di uscita: `<8` è successo, `>=8` no. Confronta numero e dimensione dei file. Decisione: se mancano file o il codice è `>=8`, non rinominare; ripeti la copia. Regola: una copia incompleta causa perdita di dati perché dopo il cambio il vecchio percorso non viene più letto.
2. **Chiudi i processi.** Esegui `Get-Process OpenBot,opencode,opencode-pty -ErrorAction SilentlyContinue`. Chiudi OpenBot da fuori (Esci) e attendi almeno 30 secondi. Decisione: se il processo corrente è `opencode` o `OpenBot`, non proseguire da dentro; la sessione cadrebbe prima del cambio. Fai eseguire i passi da uno script esterno o al riavvio. Regola: i file aperti bloccano rinomina e junction.
3. **Controlla lo stato.** Esegui `$p = Join-Path $env:USERPROFILE 'OpenBot'; Test-Path $p; Get-Item $p | Select-Object FullName,LinkType,Target; fsutil reparsepoint query $p`. Decisione: se è già una junction verso il nuovo percorso, fermati; se esiste `OpenBot.old`, verifica che sia un backup; se il nuovo percorso non esiste o è vuoto, fermati.
4. **Rinomina la vecchia cartella.** Esegui `Rename-Item $p 'OpenBot.old'`. Se ricevi Access Denied, torna al passo 2: un processo tiene ancora i file aperti.
5. **Crea la junction.** Esegui `New-Item -ItemType Junction -Path $p -Target $new`. Regola: usa una junction, non una copia normale, così il percorso Windows resta valido e i dati stanno sul nuovo disco.
6. **Verifica il percorso reale.** Esegui `Get-Item $p | Format-List FullName,LinkType,Target; fsutil reparsepoint query $p; Get-ChildItem $p | Measure-Object` e confronta con `$new`. Regola: non dichiarare il cambio fatto solo perché il comando non ha dato errore; la copia può essere incompleta o il percorso può essere ancora una directory normale.
7. **Riapri e valida.** Apri OpenBot e controlla chat, agenti, memorie, download e Shared. Solo dopo elimina il backup con `Remove-Item (Join-Path $env:USERPROFILE 'OpenBot.old') -Recurse -Force`.
8. **Aggiorna i riferimenti.** Cerca in script, configurazioni e variabili d'ambiente il vecchio percorso e sostituiscilo con il nuovo. Regola: un riferimento vecchio riporta i dati sul disco locale e crea due copie divergenti.

## Come vuole il risultato
Rispondi in italiano, in un solo messaggio breve: **Percorso attivo**, **Dati reali**, **Esito verifica**. Se qualcosa è bloccato, dillo chiaramente e indica il passo successivo.

## Verifica finale
- `LinkType` è `Junction` e `Target` è il nuovo percorso.
- Conteggio e dimensione dei file coerenti tra backup e nuovo percorso.
- OpenBot si riapre e vede chat, agenti, memorie e download.
- Nessun processo o script usa ancora il vecchio percorso.
