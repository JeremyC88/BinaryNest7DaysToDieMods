# Adapting Farming v0.2: Spec

Exact requirements for v0.2 of [Adapting Farming](../idea.md). The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

**Status:** testing. The XML, inventory icons and custom models are built. The acceptance checklist hasn't been run yet.

**Goal:** grow every raw ingredient that [Expanded Cooking v0.2](../../expanded-cooking/v0.2/spec.md) needs. This version only adds produce, seeds and saplings. All processing (flour, oil, sauce and so on) and every meal lives in the cooking modlet.

## 1. What's new

| Kind | Crop | Produce | Planted with | Where it grows |
| --- | --- | --- | --- | --- |
| Farm plot crop | Tomato | Tomato (edible) | Tomato Seed | Farm plots and soil, like v0.1 crops |
| Fruit tree | Apple Tree | Apple (edible) | Apple Sapling | Soil only, not farm plots |
| Fruit tree | Coconut Tree | Coconut (edible) | Coconut Sapling | Soil only, not farm plots |
| Fruit tree | Cocoa Tree | Cocoa Beans (not edible raw) | Cocoa Sapling | Soil only, not farm plots |
| Wild forage | Sunflower | Sunflower Seeds | Can't be planted | Forest biome only |
| Wild forage | Flax | Flax Seeds | Can't be planted | Forest biome only |
| Wild forage | Sesame | Sesame Seeds | Can't be planted | Forest biome only |

Suggested internal names, following v0.1: `foodCropTomato`, `foodCropApple`, `foodCropCoconut`, `resourceCocoaBeans`, `resourceSunflowerSeeds`, `resourceFlaxSeeds`, `resourceSesameSeeds`, and `plantedTomato1`, `plantedAppleTree1`, `plantedCoconutTree1`, `plantedCocoaTree1` for the seed and sapling items.

## 2. Tomato

- Same pattern as carrots and wheat: seed → seedling → growing → harvestable, with three new renders and potato-level growth time, yield and Living Off the Land bonus.
- Tomato `Extends` the vanilla potato item for food and water values.
- Recipe: 5 Tomatoes → 1 Tomato Seed, unlocked at the same seed level as Blueberry seeds (settle in playtesting).
- Seeds go in the vanilla seed loot groups and Trader Rekt's random stock.

## 3. Fruit trees

- Saplings grow through three stages (sapling, young tree, fruiting tree), each with a custom model. They take about three times as long as a potato to reach fruiting.
- **Harvesting doesn't remove the tree.** Harvesting a fruiting tree drops fruit and turns it back into the young-tree stage, which grows back to fruiting.
- **How it works (prototyped, XML only):** the fruiting tree is a vanilla tree block (class `ModelTree`) with `FallOver` set to false and `DowngradeBlock` set to the young tree. I checked the game code (`Block.OnBlockDamaged`, `BlockModelTree.OnBlockDestroyedBy`, `GameUtils.HarvestOnAttack`):
  - When a block's health runs out and it reports "downgrade", the engine swaps it for its `DowngradeBlock` instead of removing it. A tree reports "downgrade" when `FallOver` is false.
  - Harvest drops go to the player from the hits themselves, so the fruit still drops.
  - Leftover damage only carries over to the new block when `EnablePassThroughDamage` is set (off by default), so one big hit won't also destroy the young tree.
  - Vanilla even has this idea commented out on its potato (`DowngradeBlock` back to the seed).
- The fruiting tree has low health (60), so a few hits pick the fruit. Harvesting it doesn't give a sapling. The young tree is a normal tree: chop it for wood and a 50% chance of the sapling back.
- Saplings use the vanilla tree-sapling rules for where they can be planted (grass, dirt and other fertile ground).

| Tree | Fruit per harvest | Sapling recipe | Wild version |
| --- | --- | --- | --- |
| Apple | 3–5 Apples | 5 Apples → 1 Apple Sapling | Forest |
| Coconut | 2–3 Coconuts | 3 Coconuts → 1 Coconut Sapling | Desert |
| Cocoa | 3–5 Cocoa Beans | 5 Cocoa Beans → 1 Cocoa Sapling | Desert (rarer than coconut) |

