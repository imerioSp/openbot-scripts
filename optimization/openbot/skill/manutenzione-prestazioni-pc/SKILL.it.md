---
name: Manutenzione prestazioni PC
description: "Esegue la manutenzione delle prestazioni del PC Windows: misura
  RAM e spazio su C e F, identifica il disco fisico dietro ogni lettera, pulisce
  solo temp e cache rigenerabili e sposta su F soltanto dati freddi, lasciando
  una junction e verificando la copia. Non tocca dati in uso, file di sistema né
  la microSD E; il pagefile resta su C. Usala quando serve liberare spazio o
  controllare RAM e dischi, anche come routine periodica."
---

# Manutenzione prestazioni PC

## Procedura

1. **Misura C e F e identifica i dischi.**
```powershell
$os = Get-CimInstance Win32_OperatingSystem
[math]::Round($os.TotalVisibleMemorySize/1MB,2)  # RAM totale GB
[math]::Round($os.FreePhysicalMemory/1MB,2)      # RAM libera GB
Get-Volume -DriveLetter C,F | Select DriveLetter,FileSystemLabel,Size,SizeRemaining
Get-Process | Sort WorkingSet64 -Descending | Select -First 10 Name,@{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
Get-Volume -DriveLetter F | Get-Partition | Get-Disk | Select Number,FriendlyName,BusType
```
- Non leggere né misurare E: è una microSD, ogni accesso la consuma e la rallenta.
- Prima di spostare dati su un'altra unità, verifica quale disco fisico c'è dietro la lettera: F può essere un disco virtuale il cui file risiede sulla microSD, lentissimo e a rischio usura.
- Registra i valori iniziali prima di ogni modifica per calcolare lo spazio liberato.

2. **Individua i candidati.**
- Pulizia: `$env:TEMP`, `C:\Windows\Temp`, cache di browser e strumenti, cache pacchetti, anteprime, aggiornamenti già installati. Solo contenuto rigenerabile.
- Spostamento su F: solo dati freddi, cioè archivio, backup, documenti vecchi e installer già scaricati che nessun processo usa.
- Non spostare mai su F cache, temp, profili browser, programmi installati o pagefile: il pagefile resta su C.
- Non toccare: dati OpenBot in uso, file di sistema, programmi installati, driver, dati personali, disco E.
- Se un file è bloccato o appartiene a un processo attivo, salta: forzare la rimozione corrompe lo stato dell'applicazione.

3. **Pulisci.**
- Chiudi o chiedi di chiudere le app non necessarie.
- Usa `Remove-Item -Recurse -Force -ErrorAction SilentlyContinue` solo dentro le cartelle temp/cache individuate.
- Non usare `-Force` su cartelle di sistema o percorsi non verificati.
- Controlla il risultato e somma i byte liberati.

4. **Sposta su F solo dati freddi, con junction.**
- Conferma che la cartella non sia usata da un processo attivo: se è in uso, ferma la copia e lascia tutto intatto invece di forzare.
- Controlla che F abbia spazio libero sufficiente.
- Calcola la dimensione: `Get-ChildItem <src> -Recurse -Force | Measure-Object Length -Sum`.
- Copia preservando attributi: `robocopy <src> <dst> /E /COPY:DAT /DCOPY:DAT /R:1 /W:1`.
- Verifica numero di file e dimensione totale (o hash) tra sorgente e destinazione. Se differiscono, fermati e lascia tutto com'è: senza copia identica non puoi tornare indietro.
- Rinomina l'originale in `<nome>.old` e crea il collegamento: `New-Item -ItemType Junction -Path <src> -Target <dst>`.
- Verifica che il percorso originale funzioni e che i dati siano leggibili.
- Elimina `.old` solo dopo l'ok dell'utente: è la rete di sicurezza.

5. **Registro e riepilogo.**
- Scrivi il dettaglio (valori iniziali e finali, azioni, errori) nel log su F, riusando il file esistente se c'è.
- Non scrivere credenziali, chiavi o dati personali nel log.
- Manda un solo messaggio breve: RAM totale e libera, spazio libero su C e F, spazio liberato, cosa è stato spostato o saltato.

6. **Riavvio.**
- Se serve un riavvio, proponilo e spiega perché: non riavviare da solo perché interrompi il lavoro dell'utente.
- Dopo il riavvio, leggi il log e conferma l'esito prima di dichiarare il lavoro concluso.

7. **Ricorrenza, solo se richiesta.**
- Registra un'attività pianificata ogni 12 ore, ad esempio con `Register-ScheduledTask` e `New-ScheduledTaskTrigger -Once ... -RepetitionInterval (New-TimeSpan -Hours 12)`, con i privilegi adeguati.
- Fai eseguire lo script in modo non interattivo e con log su F.
- Al termine verifica con `Get-ScheduledTask` e `Get-ScheduledTaskInfo` che l'attività esista e che l'esito sia `0`.

## Come vuole il risultato
- Un solo messaggio in italiano, breve: valori misurati, spazio liberato, azioni fatte e cose saltate.
- Il dettaglio tecnico resta nel log su F.
- Nessuna modifica irreversibile senza ok: niente riavvio automatico, niente cancellazione della copia `.old`.
- Su F tieni solo dati freddi; dati vivi e pagefile restano su C.
- Escludi sempre E.

## Verifica
- Rileggi il log e controlla che non contenga errori.
- Controlla che ogni junction punti alla destinazione e che il percorso originale sia accessibile.
- Riconfronta RAM e spazio libero su C e F: il delta deve corrispondere a quanto riportato.
- Se un passo è fallito, dichiaralo e lascia il sistema nello stato precedente.
