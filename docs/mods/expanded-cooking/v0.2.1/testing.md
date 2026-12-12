# Expanded Cooking v0.2.1: Testing

How to test v0.2.1 of [Expanded Cooking](../idea.md). The [spec](spec.md) has the exact values. The XML patches have been checked against the vanilla files. v0.2.1 is released, and loads in game without XML errors. The checks below haven't been done yet. The [v0.2 checklist](../v0.2/testing.md) still applies, except for its unlock levels and where the recipe book is found.

## Setup

1. Copy both `Mods/BinaryNest_Farming` and `Mods/BinaryNest_Farming_Cooking` into the game's `Mods` folder.
2. Start a game and check the `F1` console for XML errors. A patch that matches nothing is logged as a warning, so look for those too.
3. Use Forge Ahead and Home Cooking Weekly magazines from the creative menu to raise the skills.

## Unlock test

1. Open the Workstations page before reading anything, and check the icon order in the first three rows against the spec.
2. Read Forge Ahead one level at a time from 13 to 34. At each level, check that the page and the crafting menu agree.

## Recipe book test

Missions are random, so a quick check of the files comes first:

1. In the save game's `ConfigsDump` folder (written when the game starts), check that `cookPlantBasedDairyBook` is in `loot.xml` only inside `groupQuestSchematicsDairy`, and isn't in `traders.xml`.
2. Check in `quests.xml` that only tier 3, 4 and 5 missions use `groupQuestSchematicsDairy`.
3. For an in-game check, temporarily raise the book's weight to .9, finish a tier 3 mission and see it offered. Then put the weight back.

## Acceptance checklist

- [ ] No XML errors, patch warnings or missing item references in the log.

**Unlocks**

- [ ] The Food Preparation Station unlocks at Forge Ahead 14, not before.
- [ ] Its tools unlock at 16 (Mortar and Pestle), 18 (Fruit Press), 20 (Fermenting Crock) and 22 (Pasta Maker).
- [ ] The Oven unlocks at 30, the Baking Tray at 32 and the Pizza Stone at 34.
- [ ] Every icon on the Workstations page is in level order, and its lock clears at the right level.
- [ ] The vanilla unlocks haven't moved. Check the Nesting Box (24) and Gatherer (26) in particular.
- [ ] Trail Mix, Coconut Water and the three juices unlock at Expanded Cooking 4.
- [ ] Wheat Flour, Dough, Bread, Beans on Toast, Chicken Meat and Coconut Oil unlock at Expanded Cooking 8.
- [ ] All six tools still turn up in kitchen loot and trader stock.

**Trail Mix**

- [ ] Trail Mix can be crafted from the backpack at Expanded Cooking 4, with no station.

**Descriptions**

- [ ] Pizza says "Required Station: Oven", Dough says "Food Preparation Station", and a Meat Burger says "Campfire".
- [ ] Vanilla foods have the line too: Bacon and Eggs (Campfire), Beer (Chemistry Station) and Cornmeal (None).
- [ ] Foods with no recipe, such as an Apple or a Can of Tuna, have no line.
- [ ] The text fits in the item window for the longest descriptions.
- [ ] The rest of each vanilla description is unchanged.

**Recipe book**

- [ ] The book isn't sold by traders or found in loot.
- [ ] A tier 3, 4 or 5 mission can offer it. Tier 1, 2 and 6 missions never do.
- [ ] Reading it still unlocks Milk from Coconut Oil.

**Existing saves**

- [ ] A v0.2 save loads, and its stations, tools and read books still work.
