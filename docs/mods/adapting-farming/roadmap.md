# Adapting Farming: Roadmap

What each version of [Adapting Farming](idea.md) adds, at a high level. Each version from Spec ready onwards has its own spec and testing doc. Work that isn't in a version yet goes in the [backlog](#later-versions). Version statuses are explained in the [mod docs guide](../README.md#roadmap-rules).

| Version | Theme | Status |
| --- | --- | --- |
| [v0.1](#v01-carrots-and-wheat) | Carrots and Wheat | Completed (released as v0.1.0) |
| [v0.2](#v02-tomatoes-fruit-trees-and-forest-forage) | Tomatoes, fruit trees and forest forage | Completed (released as v0.2.0) |
| [v0.2.1](#v021-sapling-balance) | Sapling balance | Testing (released as v0.2.1) |
| [v0.2.2](#v022-typed-storage-types) | Typed Storage types | Testing (released as v0.2.2) |
| [v0.3](#v03-more-farm-plot-crops) | More farm plot crops | Proposed |
| [v0.4](#v04-balance-and-polish) | Balance and polish | Proposed |
| [v1.0](#v10-first-public-release) | First public release | Proposed |
| [Later versions](#later-versions) | Backlog | Not scheduled |

---

## v0.1: Carrots and Wheat

**Status:** Completed (released as v0.1.0). **Spec:** [v0.1 spec](v0.1/spec.md). **Tests:** [v0.1 testing](v0.1/testing.md)

**What it adds:** two new crops that work just like vanilla crops.

- **2 crops:** Carrot (edible) and Wheat (a crafting resource)
- **2 seeds,** crafted from the crops and found in loot and Trader Rekt's stock
- **6 custom growth-stage models,** three for each crop, plus a wild carrot model
- **Wild carrots** in the forest and **wild wheat** in the desert

**Tasks:**

- [x] Add the items, seed recipes and unlocks
- [x] Add the growth-stage blocks, wild plants, loot and trader stock
- [x] Make the custom models and icons, and build the asset bundle
- [x] Add names and descriptions
- [x] Pass the acceptance checklist, including on a dedicated server
- [x] Release v0.1.0

---

## v0.2: Tomatoes, fruit trees and forest forage

**Status:** Completed (released as v0.2.0). **Spec:** [v0.2 spec](v0.2/spec.md). **Tests:** [v0.2 testing](v0.2/testing.md)

**What it adds:** every raw ingredient that [Expanded Cooking v0.2](../expanded-cooking/roadmap.md) needs.

- **1 farm plot crop:** Tomato
- **3 fruit trees:** Apple, Coconut and Cocoa. Harvesting one doesn't remove it: it goes back to a young tree and fruits again
- **3 wild forest forage plants:** Sunflower, Flax and Sesame, which can't be planted
- **Wild carrots turned off** in the forest, to keep early food scarce

**Tasks:**

- [x] Add the tomato, fruit trees and forage plants in XML
- [x] Make the inventory icons
- [x] Make the custom models and build the v0.2 asset bundle
- [x] Turn off wild carrots
- [x] Decide whether saplings can go in farm plots: allowed in v0.2, because blocking them needs C# (see the [backlog](#later-versions))
- [x] Tune how fruiting trees feel to harvest: they feel right as they are
- [x] Pass the acceptance checklist
- [x] Release v0.2.0

---

## v0.2.1: Sapling balance

**Status:** Testing (released as v0.2.1). **Spec:** [v0.2.1 spec](v0.2.1/spec.md). **Tests:** [v0.2.1 testing](v0.2.1/testing.md)

**What it changes:** a balance patch that makes fruit trees a later reward.

- **Saplings only in Shamway crates,** as a small chance. They no longer turn up in junk, kitchens, food piles or other loot
- **Later sapling unlocks:** Apple, then Coconut, then Cocoa, all after the vanilla seeds. The Seeds skill goes up to level 30 to fit them

**Tasks:**

- [x] Move saplings out of the seed loot and into Shamway crates
- [x] Raise the Seeds skill's maximum level, and add the sapling unlocks and their row on the page
- [x] Update the mod version and README
- [ ] Pass the acceptance checklist
- [x] Release v0.2.1

---

## v0.2.2: Typed Storage types

**Status:** Testing (released as v0.2.2). **Spec:** [v0.2.2 spec](v0.2.2/spec.md). **Tests:** [v0.2.2 testing](v0.2.2/testing.md)

**What it changes:** a compatibility patch for [Typed Storage Boxes](../typed-storage/idea.md).

- **Forest forage in Ingredients:** Sunflower, Flax and Sesame Seeds and Cocoa Beans get the `StorageType` property, so they sort with the vanilla crops instead of Resources. Adapting Farming still works without Typed Storage Boxes

**Tasks:**

- [x] Add the `StorageType` property to the four items
- [x] Update the mod version and README
- [ ] Pass the acceptance checklist, with Typed Storage Boxes
- [x] Release v0.2.2, after Typed Storage Boxes v0.1.0

---

## v0.3: More farm plot crops

**Status:** Proposed

The remaining farm plot crops: onion, cabbage, and sugar cane or sugar beet as a crafted sweetener.

## v0.4: Balance and polish

**Status:** Proposed

Balance and polish, and the hooks [Expanded Cooking](../expanded-cooking/idea.md) needs.

## v1.0: First public release

**Status:** Proposed

---

## Later versions

The backlog: work that isn't in a version yet, in no particular order. New roadmap items go here.

- **Farming skill books:** move seed and crop unlocks from the vanilla perk to a set of farming skill books.
- **Wild carrots (maybe):** consider bringing wild carrots back to the forest, for example rarer than before or in another biome. They were turned off in v0.2 to keep early food scarce. To restore them, remove the comment markers around the carrot patch in `biomes.xml`.
- **Optional farming mechanics:** watering, fertiliser, crop quality, seasons.
- **Saplings in soil only:** stop saplings being planted in farm plots. XML can only set the lowest fertility a plant grows on, so this needs a Harmony patch on `CanGrowOn` that also checks a highest fertility. That would make the mod ship a DLL and need EAC turned off. See the [v0.2 spec](v0.2/spec.md#decisions-for-v02).

## Early plan

The first plan from the idea page, kept for reference. v0.1 and v0.2 replaced Phases 1–4.

1. **Phase 1, one crop end to end:** add carrots using a reused model. Seed, growth stages, harvest, one recipe, and a place to get the seeds.
2. **Phase 2, more crops:** wheat, flour and bread, and the remaining farm plot crops.
3. **Phase 3, trees:** a sapling that grows into a tree and can be harvested over and over.
4. **Phase 4, custom assets:** proper models and icons.
5. **Phase 5, mechanics (optional):** watering, fertiliser, crop quality, seasons.
