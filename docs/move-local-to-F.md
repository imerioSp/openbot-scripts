# common/windows/move-local-to-F.ps1

Script PowerShell generico che sposta la cartella `.local` del profilo utente su una destinazione configurabile e lascia una junction simbolica al posto dell'originale. Può essere eseguito come attività pianificata all'avvio (prima del login, quando nessun processo usa i file) oppure verificato prima con `-DryRun`.

## Dipendenze

- PowerShell (Windows)
- `robocopy` (disponibile su Windows)

## Parametri

| Parametro | Default | Descrizione |
|---|---|---|
| `-SourcePath` | `Join-Path $env:USERPROFILE '.local'` | Cartella sorgente da spostare |
| `-DestinationRoot` | `Join-Path $env:LOCALAPPDATA 'OpenBot'` | Cartella radice di destinazione (verrà creata la sottocartella con lo stesso nome della sorgente) |
| `-LogPath` | `Join-Path $env:TEMP 'move-local-log.txt'` | Percorso del file di log |
| `-ScheduledTaskName` | `OpenBot-MoveLocalToF` | Nome dell'attività pianificata da disregistrare al termine (stringa vuota per non toccare alcuna attività) |
| `-DryRun` | `false` | Mostra cosa verrebbe copiato e collegato senza modificare nulla |

## Uso

```powershell
# Simulazione senza modifiche
powershell -File .\common\windows\move-local-to-F.ps1 -DestinationRoot "D:\OpenBot" -DryRun

# Spostamento reale su un disco secondario
powershell -File .\common\windows\move-local-to-F.ps1 -SourcePath "$env:USERPROFILE\.local" -DestinationRoot "D:\OpenBot"
```

### Comportamento

1. Se la sorgente è assente, esce con codice `0`.
2. Se è già una junction (reparse point), non fa nulla ed esce con codice `0`.
3. Con `-DryRun`, conta file e byte della sorgente e stampa l'anteprima senza modificare il disco.
4. Copia con `robocopy` (`/E /COPYALL /R:1 /W:1`), verifica conteggio e dimensione totale dei file.
5. Rinomina l'originale in `<nome>.old`, crea la junction `<SourcePath> -> <DestinationRoot>\<nome>`.
6. Verifica che `<SourcePath>` sia una junction e, se `-ScheduledTaskName` è valorizzato, disregistra l'attività pianificata.

### Exit code

- `0` ok / nulla da fare / dry-run
- `1` copia fallita
- `2` verifica non superata (originale lasciato intatto)
- `3` junction non verificata
- `4` errore generico
