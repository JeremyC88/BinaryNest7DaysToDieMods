# Expanded Cooking (BinaryNest_Farming_Cooking)

Add-on to [Adapting Farming](../BinaryNest_Farming/README.md) that turns its crops into ingredients, meals and drinks. See the [v0.2 spec](../../docs/mods/expanded-cooking/v0.2/spec.md), the [v0.2.1 spec](../../docs/mods/expanded-cooking/v0.2.1/spec.md), the [v0.2.2 spec](../../docs/mods/expanded-cooking/v0.2.2/spec.md) and the [roadmap](../../docs/mods/expanded-cooking/roadmap.md).

**Version:** 0.2.2 (not yet released or tested in game). 0.2.1 is [here](https://github.com/JeremyC88/BinaryNest7DaysToDieMods/releases/tag/cooking-v0.2.1)
**Requires:** Adapting Farming (`BinaryNest_Farming`) 0.2 or later. The folder name sorts after `BinaryNest_Farming`, so it loads second, as it must.
**Built against:** the vanilla config in the current Steam build of 7 Days to Die (checked 2026-11-29)

## What's new in v0.2.2

- Flour, dough, pastry, pasta, tomato sauce, vinegar, mayonnaise, coconut oil, milk and cheese are **Ingredients** in [Typed Storage Boxes](../BinaryNest_TypedStorage/README.md), instead of Food. Typed Storage Boxes isn't needed: without it, nothing changes.
- `Config/items.xml` has hand edits that `tools/gen-cooking-items.ps1` doesn't know about, so don't regenerate it until the script is updated. See the [v0.2.2 spec](../../docs/mods/expanded-cooking/v0.2.2/spec.md#note-the-generator-is-out-of-date).

## What's in it

| Kind | Internal names |
| --- | --- |
| Stations | `foodPrepStation` (no fuel, 4 tool slots), `cookingOven` (wood or coal, 2 tool slots) |
| Tool add-ons | `toolMortarAndPestle`, `toolPastaMaker`, `toolFruitPress`, `toolFermentingCrock` (prep station); `toolBakingTray`, `toolPizzaStone` (oven) |
| Ingredients | `foodWheatFlour`, `foodDough`, `foodPastry`, `foodBread`, `foodPasta`, `foodTomatoSauce`, `foodVinegar`, `foodMayonnaise`, `foodChickenMeat`, `foodCoconutOil`, `foodMilk`, `foodCheese` |
| Loot and trader only | `foodCanBakedBeans`, plus `foodMilk` |
| Recipe book | `cookPlantBasedDairyBook`: unlocks Milk from Coconut Oil. Only a rare reward from tier 3 to 5 missions |
| Meals and drinks | 28 foods and drinks, see the spec |

Foods and ingredients unlock with a new **Expanded Cooking** skill (levels 4 to 51). Each Home Cooking Weekly raises both it and the vanilla Food skill. It starts at 0, even in existing saves. The stations and their tools unlock with the vanilla **Workstations skill** (Forge Ahead): the Food Preparation Station at 14 and its tools from 16 to 22, then the Oven at 30 and its tools at 32 and 34. See `Config/progression.xml`.

## Files

| File | What it does |
| --- | --- |
| `Config/blocks.xml` | The two stations |
| `Config/XUi_InGame/windows.xml`, `xui.xml` | Tool slot windows and the station window groups (`workstation_<blockName>`) |
| `Config/items.xml` | **Generated** by `tools/gen-cooking-items.ps1`. Edit the tables in that script, then run it from the repo root: `powershell -NoProfile -File tools/gen-cooking-items.ps1` |
| `Config/recipes.xml` | Every recipe |
| `Config/progression.xml` | The Expanded Cooking skill, and the Workstations skill unlock levels |
| `Config/loot.xml`, `Config/traders.xml` | Tools, Baked Beans and Milk, and the mission reward group with the book |
| `Config/quests.xml` | Adds the book to tier 3 to 5 mission rewards |
| `Config/Localization.csv` | Names and descriptions. The "Required Station" lines, and the vanilla descriptions at the end, are **generated** by `tools/gen-cooking-descriptions.ps1`. Run it after changing a recipe or updating the game: `powershell -NoProfile -File tools/gen-cooking-descriptions.ps1` |
| `UIAtlases/ItemIconAtlas/` | Inventory PNGs named after each item or station ID |
| `Resources/binarynestcooking.unity3d` | Station prefabs and the six tool models |

## Station models

The stations use custom models. The built-in workstation settings show each tool when its slot is occupied. Clients need this modlet and its asset bundle installed to render the models in multiplayer.

To rebuild the bundle, open the [cooking Blender file](../../art/drafts/cooking-models/cooking-stations-and-tools.blend) in Blender. Run [the exporter](../../art/cooking/export_cooking_assets.py) in background mode with `unity/BinaryNestModAssets/Assets/Cooking/Source` as its argument after `--`. Then use **BinaryNest > Build Cooking Bundle** in Unity 2022.3.62f2, or run `unity run unity/BinaryNestModAssets -- -nographics -executeMethod BinaryNest.Editor.CookingBundleBuilder.Build` from the repository root.

## Testing

Setup, tests and the acceptance checklist are in the [v0.2](../../docs/mods/expanded-cooking/v0.2/testing.md), [v0.2.1](../../docs/mods/expanded-cooking/v0.2.1/testing.md) and [v0.2.2](../../docs/mods/expanded-cooking/v0.2.2/testing.md) testing docs.
