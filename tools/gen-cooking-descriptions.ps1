# Adds "Required Station: ..." to the end of food, drink and ingredient descriptions in
# Mods/BinaryNest_Farming_Cooking/Config/Localization.csv, for our foods and the vanilla ones.
#
#   powershell -NoProfile -File tools/gen-cooking-descriptions.ps1
#
# The stations come from the vanilla and mod recipes, so run this after changing a recipe,
# adding a food (add its name and description to Localization.csv first) or updating the game.
# A mod can only replace a vanilla description, not add to it, so the full English text is
# copied in. It's safe to run again: the old lines and vanilla rows are replaced.
#
# The game folder comes from -GameDir, or the one deploy-mods.ps1 saved.

[CmdletBinding()]
param([string]$GameDir)

$ErrorActionPreference = 'Stop'
$mod = Join-Path $PSScriptRoot '..\Mods\BinaryNest_Farming_Cooking\Config'
$localConfig = Join-Path $PSScriptRoot 'deploy-mods.local.txt'
if (-not $GameDir -and (Test-Path $localConfig)) { $GameDir = (Get-Content $localConfig -Raw).Trim() }
if (-not $GameDir) { throw 'No game folder set. Pass -GameDir "<folder with 7DaysToDie.exe>".' }
$vanilla = Join-Path $GameDir 'Data\Config'

# Raw meat's only recipe is unpacking a bundle, and the others aren't food or drink.
$skip = 'foodRawMeat', 'foodRawMeatBundle', 'drinkJarEmpty', 'foodPrepStation'

$label = 'Required Station: '
$csvPath = Join-Path $mod 'Localization.csv'
$utf8 = New-Object System.Text.UTF8Encoding($false)

$names = @{}          # every English text, by key
$vanillaRows = @{}
foreach ($row in Import-Csv (Join-Path $vanilla 'Localization.csv') -Encoding UTF8) {
    $vanillaRows[$row.Key] = $row
    $names[$row.Key] = $row.english
}
$modKeys = @{}
foreach ($row in Import-Csv $csvPath -Encoding UTF8) {
    $modKeys[$row.Key] = $true
    if (-not $vanillaRows.ContainsKey($row.Key)) { $names[$row.Key] = $row.english }
}

# Returns item name -> station names, in recipe order, for every food and drink with a recipe.
function Read-Stations([string]$File) {
    $found = [ordered]@{}
    $xml = New-Object System.Xml.XmlDocument
    $xml.Load($File)
    foreach ($recipe in $xml.SelectNodes('//recipe')) {
        $item = $recipe.GetAttribute('name')
        if ($item -cnotmatch '^(food|drink)' -or $skip -contains $item) { continue }
        $area = $recipe.GetAttribute('craft_area')
        $station = 'None'
        if ($area) {
            $station = $names[$area]
            if (-not $station) { throw "No English name for station '$area' ($item)." }
        }
        if (-not $found.Contains($item)) { $found[$item] = @() }
        if ($found[$item] -notcontains $station) { $found[$item] += $station }
    }
    return $found
}

$ours = Read-Stations (Join-Path $mod 'recipes.xml')
$theirs = Read-Stations (Join-Path $vanilla 'recipes.xml')

function Format-Row([string]$Key, [string]$Text) {
    return '{0},items,Food,,,"{1}"' -f $Key, $Text.Replace('"', '""')
}

# Our rows: drop the old station line and vanilla rows, then add the station again.
$lines = New-Object System.Collections.Generic.List[string]
$done = @{}
foreach ($line in [IO.File]::ReadAllLines($csvPath)) {
    $key = $line.Split(',')[0]
    if ($key -ne 'Key' -and $vanillaRows.ContainsKey($key)) { continue }
    $item = $key -replace 'Desc$', ''
    if ($key -cmatch 'Desc$' -and $ours.Contains($item)) {
        $text = $names[$key] -replace ('(\\n)*' + $label + '.*$'), ''
        $line = Format-Row $key ($text + '\n\n' + $label + ($ours[$item] -join ' or '))
        $done[$item] = $true
    }
    $lines.Add($line)
}
foreach ($item in $ours.Keys) {
    if (-not $done[$item]) { throw "Localization.csv has no description for $item." }
}

# Vanilla rows go at the end of the file.
$count = 0
foreach ($item in $theirs.Keys) {
    $key = $item + 'Desc'
    if (-not $names[$key]) { throw "The game has no description for $item." }
    $text = $names[$key].TrimEnd() -replace "\r?\n", '\n'
    $lines.Add((Format-Row $key ($text + '\n\n' + $label + ($theirs[$item] -join ' or '))))
    $count++
}

[IO.File]::WriteAllText($csvPath, ($lines -join "`n") + "`n", $utf8)
Write-Host "Added stations to $($ours.Count) of our descriptions and $count vanilla ones."