- Apple `Extends` vanilla blueberries for food and water. Coconut is edible but gives little food. Its real value is coconut water, oil and milk in Expanded Cooking.
- Cocoa Beans are a resource, not edible raw. **No cooking recipes use them in v0.2.** Chocolate and the rest come in a later Expanded Cooking version. Until then, their only use is crafting more saplings.
- Saplings show up in seed loot and Trader Rekt's random stock. The sapling recipes unlock with the same seed level as Tomato.
- Wild trees use the fruiting render, drop fruit once and don't regrow, like wild crops.

## 4. Forest forage (sunflower, flax, sesame)

- Each plant is a wild-only block in the Forest biome, harvested like wild Goldenrod and spawning at about the same rate.
- They have **no seed item and no farm plot version**. Players can't plant or grow them, so seed snacks and trail mix stay a reason to explore the forest.
- Each one drops 2–4 of its seeds. The seeds are resources, not edible on their own, and are used for Trail Mix in Expanded Cooking.
- Each plant uses one new render (only the wild, grown stage is needed).

## 5. Files touched

| File | Changes |
| --- | --- |
| `ModInfo.xml` | Version `0.2.0` |
| `Config/items.xml` | Tomato, Apple, Coconut, three forage seed items |
| `Config/blocks.xml` | Tomato stages, both tree stages and wild trees, three wild forage plants |
| `Config/recipes.xml` | Tomato Seed, Apple Sapling, Coconut Sapling |
| `Config/progression.xml` | Seed and sapling unlocks |
| `Config/biomes.xml` | Wild apple trees and forage (forest), wild coconut and cocoa trees (desert). Wild carrots turned off (forest) |
| `Config/loot.xml`, `Config/traders.xml` | Tomato Seeds and saplings |
| `Config/Localization.csv` | All new names and descriptions |
| `UIAtlases/ItemIconAtlas/` | Icons for all new items |
| `Resources/` | Tomato (3), apple (3), coconut (3), cocoa (3) and forage (3) models in `binarynestfarmingv02.unity3d` |

## Decisions for v0.2

- **Wild coconut and cocoa trees spawn in the desert.** 7 Days to Die has no tropical biome, and checking for coastline would be fiddly, so the desert is the closest fit.
- **Forage plants can't be farmed.** Sunflower, flax and sesame stay wild-only, so trail mix is a reason to explore the forest.
- **Wild carrots no longer spawn in the forest.** This keeps food scarce early in the game. Trail Mix from forest forage is now a way to find some food, and it's still a challenge without a good supply of pumpkin seeds. Carrot Seeds still come from loot, Trader Rekt and crafting. The wild carrot block and model are kept, and the spawn is only commented out in `biomes.xml`. Existing worlds keep the wild carrots they already have.

- **Fruit trees regrow with `DowngradeBlock`, in XML only.** No C# needed (see [Fruit trees](#3-fruit-trees)).
- **Placeholder models.** Tomato uses the blueberry bush, the apple tree uses the small oak, the coconut tree uses the juniper, and the forage plants use vanilla flower billboards. The v0.2 inventory icons are in the mod atlas.
- **Saplings can go in farm plots in v0.2.** Soil only is the goal, but XML can't enforce it. The game's plant rule (`BlockPlant.CanGrowOn` and `BlockPlantGrowing.CanGrowOn`) only checks that the ground's fertility is at least the plant's `FertileLevel`. Saplings need 1, dirt (`Mdirt`) is 5 and farmland (`Mfarmland`) is 16, so farm plots always pass. Blocking them needs a Harmony patch on `CanGrowOn`, which would stop the mod being XML-only, so it's in the [backlog](../roadmap.md#later-versions).
- **Fruit tree harvest feels right.** Fruiting trees keep 60 health, as specced.

