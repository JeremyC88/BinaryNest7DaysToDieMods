# Zombie reference studio

Use the installed game as a local visual reference. The two concept sheets stay separate from the build. No API keys, AI models or network services are needed for modelling or rendering.

From the repository root in PowerShell, with uv and Blender installed, run the following. Change the paths if needed.

```powershell
$game = 'C:\Program Files (x86)\Steam\steamapps\common\7 Days To Die'
$blender = 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe'
$draft = 'art/drafts/new-zombies'
uv run --with UnityPy==1.25.4 --with numpy --with Pillow python -I "$draft/extract.py" $game
& $blender -b --factory-startup --python-exit-code 1 -P "$draft/studio.py"
& $blender -b --factory-startup --python-exit-code 1 -P "$draft/studio.py" -- --glass
& $blender -b --factory-startup --python-exit-code 1 -P "$draft/studio.py" -- --glass-v2
```

The first command needs the Python packages in the uv cache or access to PyPI. The Blender passes are independent after extraction. The scripts overwrite generated files under the ignored `local/` directory. Save edits under a different name before rebuilding. Keep files containing vanilla content local.

## Reviewing the scenes

Use the timeline markers at frames 1–5. Each scene has five matching numbered PNG renders. Switch to rendered shading for the material preview.

| Frame | Vanilla.blend | Glassback.blend |
| --- | --- | --- |
| 1 | Front | Rear three-quarter |
| 2 | Three-quarter | Rear |
| 3 | Side | Side |
| 4 | Rear | Front, full body |
| 5 | Wire overlay | Rear, full body |

The static LOD0 bodies use the prefab transforms and skin weights in metres. The Spider has been centred on the same line. The labels count the body mesh alone. Hair and eyes are separate where available. The shading approximates the game using albedo, tangent normals and roughness, metallic and occlusion channels. Normal maps are capped at 2K. The Nurse hair material comes from the Cocktail Waitress bundle in this build. Bundle or prefab changes may require updating the extractor.

## Animated Glassback

Open `local/Glassback-rig.blend` and press Space, or play `local/Glassback-walk.mp4`. Both angles show one armature. The second view is a linked collection instance in Studio. Hide the instance when inspecting the rig. Enable viewport overlays to see the bones in Pose Mode.

Select **Glassback | Mechanic rig** and use the Dope Sheet's Action Editor. Each walk has two actions. The Glassback version adds a dynamic spinal bend with partial neck and arm compensation. The Vanilla version keeps the sampled joint angles. Both play in place and use the same sole height correction. The closing key repeats frame 1. Set the timeline end to the value below to avoid pausing at the seam.

| Clip | Unity folder | Last playback frame at 30 fps |
| --- | --- | --- |
| walkForward | Base/Relax | 106 |
| walkForwardA | Base/Combat | 74 |
| walkForwardB | Base/Combat | 80 |
| walkForwardC | Base/Combat | 58 |

### Rebuild the rig

First build v2 as above. Close the BinaryNestModAssets project before using the batch editor. From the repository root, continue with the same PowerShell variables.

```powershell
$unity = 'C:\Program Files\Unity\Hub\Editor\2022.3.62f2\Editor\Unity.exe'
$project = (Resolve-Path unity/BinaryNestModAssets).Path
$out = (Resolve-Path "$draft/local").Path
uv run --with UnityPy==1.25.4 --with numpy --with Pillow python -I "$draft/weights.py" $game
& $unity -batchmode -nographics -quit -projectPath $project -executeMethod BinaryNest.Editor.ZombieMotion.Sample -bnGame $game -bnOut $out -logFile "$out/sample.log" | Out-Host
& $blender -b "$out/Glassback-v2.blend" --python-exit-code 1 -P "$draft/rig.py" -- --render
& $blender -b --factory-startup --python-exit-code 1 -P "$draft/encode.py"
```

Omit `--render` for the rig alone. Use `--test` in its place for three stills. Unity evaluates the original Humanoid clips on the Mechanic avatar. `weights.py` extracts the LOD0 body weights, bind transforms and modelling transforms. `rig.py` returns the procedural pieces to bind space, weights the sleeves to the arm and twist joints, and attaches each plate to a blend of spine and shoulder bones. Adjust `bend` in `motion.py` to change the posture, then rebuild the actions.

