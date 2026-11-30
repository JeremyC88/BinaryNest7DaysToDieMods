# Expanded Cooking (BinaryNest_Farming_Cooking)

Add-on to [Adapting Farming](../BinaryNest_Farming/README.md) that turns its crops into ingredients, meals and drinks. See the [v0.2 spec](../../docs/roadmap/expanded-cooking.md).

**Version:** 0.2.0 (in progress)
**Requires:** Adapting Farming (`BinaryNest_Farming`) 0.2 or later. The folder name sorts after `BinaryNest_Farming`, so it loads second, as it must.
**Built against:** the vanilla config in the current Steam build of 7 Days to Die (checked 2026-11-29)

## What's in it

| Kind | Internal names |
| --- | --- |
| Stations | `foodPrepStation` (no fuel, 4 tool slots), `cookingOven` (wood or coal, 2 tool slots) |
| Tool add-ons | `toolMortarAndPestle`, `toolPastaMaker`, `toolFruitPress`, `toolFermentingCrock` (prep station); `toolBakingTray`, `toolPizzaStone` (oven) |
| Ingredients | `foodWheatFlour`, `foodDough`, `foodPastry`, `foodBread`, `foodPasta`, `foodTomatoSauce`, `foodVinegar`, `foodMayonnaise`, `foodChickenMeat`, `foodCoconutOil`, `foodMilk`, `foodCheese` |
| Loot and trader only | `foodCanBakedBeans`, plus `foodMilk` |
| Recipe book | `cookPlantBasedDairyBook`: unlocks Milk from Coconut Oil |
| Meals and drinks | 28 foods and drinks, see the spec |

Foods and ingredients unlock with a new **Expanded Cooking** skill (levels 4 to 51). Each Home Cooking Weekly raises both it and the vanilla Food skill. It starts at 0, even in existing saves. The stations and their tools unlock with the vanilla **Workstations skill** (Forge Ahead, levels 6 to 40). See `Config/progression.xml`.

## Files

| File | What it does |
| --- | --- |
| `Config/blocks.xml` | The two stations |
| `Config/XUi_InGame/windows.xml`, `xui.xml` | Tool slot windows and the station window groups (`workstation_<blockName>`) |
| `Config/items.xml` | **Generated** by `tools/gen-cooking-items.ps1`. Edit the tables in that script, then run it from the repo root: `powershell -NoProfile -File tools/gen-cooking-items.ps1` |
| `Config/recipes.xml` | Every recipe |
| `Config/progression.xml` | The Expanded Cooking skill, and the Workstations skill unlock levels |
| `Config/loot.xml`, `Config/traders.xml` | Tools, Baked Beans, Milk and the book |
| `Config/Localization.csv` | Names and descriptions |
| `UIAtlases/ItemIconAtlas/` | Inventory PNGs named after each item or station ID |
| `Resources/binarynestcooking.unity3d` | Station prefabs and the six tool models |

## Station models

The stations use custom models. The built-in workstation settings show each tool when its slot is occupied. Clients need this modlet and its asset bundle installed to render the models in multiplayer.

To rebuild the bundle, open the [cooking Blender file](../../art/drafts/cooking-models/cooking-stations-and-tools.blend) in Blender. Run [the exporter](../../art/cooking/export_cooking_assets.py) in background mode with `unity/BinaryNestModAssets/Assets/Cooking/Source` as its argument after `--`. Then use **BinaryNest > Build Cooking Bundle** in Unity 2022.3.62f2, or run `unity run unity/BinaryNestModAssets -- -nographics -executeMethod BinaryNest.Editor.CookingBundleBuilder.Build` from the repository root.

## Testing

1. Copy both `BinaryNest_Farming` and this folder into the game's `Mods` folder.
2. Start a game and check the `F1` console for errors.
3. Quick setup from the console: `giveself foodPrepStation`, `giveself cookingOven`, then the tools and ingredients you need (for example `giveself resourceCropWheat 20`).
   Place both stations, then insert and remove each tool to check its in-world model and slot.
4. Expanded Cooking and Workstations skill unlocks: raise the skills with the creative menu or the `debugmenu` progression tools, or read Home Cooking Weekly and Forge Ahead magazines.
5. Work through the acceptance checklist in the [spec](../../docs/roadmap/expanded-cooking.md#acceptance-checklist).
