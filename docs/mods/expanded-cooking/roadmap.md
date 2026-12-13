# Expanded Cooking: Roadmap

What each version of [Expanded Cooking](idea.md) adds, at a high level. Each version from Spec ready onwards has its own spec and testing doc. Work that isn't in a version yet goes in the [backlog](#later-versions). Version statuses are explained in the [mod docs guide](../README.md#roadmap-rules).

The first version is v0.2, to match [Adapting Farming v0.2](../adapting-farming/roadmap.md), whose crops it needs.

| Version | Theme | Status |
| --- | --- | --- |
| [v0.2](#v02-stations-and-recipes) | Stations and recipes | Testing |
| [v0.2.1](#v021-unlocks-and-descriptions) | Unlocks and descriptions | Testing (released as v0.2.1) |
| [v0.2.2](#v022-typed-storage-types) | Typed Storage types | Testing (released as v0.2.2) |
| [Later versions](#later-versions) | Backlog | Not scheduled |

---

## v0.2: Stations and recipes

**Status:** Testing. **Spec:** [v0.2 spec](v0.2/spec.md). **Tests:** [v0.2 testing](v0.2/testing.md)

**What it adds:** a cooking system that turns the Adapting Farming crops into food.

- **2 stations:** the Food Preparation Station and the Oven
- **6 tool add-ons:** Mortar and Pestle, Pasta Maker, Fruit Press and Fermenting Crock for the prep station, and Baking Tray and Pizza Stone for the oven
- **12 ingredients,** such as flour, dough, bread, pasta, sauce and cheese, plus Baked Beans in loot and trader stock
- **28 foods and drinks:** snacks, burgers and sandwiches, pizzas, pasta, pastries, desserts and drinks
- **1 recipe book** that unlocks Milk from Coconut Oil
- **A new Expanded Cooking skill,** raised by the vanilla Home Cooking Weekly magazines
- **Custom models** for both stations and all six tools

**Tasks:**

- [x] Add the stations, tool add-ons, tool windows and window groups
- [x] Add the ingredients, loot and trader stock, and the recipe book
- [x] Add the meals and drinks
- [x] Add the Expanded Cooking skill and the Forge Ahead unlocks
- [x] Add names, descriptions and inventory icons
- [x] Make the custom station and tool models, and build the asset bundle
- [x] Pass Unity validation and a dedicated server boot
- [ ] Check the station windows in game
- [ ] Playtest on a client and pass the acceptance checklist
- [ ] Settle the coconut and milk ratios, and the recipe book's name
- [x] Release: v0.2 wasn't released on its own. It's included in v0.2.1

---

## v0.2.1: Unlocks and descriptions

**Status:** Testing (released as v0.2.1). **Spec:** [v0.2.1 spec](v0.2.1/spec.md). **Tests:** [v0.2.1 testing](v0.2.1/testing.md)

**What it changes:** a patch from playtesting v0.2.

- **Fix:** the Food Preparation Station's icon is in the right place on the Workstations page
- **Later stations:** the Food Preparation Station comes with the Brooding Lamp and the Oven with the Apiary. Each station's tools follow a couple of levels apart
- **Early foods reordered:** juices first, then flour, dough and Chicken Meat
- **Trail Mix by hand,** with no station
- **Required station** in the description of every craftable food, drink and ingredient, including the vanilla ones
- **Plant-Based Dairy book** only as a rare reward from tier 3 to 5 missions

**Tasks:**

- [x] Change the station and tool unlocks, and put the icons in level order
- [x] Reorder the first Expanded Cooking unlocks
- [x] Make Trail Mix craftable by hand
- [x] Move the recipe book from loot and traders to mission rewards
- [x] Write the description script and add the station lines
- [x] Update the mod version and README
- [ ] Pass the acceptance checklist
- [x] Release v0.2.1

---

## v0.2.2: Typed Storage types

**Status:** Testing (released as v0.2.2). **Spec:** [v0.2.2 spec](v0.2.2/spec.md). **Tests:** [v0.2.2 testing](v0.2.2/testing.md)

**What it changes:** a compatibility patch for [Typed Storage Boxes](../typed-storage/idea.md).

- **Cooking ingredients in Ingredients:** flour, dough, pastry, pasta, tomato sauce, vinegar, mayonnaise, coconut oil, milk and cheese get the `StorageType` property, instead of sorting into Food by name. Expanded Cooking still works without Typed Storage Boxes

**Tasks:**

- [x] Add the `StorageType` property to the ten items, and to the item generator
- [x] Update the mod version and README
- [x] Bring `tools/gen-cooking-items.ps1` up to date with the hand edits in `items.xml` (see the [spec](v0.2.2/spec.md#the-item-generator)). It now writes exactly the committed file
- [ ] Pass the acceptance checklist, with Typed Storage Boxes
- [x] Release v0.2.2, after Typed Storage Boxes v0.1.0

---

## Later versions

The backlog: work that isn't in a version yet, in no particular order. New roadmap items go here.

- **More add-ons:** smoking, brewing and other jobs as new tool add-ons for the existing stations.
- **Feast buffs:** food buffs for the feast tier.
- **Balance:** balance food values and buffs across the tiers.
- **Cocoa recipes:** chocolate and the rest, using Adapting Farming's Cocoa Beans.
- **Crafted sweetener:** sugar beet or sugar cane, once Adapting Farming adds more farm plot crops.
- **Electric oven:** a powered oven needs C#.

## Early plan

The first plan from the idea page, kept for reference. v0.2 covers Phase 1, and the stations already have custom models and progression unlocks.

1. **Phase 1 (v0.2), stations and recipes:** the Food Preparation Station and Oven with their tool add-ons, all ingredients, and the full set of meals and drinks.
2. **Phase 2, more add-ons:** smoking, brewing and other jobs as new tool add-ons for the existing stations.
3. **Phase 3, buffs:** food buffs for the feast tier.
4. **Phase 4, balance:** balance food values and buffs across the tiers.
5. **Phase 5, polish:** custom models and icons, and unlocks through progression.