### Check Unity deformation

```powershell
& $blender -b "$out/Glassback-rig.blend" --python-exit-code 1 -P "$draft/check_rig.py"
& $unity -batchmode -nographics -quit -projectPath $project -executeMethod BinaryNest.Editor.GlassbackRigCheck.Validate -bnGame $game -bnOut $out -logFile "$out/validation.log" | Out-Host
Select-String -Path "$out/validation.log" -SimpleMatch '[Glassback]'
```

The check verifies the loop seam, then exports local bind geometry, weights and four poses per action for the hunched walks. The editor reconstructs a temporary skinned mesh on the vanilla skeleton, reapplies the sampled transforms and computes the posture correction in C#. Keep the correction in sync with `motion.py`. The check compares all vertices relative to the hips, excluding preview placement and ground correction. Its tolerance is 1 mm.

This tests the rig in Blender and Unity Editor. It does not install a mod, run the game's animator controller, export materials or create a release prefab. All extracted assets, rendered previews and motion samples stay under `local/`.

## In-game playtest

The [test mod](../../../Mods/BinaryNest_NewZombies/README.md) uses the vanilla Janitor, which has the ZMechanic prefab. Rebuild the embedded attachments after editing or regenerating the rig. The following commands use the paths defined above.

```powershell
& $blender -b "$out/Glassback-rig.blend" --python-exit-code 1 -P "$draft/export_mod.py"
dotnet build src/BinaryNest.NewZombies -c Release
& $unity -batchmode -force-d3d11 -quit -projectPath $project -executeMethod BinaryNest.Editor.GlassbackSpawnCheck.Validate -bnGame $game -bnOut $out -logFile "$out/spawn-check.log" | Out-Host
Select-String -Path "$out/spawn-check.log" -SimpleMatch '[Glassback]'
```

The editor and the game project share `GlassbackSkin.cs`. The check loads the exported accessories on a fresh Mechanic, applies the dye, plays a walk and five melee clips, and checks skin deformation and posture restoration. It exercises intact, impact and fractured glass, including recovery and death. The `shell-*.png` previews use the actual game accessory materials and a Standard shader approximation for the body. The check does not exercise gameplay damage calculations or launch a saved game.

## Glassback second pass

Open `local/Glassback-v2.blend`. Frames 1–5 show the over-the-shoulder view, shoulder detail, profile, front and back. The original Worker scene remains separate. Rerun the extractor once if you only have the first version's files. For a quick render, add `--proof` after `--glass-v2` to generate five smaller PNGs without overwriting the Blender files.

- `pose.py` applies a hunch, head turn, relaxed hands and staggered stance to the Mechanic before skinning. Re-run extraction after changing these angles. Poses are baked into the meshes. The timeline controls only the presentation angles.
- `workwear.py` colours the cloth islands, adds reflective bands and builds gathered sleeves around the posed arm joints. The shader uses the Mechanic's original textures.
- `glassback.py` projects growths onto the posed suit and sleeves. Edit the glass plates and torn edges in the Trinitite growth collection. The fabric splits are raised meshes over the intact suit. Refit the plate layout if you change the pose substantially.
- `local/Growth-v2.blend` contains only the procedural growth collection, in the coordinates of the hunched pose. Use File → Append → Collection to import it.

The study is a local visual prototype. It has no character rig, material bakes, damage states, distance meshes or game prefab.

## Glassback first pass

Edit individual pieces in the Glassback armour collection. The Worker is a temporary fit reference. Toggle the collection to compare silhouettes. To reuse just the original geometry, use File → Append → Armour.blend → Collection and select the Glassback collection. The collection library is written before parenting the plates to the Worker. It uses character-local coordinates with the feet at the origin and the back facing +Y.

`shell.py` controls the plate rows, shoulder placement, procedural minerals and fracture seams. The fractures are visual details in a single static state. The prototype still needs animation fitting, material baking, distance meshes, damage states and in-game integration.
