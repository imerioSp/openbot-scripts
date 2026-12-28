# common/windows/move-to-f.ps1

Script PowerShell generico che sposta una cartella sorgente su `F:\UserData\<Nome>` e lascia una junction simbolica al posto dell'originale. Utile per spostare dati pesanti su un disco secondario senza rompere i percorsi attesi dalle applicazioni.

## Parametri

| Parametro | Obbligatorio | Descrizione |
|---|---|---|
| `-Name` | sì | Nome della destinazione sotto `F:\UserData\` |
| `-Source` | sì | Percorso della cartella da spostare |

## Uso

```powershell
.\common/windows/move-to-f.ps1 -Name opencode -Source "C:\Users\ispag\AppData\Local\share\opencode"
```

### Comportamento

1. Se la sorgente è assente, esce con codice 1.
2. Se è già una junction, esce con codice 0.
3. Crea `F:\UserData\<Nome>`, copia con `robocopy` (`/E /COPY:DAT`), verifica le dimensioni.
4. Rinomina l'originale in `<Source>.old`, crea la junction `<Source> -> F:\UserData\<Nome>`.
5. Se la junction fallisce, ripristina l'originale e esce con codice 5.
6. Se tutto ok, elimina la copia `.old`.

### Exit code

- `0` ok / già collegato
- `1` sorgente assente
- `2` robocopy fallito
- `3` dimensioni diverse
- `4` copia `.old` già esistente
- `5` rinomina fallita (file in uso) o collegamento fallito
- `6` rinomina fallita
