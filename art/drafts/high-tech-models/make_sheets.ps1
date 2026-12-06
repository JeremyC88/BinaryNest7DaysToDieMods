# Combine the preview renders into labelled contact sheets for review.
# Run after build_high_tech_models.py:  powershell -File make_sheets.ps1
Add-Type -AssemblyName System.Drawing
$dir = Join-Path $PSScriptRoot 'previews'

function New-Sheet($names, $out, $cols, $cw, $ch) {
    $names = @($names | Where-Object { Test-Path "$dir\$_.png" })
    if (-not $names) { return }
    $rows = [math]::Ceiling($names.Count / $cols)
    $bmp = New-Object System.Drawing.Bitmap ($cols * $cw), ($rows * ($ch + 34))
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.InterpolationMode = 'HighQualityBicubic'
    $g.Clear([System.Drawing.Color]::FromArgb(24, 24, 24))
    $font = New-Object System.Drawing.Font 'Segoe UI', 15
    for ($i = 0; $i -lt $names.Count; $i++) {
        $img = [System.Drawing.Image]::FromFile("$dir\$($names[$i]).png")
        $x = ($i % $cols) * $cw
        $y = [math]::Floor($i / $cols) * ($ch + 34)
        $g.DrawImage($img, $x, $y + 34, $cw, $ch)
        $img.Dispose()
        $g.DrawString($names[$i], $font, [System.Drawing.Brushes]::White, $x + 8, $y + 5)
    }
    $bmp.Save("$dir\$out", [System.Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose()
    $bmp.Dispose()
}

New-Sheet @('prototypeBench', 'toolInductionCoil', 'toolPrecisionLathe', 'toolCoreCalibrator', 'oreTrinititeBoulder',
    'resourceTrinitite', 'resourceTrinititeAlloy', 'resourcePowerCore', 'resourcePrototypeComponents') 'sheet-workshop.png' 3 480 480
New-Sheet @('meleeWpnBladeT4LaserSword', 'meleeWpnBladeT4PowerScythe', 'gunRifleT4Farsight', 'gunRifleT4Judgement',
    'gunBowT4VolleyCrossbow', 'thrownGrenadeT4Siren', 'ammoTrinititeSlug') 'sheet-weapons.png' 4 420 420
New-Sheet @('meleeWpnBladeT4LaserSword-side', 'meleeWpnBladeT4PowerScythe-side', 'gunRifleT4Farsight-side',
    'gunRifleT4Judgement-side', 'gunBowT4VolleyCrossbow-side') 'sheet-weapons-side.png' 1 1050 450

$melee = @('meleeWpnClubT4Skullbreaker', 'meleeWpnClubT4GyroBat', 'meleeWpnSledgeT4SeismicHammer',
    'meleeWpnSledgeT4RocketHammer', 'meleeWpnSpearT4RailLance', 'meleeWpnSpearT4StasisPike',
    'meleeWpnKnucklesT4HydraulicGauntlets', 'meleeWpnKnucklesT4ReactiveGauntlets', 'meleeWpnBatonT4ArcBaton',
    'meleeWpnBatonT4OverloadRod')
$guns = @('gunBowT4TorsionBow', 'gunHandgunT4CoilPistol', 'gunHandgunT4FlechetteSMG', 'gunMGT4SpoolGun',
    'gunMGT4BurstCarbine', 'gunShotgunT4Scorcher', 'gunShotgunT4FBITacticalShotgun', 'gunExplosivesT4Hailstorm',
    'gunExplosivesT4Tankbuster')
New-Sheet $melee 'sheet-melee.png' 4 420 420
New-Sheet ($melee | ForEach-Object { "$_-side" }) 'sheet-melee-side.png' 2 1050 450
New-Sheet $guns 'sheet-guns.png' 3 420 420
New-Sheet ($guns | ForEach-Object { "$_-side" }) 'sheet-guns-side.png' 2 1050 450
New-Sheet @('thrownGrenadeT4Siren', 'thrownGrenadeT4Stasis', 'thrownGrenadeT4Nova', 'mineT4Arc', 'mineT4Punch',
    'thrownChargeT4Breaching', 'thrownChargeT4Caustic', 'ammoTrinititeSlug', 'ammoRocketT4Hailstorm',
    'ammoRocketT4Tankbuster') 'sheet-explosives-ammo.png' 4 420 420
