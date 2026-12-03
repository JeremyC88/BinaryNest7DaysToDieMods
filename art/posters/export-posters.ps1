<#
.SYNOPSIS
Saves the weapon and zombie posters as PNG files, using Edge or Chrome without opening a window.

.EXAMPLE
.\export-posters.ps1
Saves every poster to the out folder at 1600 x 2000.

.EXAMPLE
.\export-posters.ps1 -Poster shotguns, rifles -Scale 2
Saves two posters at 3200 x 4000.

.EXAMPLE
.\export-posters.ps1 -Poster zombies-bosses
Saves one zombie poster.
#>
param(
    # Poster ids from posters.js or zombies.js, such as shotguns or zombies-bosses. Leave out to save them all.
    [string[]]$Poster,
    # 1 gives 1600 x 2000. 2 gives 3200 x 4000.
    [ValidateRange(1, 3)][int]$Scale = 1
)

$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot

$browser = @(
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "$env:LocalAppData\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) { throw 'Could not find Edge or Chrome.' }

# Weapon posters are saved as high-tech-<id>.png, and zombie posters as <id>.png.
$fileNames = [ordered]@{}
foreach ($source in @(@('posters.js', 'high-tech-'), @('zombies.js', ''))) {
    $text = Get-Content (Join-Path $here $source[0]) -Raw
    foreach ($match in [regex]::Matches($text, 'id:\s*"([^"]+)"')) {
        $fileNames[$match.Groups[1].Value] = "$($source[1])$($match.Groups[1].Value).png"
    }
}
$allIds = @($fileNames.Keys)
if (-not $Poster) { $Poster = $allIds }
$unknown = $Poster | Where-Object { $_ -notin $allIds }
if ($unknown) { throw "Unknown poster: $($unknown -join ', '). Choose from: $($allIds -join ', ')" }

$out = Join-Path $here 'out'
New-Item -ItemType Directory -Force $out | Out-Null
# A separate profile, so this works while the browser is open.
$profileDir = Join-Path $env:TEMP 'binarynest-poster-export'
$page = ([Uri](Join-Path $here 'index.html')).AbsoluteUri

foreach ($id in $Poster) {
    $file = Join-Path $out $fileNames[$id]
    if (Test-Path $file) { Remove-Item $file }
    $arguments = @(
        '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
        "--user-data-dir=`"$profileDir`"",
        "--force-device-scale-factor=$Scale",
        '--window-size=1600,2000',
        '--virtual-time-budget=5000',
        "--screenshot=`"$file`"",
        "`"$page`?poster=$id`""
    )
    Start-Process -FilePath $browser -ArgumentList $arguments -Wait -NoNewWindow -RedirectStandardError (Join-Path $env:TEMP 'binarynest-poster-export.log')
    if (Test-Path $file) { "Saved $file" } else { Write-Warning "Couldn't save the $id poster." }
}
