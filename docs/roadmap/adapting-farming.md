# Adapting Farming: Roadmap & Spec

Versions of [Adapting Farming](../ideas/farming.md) and what each one includes. The next version is specified in detail. Later versions are rough until they become the next one.

| Version | Theme | Status |
| --- | --- | --- |
| [v0.1](#v01-carrots-and-wheat) | Carrots and Wheat | Complete (released as v0.1.0) |
| [v0.2](#v02-tomatoes-fruit-trees-and-forest-forage) | Tomatoes, fruit trees and forest forage | In progress (XML and inventory icons in place) |
| [v0.3+](#later-versions-tentative) | More crops, skill books, mechanics | Tentative |

---

## v0.1: Carrots and Wheat

**Goal:** add two new crops that work just like vanilla crops. Players can find them in the wild, find or buy seeds, plant them, watch them grow, harvest them, and craft more seeds.

### 1. Inventory items

| Item | Description | Icon |
| --- | --- | --- |
| Carrot Seed | Plantable seed that places the first growth stage | New |
| Wheat Seed | Plantable seed that places the first growth stage | New |
| Carrot | Food item with the same food and water values as the vanilla Potato | New |
| Wheat | Crafting resource, **not edible raw** | New |

- Carrot should `Extends` the vanilla potato item, so it inherits its stats and stays in line if the game rebalances it.
- Wheat is a plain resource item with no eat action. In v0.1 its only use is crafting seeds. Flour, bread and the rest come with [Expanded Cooking](../ideas/cooking.md).
- Icons go in `UIAtlases/ItemIconAtlas/`, with each file named exactly like the item or block it belongs to.

### 2. Recipes

| Output | Ingredients | Notes |
| --- | --- | --- |
| 1× Carrot Seed | 5× Carrot | Unlocked at the same progression level as Yucca seeds |
| 1× Wheat Seed | 5× Wheat | Unlocked at the same progression level as Corn seeds |

- Seed crafting is gated by progression, the same way vanilla seeds are. In v0.1 that's the vanilla farming progression (Living Off the Land). A later version will move the unlocks to farming skill books.

### 3. Planting and growth

- Seeds can be planted anywhere vanilla seeds can: farm plot blocks and normal soil.
- Each crop has three growth stages, each with a **new render**:

| Stage | Carrot | Wheat |
| --- | --- | --- |
| 1. Seedling | New render | New render |
| 2. Part grown | New render | New render |
| 3. Grown (harvestable) | New render | New render |

- Growth time, harvest yield, and the bonus from the Living Off the Land perk all match the vanilla potato.
- Harvesting a grown crop drops Carrots or Wheat, the same way the potato drops potatoes.
- Follow the vanilla seed → growing → harvest block pattern, using the potato blocks in `blocks.xml` as the template.

### 4. Wild foraging

| Crop | Biome | Works like | Render |
| --- | --- | --- | --- |
| Carrot | Forest | Wild Goldenrod | Uses the grown (stage 3) render |
| Wheat | Desert | Wild Yucca | Uses the grown (stage 3) render |

- Wild plants are separate blocks from the player-planted ones, the same way vanilla handles them. Harvesting one drops the crop and doesn't regrow.
- Spawn rates are added in `biomes.xml` and start at roughly the same rate as Goldenrod or Yucca.

### 5. Traders and loot

- **Trader Rekt** can sell Carrot Seeds and Wheat Seeds (`traders.xml`). They're part of his random stock, so they won't be there every restock, the same as other trader items.
- Seeds show up in the same loot as vanilla seeds, such as kitchen cupboards. The simplest way is to add them to the vanilla seed loot group(s) in `loot.xml`, so they appear everywhere vanilla seeds already do.

### 6. Localization

- Names and descriptions for all four items and every growth-stage block, in `Config/Localization.txt`.

### Files touched

| File | Changes |
| --- | --- |
| `ModInfo.xml` | Name, version `0.1.0`, description, author |
| `Config/items.xml` | Carrot, Wheat |
| `Config/blocks.xml` | Seed, growing and harvest blocks for each crop, plus wild variants |
| `Config/recipes.xml` | Two seed recipes |
| `Config/progression.xml` | Seed recipe unlocks (Carrot at the Yucca level, Wheat at the Corn level) |
| `Config/biomes.xml` | Wild carrot (forest) and wild wheat (desert) |
| `Config/loot.xml` | Seeds added to seed loot groups |
| `Config/traders.xml` | Seeds added to Trader Rekt |
| `Config/Localization.txt` | All new names and descriptions |
| `UIAtlases/ItemIconAtlas/` | Icons for the four items |
| `Resources/` | Unity asset bundle with the six growth-stage models |

> **Note on renders:** the new models are the biggest piece of work in v0.1, and they're the only part that isn't XML. They need a Unity asset bundle, which also means clients have to install the mod in multiplayer. To get started, the vanilla potato and corn models can stand in as placeholders so the XML can be built and tested before the real models are ready.

### Out of scope for v0.1

- Any recipe that uses Carrot or Wheat apart from seeds. That belongs in [Expanded Cooking](../ideas/cooking.md).
- Trees, other crops, or changes to farming mechanics.

### Acceptance checklist

- [x] Game loads with no XML errors in the console or log.
- [x] All four items show their correct icon, name and description.
- [x] Carrot gives the same food and water as a Potato when eaten.
- [x] Wheat can't be eaten.
- [x] Both seeds can be planted in a farm plot and in normal soil.
- [x] Both crops go through all three growth stages, each showing the right render.
- [x] Harvesting a grown crop gives Carrots or Wheat, with the same yield as a potato (Living Off the Land bonus included).
- [x] 5 Carrots craft 1 Carrot Seed, and 5 Wheat craft 1 Wheat Seed.
- [x] Carrot Seed can't be crafted until the Yucca seed level is unlocked, then becomes available.
- [x] Wheat Seed can't be crafted until the Corn seed level is unlocked, then becomes available.
- [x] Wild carrots spawn in a new forest world, and wild wheat spawns in the desert.
- [x] Wild plants use the grown render and drop the crop when harvested.
- [x] Trader Rekt sometimes has the seeds in stock, but not every restock (check over several restocks).
- [x] Seeds turn up in kitchen cupboards and other seed loot.
- [x] Multiplayer: works on a dedicated server with the mod on both server and client.

### Decisions

- **Seed crafting is gated:** Carrot Seed unlocks at the same level as Yucca seeds, and Wheat Seed later, at the same level as Corn seeds. Later versions will use farming skill books instead.
- **Raw wheat isn't edible:** it's only a crafting resource.
- **Trader Rekt stock is random:** the seeds are in his random selection, not guaranteed.

### Open questions for v0.1

- None right now.

---

## v0.2: Tomatoes, fruit trees and forest forage

**Goal:** grow every raw ingredient that [Expanded Cooking v0.2](expanded-cooking.md) needs. This version only adds produce, seeds and saplings. All processing (flour, oil, sauce and so on) and every meal lives in the cooking modlet.

### 1. What's new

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

### 2. Tomato

- Same pattern as carrots and wheat: seed → seedling → growing → harvestable, with three new renders and potato-level growth time, yield and Living Off the Land bonus.
- Tomato `Extends` the vanilla potato item for food and water values.
- Recipe: 5 Tomatoes → 1 Tomato Seed, unlocked at the same seed level as Blueberry seeds (settle in playtesting).
- Seeds go in the vanilla seed loot groups and Trader Rekt's random stock.

### 3. Fruit trees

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

### 4. Forest forage (sunflower, flax, sesame)

- Each plant is a wild-only block in the Forest biome, harvested like wild Goldenrod and spawning at about the same rate.
- They have **no seed item and no farm plot version**. Players can't plant or grow them, so seed snacks and trail mix stay a reason to explore the forest.
- Each one drops 2–4 of its seeds. The seeds are resources, not edible on their own, and are used for Trail Mix in Expanded Cooking.
- Each plant uses one new render (only the wild, grown stage is needed).

### 5. Files touched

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

### 6. Acceptance checklist

- [ ] Find or buy Tomato Seeds, plant them in a farm plot and in soil, and see all three growth stages.
- [ ] Harvest Tomatoes with the Living Off the Land bonus, and craft seeds after the unlock.
- [ ] Plant an Apple, Coconut and Cocoa Sapling, and watch each reach the fruiting stage.
- [ ] Harvest a fruiting tree, get fruit, and see it go back to the young stage and fruit again.
- [ ] Chopping a young tree gives wood and sometimes the sapling back.
- [ ] A wild fruiting tree gives fruit once, then becomes a plain vanilla tree.
- [ ] Check whether saplings can be placed in a farm plot (see open questions).
- [ ] Wild apple trees and forage plants spawn in the forest, and wild coconut and cocoa trees in the desert.
- [ ] Wild carrots no longer spawn in a new forest world. Carrot Seeds still turn up in loot and Trader Rekt's stock.
- [ ] Sunflower, flax and sesame drop seeds, have no seed or planting recipe, and can't be eaten.
- [ ] No XML errors with and without Expanded Cooking installed.

### Decisions for v0.2

- **Wild coconut and cocoa trees spawn in the desert.** 7 Days to Die has no tropical biome, and checking for coastline would be fiddly, so the desert is the closest fit.
- **Forage plants can't be farmed.** Sunflower, flax and sesame stay wild-only, so trail mix is a reason to explore the forest.
- **Wild carrots no longer spawn in the forest.** This keeps food scarce early in the game. Trail Mix from forest forage is now a way to find some food, and it's still a challenge without a good supply of pumpkin seeds. Carrot Seeds still come from loot, Trader Rekt and crafting. The wild carrot block and model are kept, and the spawn is only commented out in `biomes.xml`. Existing worlds keep the wild carrots they already have.

- **Fruit trees regrow with `DowngradeBlock`, in XML only.** No C# needed (see [Fruit trees](#3-fruit-trees)).
- **Placeholder models.** Tomato uses the blueberry bush, the apple tree uses the small oak, the coconut tree uses the juniper, and the forage plants use vanilla flower billboards. The v0.2 inventory icons are in the mod atlas.

### Open questions for v0.2

- **Saplings in farm plots.** The spec wanted soil only, but vanilla tree saplings follow the fertile-ground rule, and farm plots count as fertile. Is it fine to allow it, or do we need to block it? Blocking it may need C#. Check in game first.
- **Harvest feel.** Does a fruiting tree with 60 health feel right to harvest, and does the fruit drop all at once or a bit per hit? Tune in playtesting.

## Later versions (tentative)

Rough ideas based on the [plan in the idea page](../ideas/farming.md#plan). They'll be firmed up once v0.2 is done.

- **v0.3:** the remaining farm plot crops (onion, cabbage, sugar cane or sugar beet as a crafted sweetener).
- **v0.4:** balance and polish, and the hooks [Expanded Cooking](../ideas/cooking.md) needs.
- **Farming skill books (version TBD):** move seed and crop unlocks from the vanilla perk to a set of farming skill books.
- **Wild carrots (maybe, version TBD):** consider bringing wild carrots back to the forest, for example rarer than before or in another biome. They were turned off in v0.2 to keep early food scarce. To restore them, remove the comment markers around the carrot patch in `biomes.xml`.
- **v1.0:** first public release.
- **Later:** optional farming mechanics (watering, fertiliser, crop quality, seasons).
