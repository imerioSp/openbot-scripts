# Sposta C:\Users\<utente>\.local su F:\OpenBot\.local e lascia una junction.
# Eseguito come SYSTEM all'avvio, prima del login, quando nessun processo usa i file.
$ErrorActionPreference = 'Stop'

$src = Join-Path $env:USERPROFILE '.local'
$dst = 'F:\OpenBot\.local'
$log = 'F:\OpenBot\Shared\openbot-scripts\move-local-log.txt'

function Log($m) {
    "$(Get-Date -Format o) $m" | Out-File -FilePath $log -Append -Encoding utf8
}

try {
    Log 'Avvio spostamento .local'

    if (-not (Test-Path $src)) { Log 'Sorgente assente, esco'; exit 0 }

    $item = Get-Item $src -Force
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        Log 'Gia un collegamento, niente da fare'; exit 0
    }

    # Copia
    robocopy $src $dst /E /COPYALL /R:1 /W:1 /NFL /NDL /NP | Out-Null
    $rc = $LASTEXITCODE
    if ($rc -ge 8) { Log "Copia fallita (robocopy codice $rc)"; exit 1 }

    # Verifica conteggio e dimensione
    $srcFiles = Get-ChildItem $src -Recurse -Force -File -ErrorAction SilentlyContinue
    $dstFiles = Get-ChildItem $dst -Recurse -Force -File -ErrorAction SilentlyContinue
    $srcSize = ($srcFiles | Measure-Object Length -Sum).Sum
    $dstSize = ($dstFiles | Measure-Object Length -Sum).Sum
    Log ("Sorgente: {0} file, {1} byte - Copia: {2} file, {3} byte" -f $srcFiles.Count, $srcSize, $dstFiles.Count, $dstSize)
    if ($srcFiles.Count -ne $dstFiles.Count -or $srcSize -ne $dstSize) {
        Log 'Verifica non superata: lascio originale intatto, nessun cambio'; exit 2
    }

    # Rinomina originale e crea junction
    Rename-Item -Path $src -NewName '.local.old'
    cmd /c mklink /J "$src" "$dst" | Out-Null
    if (Test-Path (Join-Path $src 'share\opencode')) {
        Log 'Fatto: junction creata, dati su F'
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
    # L'attivita serve una volta sola
    Unregister-ScheduledTask -TaskName 'OpenBot-MoveLocalToF' -Confirm:$false -ErrorAction SilentlyContinue
}
