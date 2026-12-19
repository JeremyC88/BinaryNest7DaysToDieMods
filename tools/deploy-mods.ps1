# Copies our mods into a 7 Days to Die install for testing.
#
#   powershell -NoProfile -File tools/deploy-mods.ps1                  # uses the saved game folder
#   powershell -NoProfile -File tools/deploy-mods.ps1 -GameDir "D:\7D2D"  # and saves it for next time
#   powershell -NoProfile -File tools/deploy-mods.ps1 -WhatIf          # show what would change
#
# The game folder is the one that contains 7DaysToDie.exe. It's different on every
# computer, so it comes from (first found wins):
#   1. -GameDir
#   2. the BINARYNEST_7D2D_DIR environment variable
#   3. tools/deploy-mods.local.txt (written by -GameDir, ignored by git)
#
# Each mod folder in the game is replaced with an exact copy of the repo's, so files
# removed from the repo are removed from the game too. Only the folders listed in
# $mods are touched: other mods, including the vanilla 0_TFP_Harmony, are left alone.

[CmdletBinding()]
param(
    [string]$GameDir,
    [switch]$WhatIf
)

$ErrorActionPreference = 'Stop'

$mods = @(
    'BinaryNest_Farming'
    'BinaryNest_Farming_Cooking'
    'BinaryNest_Weapons'
    'BinaryNest_ThrowingSpears'
    'BinaryNest_TypedStorage'
    'BinaryNest_CoopChickens'
    'BinaryNest_NewZombies'
)

$repo = Split-Path $PSScriptRoot -Parent
$localConfig = Join-Path $PSScriptRoot 'deploy-mods.local.txt'

$saveGameDir = [bool]$GameDir
if (-not $GameDir) { $GameDir = $env:BINARYNEST_7D2D_DIR }
if (-not $GameDir -and (Test-Path $localConfig)) { $GameDir = (Get-Content $localConfig -Raw).Trim() }
if (-not $GameDir) {
    throw "No game folder set. Run once with -GameDir `"<folder with 7DaysToDie.exe>`", or set BINARYNEST_7D2D_DIR."
}
if (-not (Test-Path (Join-Path $GameDir '7DaysToDie.exe'))) {
    throw "$GameDir doesn't look like a 7 Days to Die folder (no 7DaysToDie.exe)."
}
if ($saveGameDir -and -not $WhatIf) {
    Set-Content -Path $localConfig -Value $GameDir -Encoding utf8
    Write-Host "Saved game folder to $localConfig"
}

# The game keeps asset bundles open, so copying while it runs fails part way.
$running = Get-Process -Name '7DaysToDie' -ErrorAction SilentlyContinue |
    Where-Object { $_.Path -and $_.Path.StartsWith($GameDir, [StringComparison]::OrdinalIgnoreCase) }
if ($running -and -not $WhatIf) {
    throw "7 Days to Die is running from $GameDir. Close it before deploying."
}

$target = Join-Path $GameDir 'Mods'
New-Item -ItemType Directory -Force -Path $target | Out-Null

foreach ($mod in $mods) {
    $source = Join-Path $repo "Mods\$mod"
    if (-not (Test-Path (Join-Path $source 'ModInfo.xml'))) {
        throw "Missing $source\ModInfo.xml."
    }
    $destination = Join-Path $target $mod
    Write-Host "$mod -> $destination"

    # /MIR makes the destination an exact copy of the source. Its deletes stay inside $destination.
    $options = @('/MIR', '/NJH', '/NJS', '/NDL', '/NP', '/R:2', '/W:1')
    if ($WhatIf) { $options += '/L' }
    & robocopy $source $destination @options
    # Robocopy exit codes 0-7 mean success (with or without changes); 8 and up are failures.
    if ($LASTEXITCODE -ge 8) { throw "Copying $mod failed (robocopy exit code $LASTEXITCODE)." }
}

if ($WhatIf) { Write-Host 'Dry run only: nothing was copied.' } else { Write-Host 'Deployed.' }
exit 0
