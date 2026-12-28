---
name: PC performance maintenance
description: "Runs Windows PC performance maintenance: measures RAM and free space on C and F, identifies the physical disk behind each drive letter, cleans only regenerable temp and cache, and moves only cold data to F, leaving a junction and verifying the copy. It does not touch data in use, system files, or the E microSD; the pagefile stays on C. Use it when you need to free space or check RAM and disks, also as a periodic routine."
---

# PC performance maintenance

## Procedure

1. **Measure C and F and identify the disks.**
```powershell
$os = Get-CimInstance Win32_OperatingSystem
[math]::Round($os.TotalVisibleMemorySize/1MB,2)  # RAM totale GB
[math]::Round($os.FreePhysicalMemory/1MB,2)      # RAM libera GB
Get-Volume -DriveLetter C,F | Select DriveLetter,FileSystemLabel,Size,SizeRemaining
Get-Process | Sort WorkingSet64 -Descending | Select -First 10 Name,@{n='MB';e={[math]::Round($_.WorkingSet64/1MB)}}
Get-Volume -DriveLetter F | Get-Partition | Get-Disk | Select Number,FriendlyName,BusType
```
- Do not read or measure E: it is a microSD, and every access wears it down and slows it.
- Before moving data to another drive, verify which physical disk is behind the letter: F may be a virtual disk whose file resides on the microSD, extremely slow and at risk of wear.
- Record the initial values before every change so you can compute the space freed.

2. **Identify the candidates.**
- Cleanup: `$env:TEMP`, `C:\Windows\Temp`, browser and tool caches, package caches, previews, already installed updates. Only regenerable content.
- Moving to F: only cold data, that is archives, backups, old documents, and already downloaded installers that no process uses.
- Never move to F caches, temp, browser profiles, installed programs, or the pagefile: the pagefile stays on C.
- Do not touch: OpenBot data in use, system files, installed programs, drivers, personal data, disk E.
- If a file is locked or belongs to an active process, skip it: forcing removal corrupts the application state.

3. **Clean.**
- Close or ask to close unneeded apps.
- Use `Remove-Item -Recurse -Force -ErrorAction SilentlyContinue` only inside the identified temp/cache folders.
- Do not use `-Force` on system folders or unverified paths.
- Check the result and sum the bytes freed.

4. **Move only cold data to F, with a junction.**
- Confirm the folder is not used by an active process: if it is in use, stop the copy and leave everything intact instead of forcing.
- Check that F has enough free space.
- Compute the size: `Get-ChildItem <src> -Recurse -Force | Measure-Object Length -Sum`.
- Copy preserving attributes: `robocopy <src> <dst> /E /COPY:DAT /DCOPY:DAT /R:1 /W:1`.
- Verify file count and total size (or hash) between source and destination. If they differ, stop and leave everything as is: without an identical copy you cannot roll back.
- Rename the original to `<name>.old` and create the link: `New-Item -ItemType Junction -Path <src> -Target <dst>`.
- Verify that the original path works and the data is readable.
- Delete `.old` only after the user's ok: it is the safety net.

5. **Log and summary.**
- Write the detail (initial and final values, actions, errors) in the log on F, reusing the existing file if there is one.
- Do not write credentials, keys, or personal data in the log.
- Send one short message only: total and free RAM, free space on C and F, space freed, what was moved or skipped.

6. **Reboot.**
- If a reboot is needed, propose it and explain why: do not reboot on your own because it interrupts the user's work.
- After the reboot, read the log and confirm the outcome before declaring the work finished.

7. **Recurrence, only if requested.**
- Register a scheduled task every 12 hours, for example with `Register-ScheduledTask` and `New-ScheduledTaskTrigger -Once ... -RepetitionInterval (New-TimeSpan -Hours 12)`, with the appropriate privileges.
- Run the script non-interactively and with logging on F.
- At the end, verify with `Get-ScheduledTask` and `Get-ScheduledTaskInfo` that the task exists and that the outcome is `0`.

## How it wants the result
- A single short message in English: measured values, space freed, actions done, and things skipped.
- The technical detail stays in the log on F.
- No irreversible change without ok: no automatic reboot, no deletion of the `.old` copy.
- On F keep only cold data; live data and the pagefile stay on C.
- Always exclude E.

## Verification
- Re-read the log and check it contains no errors.
- Check that every junction points to the destination and that the original path is accessible.
- Re-check RAM and free space on C and F: the delta must match what was reported.
- If a step failed, state it and leave the system in its previous state.