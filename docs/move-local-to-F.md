# common/windows/move-local-to-F.ps1

Script PowerShell che sposta la cartella `C:\Users\ispag\.local` su `F:\OpenBot\.local` e lascia una junction simbolica al posto dell'originale. Eseguito come SYSTEM all'avvio, prima del login, quando nessun processo usa i file.

## Dipendenze

- PowerShell (Windows)
- `robocopy` (disponibile su Windows)

## Uso

Lo script è pensato per essere eseguito come attività pianificata `OpenBot-MoveLocalToF` all'avvio del sistema. Non va lanciato manualmente se processi usano i file.

### Comportamento

1. Se la sorgente è assente, esce con codice 0.
2. Se è già una junction, non fa nulla.
3. Copia con `robocopy` (`/E /COPYALL /R:1 /W:1`), verifica conteggio e dimensione file.
4. Rinomina l'originale in `.local.old`, crea la junction `C:\Users\ispag\.local -> F:\OpenBot\.local`.
5. Verifica la junction e, se ok, si disregistra da sé come attività pianificata.

### Log

Scrive su `F:\OpenBot\Shared\openbot-scripts\move-local-log.txt`.

### Exit code

- `0` ok / nulla da fare
- `1` copia fallita
- `2` verifica non superata (originale lasciato intatto)
- `3` junction non verificata
- `4` errore generico
