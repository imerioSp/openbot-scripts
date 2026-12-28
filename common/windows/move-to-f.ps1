param(
    [Parameter(Mandatory = $true)][string]$Name,
    [Parameter(Mandatory = $true)][string]$Source
)
$ErrorActionPreference = 'Stop'
$dest = "F:\UserData\$Name"

if (-not (Test-Path $Source)) { Write-Output "SORGENTE ASSENTE: $Source"; exit 1 }
$item = Get-Item $Source -Force
if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { Write-Output "GIA COLLEGATO: $Source"; exit 0 }

New-Item -ItemType Directory -Path $dest -Force | Out-Null
robocopy $Source $dest /E /COPY:DAT /R:1 /W:1 /NFL /NDL /NP /XJ | Out-Null
$rc = $LASTEXITCODE
if ($rc -ge 8) { Write-Output "ROBOCOPY FALLITO (codice $rc)"; exit 2 }

$srcSize = (Get-ChildItem $Source -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
$dstSize = (Get-ChildItem $dest -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
if ($srcSize -ne $dstSize) { Write-Output "DIMENSIONI DIVERSE: sorgente $srcSize byte, copia $dstSize byte"; exit 3 }

$old = "$Source.old"
if (Test-Path $old) { Write-Output "ESISTE GIA $old"; exit 4 }

try {
    Rename-Item $Source $old -ErrorAction Stop
} catch {
    Write-Output "RINOMINA FALLITA (file in uso): $($_.Exception.Message)"
    exit 6
}

cmd /c mklink /J "$Source" "$dest" | Out-Null
if (-not (Test-Path $Source)) {
    Rename-Item $old $Source
    Write-Output "COLLEGAMENTO FALLITO, ripristinata la cartella originale"
    exit 5
}

$ok = Test-Path (Join-Path $Source '.')
Remove-Item $old -Recurse -Force -ErrorAction SilentlyContinue

Write-Output ("OK: {0} -> {1} ({2:N0} MB)" -f $Source, $dest, ($srcSize / 1MB))
if (Test-Path $old) { Write-Output "ATTENZIONE: la vecchia copia resta in $old per file in uso" }
