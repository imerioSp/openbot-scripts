---
name: Move OpenBot storage
description: "Moves OpenBot storage to another disk safely:
  closes the processes, verifies the copy, renames the old folder, and creates
  a junction, confirming the actual path before declaring the outcome."
---

# Move OpenBot storage

## Procedure
1. **Verify the copy.** Copy the data to the new disk with `robocopy $old $new /E /XD .venv node_modules` after setting `$old = Join-Path $env:USERPROFILE 'OpenBot'` and `$new = 'F:\OpenBot'`. Exclude only regenerable caches. Check the exit code: `<8` is success, `>=8` is not. Compare file count and size. Decision: if files are missing or the code is `>=8`, don't rename; repeat the copy. Rule: an incomplete copy causes data loss because after the switch the old path is no longer read.
2. **Close the processes.** Run `Get-Process OpenBot,opencode,opencode-pty -ErrorAction SilentlyContinue`. Close OpenBot from outside (Quit) and wait at least 30 seconds. Decision: if the current process is `opencode` or `OpenBot`, don't proceed from inside; the session would drop before the switch. Have the steps run from an external script or at restart. Rule: open files block rename and junction.
3. **Check the state.** Run `$p = Join-Path $env:USERPROFILE 'OpenBot'; Test-Path $p; Get-Item $p | Select-Object FullName,LinkType,Target; fsutil reparsepoint query $p`. Decision: if it is already a junction to the new path, stop; if `OpenBot.old` exists, verify it is a backup; if the new path doesn't exist or is empty, stop.
4. **Rename the old folder.** Run `Rename-Item $p 'OpenBot.old'`. If you get Access Denied, go back to step 2: a process still holds the files open.
5. **Create the junction.** Run `New-Item -ItemType Junction -Path $p -Target $new`. Rule: use a junction, not a normal copy, so the Windows path stays valid and the data lives on the new disk.
6. **Verify the actual path.** Run `Get-Item $p | Format-List FullName,LinkType,Target; fsutil reparsepoint query $p; Get-ChildItem $p | Measure-Object` and compare with `$new`. Rule: don't declare the switch done just because the command gave no error; the copy may be incomplete or the path may still be a normal directory.
7. **Reopen and validate.** Open OpenBot and check chats, agents, memories, downloads, and Shared. Only then delete the backup with `Remove-Item (Join-Path $env:USERPROFILE 'OpenBot.old') -Recurse -Force`.
8. **Update the references.** Search scripts, configurations, and environment variables for the old path and replace it with the new one. Rule: an old reference brings the data back to the local disk and creates two divergent copies.

## How the user wants the result
Reply in Italian, in a single short message: **Active path**, **Real data**, **Verification outcome**. If something is blocked, say so clearly and indicate the next step.

## Final verification
- `LinkType` is `Junction` and `Target` is the new path.
- File count and size consistent between backup and new path.
- OpenBot reopens and sees chats, agents, memories, and downloads.
- No process or script still uses the old path.