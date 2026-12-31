<#
.SYNOPSIS
Sposta la cartella .local del profilo utente su un percorso di destinazione configurabile e lascia una junction simbolica.

.DESCRIPTION
Pensato per essere eseguito come attività pianificata (es. come SYSTEM all'avvio, prima del login)
oppure manualmente con -DryRun per verificare l'operazione senza modificare nulla.
#>
param(
    [string]$SourcePath = (Join-Path $env:USERPROFILE '.local'),
    [string]$DestinationRoot = (Join-Path $env:LOCALAPPDATA 'OpenBot'),
    [string]$LogPath = (Join-Path $env:TEMP 'move-local-log.txt'),
    [string]$ScheduledTaskName = 'OpenBot-MoveLocalToF',
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'

$leaf = Split-Path -Path $SourcePath -Leaf
if ([string]::IsNullOrWhiteSpace($leaf)) {
    $leaf = '.local'
}
$dst = Join-Path $DestinationRoot $leaf

function Log([string]$m) {
    $line = "$(Get-Date -Format o) $m"
    if ($DryRun) {
        Write-Output "[DRY-RUN] $line"
        return
    }
    $logDir = Split-Path -Path $LogPath -Parent
    if ($logDir -and -not (Test-Path $logDir)) {
        New-Item -ItemType Directory -Path $logDir -Force | Out-Null
    }
    $line | Out-File -FilePath $LogPath -Append -Encoding utf8
}

try {
    Log "Avvio spostamento: $SourcePath -> $dst"

    if (-not (Test-Path $SourcePath)) {
        Log "Sorgente assente ($SourcePath), esco"
        exit 0
    }

    $item = Get-Item $SourcePath -Force
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        Log "Gia un collegamento ($SourcePath), niente da fare"
        exit 0
    }

    if ($DryRun) {
        $srcFiles = Get-ChildItem $SourcePath -Recurse -Force -File -ErrorAction SilentlyContinue
        $srcSize = ($srcFiles | Measure-Object Length -Sum).Sum
        Log ("Verrebbe copiato {0} -> {1} ({2} file, {3} byte) e creata la junction" -f $SourcePath, $dst, $srcFiles.Count, $srcSize)
        exit 0
    }

    if (-not (Test-Path $DestinationRoot)) {
        New-Item -ItemType Directory -Path $DestinationRoot -Force | Out-Null
    }

    # Copia
    robocopy $SourcePath $dst /E /COPYALL /R:1 /W:1 /NFL /NDL /NP | Out-Null
    $rc = $LASTEXITCODE
    if ($rc -ge 8) {
        Log "Copia fallita (robocopy codice $rc)"
        exit 1
    }

    # Verifica conteggio e dimensione
    $srcFiles = Get-ChildItem $SourcePath -Recurse -Force -File -ErrorAction SilentlyContinue
    $dstFiles = Get-ChildItem $dst -Recurse -Force -File -ErrorAction SilentlyContinue
    $srcSize = ($srcFiles | Measure-Object Length -Sum).Sum
    $dstSize = ($dstFiles | Measure-Object Length -Sum).Sum
    Log ("Sorgente: {0} file, {1} byte - Copia: {2} file, {3} byte" -f $srcFiles.Count, $srcSize, $dstFiles.Count, $dstSize)
    if ($srcFiles.Count -ne $dstFiles.Count -or $srcSize -ne $dstSize) {
        Log 'Verifica non superata: lascio originale intatto, nessun cambio'
        exit 2
    }

    # Rinomina originale e crea junction
    $backupName = "$leaf.old"
    Rename-Item -Path $SourcePath -NewName $backupName
    cmd /c mklink /J "$SourcePath" "$dst" | Out-Null

    $linked = Get-Item $SourcePath -Force -ErrorAction SilentlyContinue
    if ($linked -and ($linked.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        Log "Fatto: junction creata ($SourcePath -> $dst)"
    } else {
        Log 'ERRORE: junction non verificata'
        exit 3
    }
}
catch {
    Log ("Errore: " + $_.Exception.Message)
    exit 4
}
finally {
    if (-not $DryRun -and -not [string]::IsNullOrWhiteSpace($ScheduledTaskName)) {
        # L'attivita serve una volta sola
        Unregister-ScheduledTask -TaskName $ScheduledTaskName -Confirm:$false -ErrorAction SilentlyContinue
    }
}
