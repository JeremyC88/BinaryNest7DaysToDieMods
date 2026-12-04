# Adapting Farming (BinaryNest_Farming)

Adds new crops to 7 Days to Die. See the [roadmap & spec](../../docs/roadmap/adapting-farming.md).

**Version:** 0.2.0 (in progress). 0.1.0 is [released](https://github.com/JeremyC88/BinaryNest7DaysToDieMods/releases/tag/v0.1.0).
**Built against:** the vanilla config in the current Steam build of 7 Days to Die (checked 2026-11-29)

## What's new in v0.2 (in progress)

| Item | Internal name | Notes |
| --- | --- | --- |
| Tomato | `foodCropTomato` | Edible, same as Potato |
| Tomato Seeds | `plantedTomato1` | 5 Tomatoes, unlocks with Blueberry seeds (seed skill level 12) |
| Apple | `foodCropApple` | Edible, same as Blueberries |
| Apple Sapling | `plantedAppleTree1` | 5 Apples, unlocks with Blueberry seeds |
| Coconut | `foodCropCoconut` | Edible, but only 1 food |
| Coconut Sapling | `plantedCoconutTree1` | 3 Coconuts, unlocks with Blueberry seeds |
| Cocoa Beans | `resourceCocoaBeans` | Resource, not edible raw. No cooking recipes yet |
| Cocoa Sapling | `plantedCocoaTree1` | 5 Cocoa Beans, unlocks with Blueberry seeds |
| Sunflower / Flax / Sesame Seeds | `resourceSunflowerSeeds`, `resourceFlaxSeeds`, `resourceSesameSeeds` | Resources, from wild forest plants only |

**Fruit trees:** `planted<Tree>1` (sapling) → `planted<Tree>2` (young) → `planted<Tree>3HarvestPlayer` (fruiting). Hitting a fruiting tree gives fruit, and when its health runs out it turns back into the young tree (`DowngradeBlock`) and fruits again. Harvesting it doesn't give a sapling. Chop the young tree for wood. Wild trees (`planted<Tree>3Harvest`) fruit once, then become a plain vanilla tree.

**Forage:** `plantedSunflower3Harvest`, `plantedFlax3Harvest` and `plantedSesame3Harvest` spawn in the pine forest. They have no seeds and can't be planted.

**Wild carrots:** no longer spawn in the pine forest, to keep food scarce early in the game. Carrot Seeds still come from loot, Trader Rekt and crafting. The wild carrot block and model are kept, and the spawn is commented out in `Config/biomes.xml` in case it comes back later. This only affects new worlds.

The v0.2 inventory icons are in `UIAtlases/ItemIconAtlas/`. Tomato, apple, coconut and cocoa each have three growth models in `Resources/binarynestfarmingv02.unity3d`. The bundle also contains the three wild forage models. Wild fruit trees share the player-grown fruiting models.

## What's in v0.1

| Item | Internal name | Notes |
| --- | --- | --- |
| Carrot | `foodCropCarrot` | Edible, same as Potato |
| Wheat | `resourceCropWheat` | Resource, not edible |
| Carrot Seeds | `plantedCarrot1` | 5 Carrots, unlocks with Yucca seeds (seed skill level 8) |
| Wheat Seeds | `plantedWheat1` | 5 Wheat, unlocks with Corn seeds (seed skill level 18) |

Growth: `planted<Crop>1` → `planted<Crop>2` → `planted<Crop>3HarvestPlayer`. Wild plants are `planted<Crop>3Harvest`.

Display names come from `Config/Localization.csv`. The game only loads a mod's localization from a file with exactly that name.

## Status of art

| What | Status |
| --- | --- |
| Carrot models (3 stages) | ✅ Custom models in `Resources/BinaryNestFarming.unity3d`, with cut-out leaf cards and 3 LODs each (grown carrot: 710 / 374 / 186 triangles). Wild carrots use a bigger `CarrotWild` model with white flower heads so they're easy to spot (they don't spawn in v0.2, but the model is kept) |
| Carrot and Carrot Seeds icons | ✅ `UIAtlases/ItemIconAtlas/foodCropCarrot.png`, `plantedCarrot1.png` (made with ChatGPT) |
| Wheat models (3 stages) | ✅ Custom models in the same bundle, built from cut-out cards with 3 LODs each (grown wheat: 1,056 / 704 / 264 triangles) |
| Wheat and Wheat Seeds icons | ✅ `resourceCropWheat.png`, `plantedWheat1.png` (made with ChatGPT) |

## Rebuilding the art

Icons and models follow the [art guide](../../docs/guides/art-guide.md).

1. **Models and textures:** from the repo root, run `blender --background --factory-startup --python art/farming/<crop>/build_<crop>.py` for each crop (`carrot`, `wheat`). Each script writes its FBX models and texture into the Unity project, and preview renders to `art/farming/<crop>/previews/`. Icons are made separately with ChatGPT (see the art guide).
2. **Asset bundle:** run Unity 2022.3.62f2 on `unity/BinaryNestModAssets` with `-batchmode -quit -executeMethod BinaryNest.Editor.FarmingBundleBuilder.Build`, or use the **BinaryNest > Build Farming Bundle** menu in the editor. This writes `Resources/BinaryNestFarming.unity3d` into this mod and checks the prefabs' `T_Block` tag against the game's own plants.

For v0.2, export the approved Blender file and build the separate bundle from the repo root.

```powershell
blender --background art/drafts/farming-v0.2-models/farming-v0.2-models.blend --python-exit-code 1 --python art/farming/export_farming_v02_assets.py -- unity/BinaryNestModAssets/Assets/FarmingV02/Source
unity run unity/BinaryNestModAssets -- -nographics -executeMethod BinaryNest.Editor.FarmingV02BundleBuilder.Build
```

The crop models use a custom wind shader (`BinaryNest/CropWind`) so they sway with the game's weather like vanilla plants.

Because the mod ships an asset bundle, multiplayer clients need the mod installed too, not just the server.

## Testing

1. Copy this folder into the game's `Mods` folder.
2. Start a new game and check the `F1` console for XML errors.
3. Use the creative menu (`U`, needs debug or creative mode) to spawn the items, or `giveself plantedCarrot1` in the console.
4. Work through the acceptance checklist in the [spec](../../docs/roadmap/adapting-farming.md#acceptance-checklist).

### Quick fruit tree test

Growing a tree from a sapling takes a while, so to test regrowth directly:

1. `giveself plantedAppleTree3HarvestPlayer` and place it on grass or dirt.
2. Hit it until its health runs out. You should get only apples (no sapling or grown tree), and it should turn into the young tree (`plantedAppleTree2`) instead of disappearing.
3. Wait for it to grow back into a fruiting tree (about one potato growth time), then harvest again.
4. Repeat with `plantedCoconutTree3HarvestPlayer` and `plantedCocoaTree3HarvestPlayer`, and check a wild tree (`plantedAppleTree3Harvest`) turns into a plain small oak after one harvest.
