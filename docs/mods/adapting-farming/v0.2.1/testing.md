# Adapting Farming v0.2.1: Testing

How to test v0.2.1 of [Adapting Farming](../idea.md). The [spec](spec.md) has the exact values. The XML patches have been checked against the vanilla files. v0.2.1 is released, and loads in game without XML errors. The checks below haven't been done yet.

## Setup

1. Copy `Mods/BinaryNest_Farming` into the game's `Mods` folder.
2. Start a game and check the `F1` console for XML errors. A patch that matches nothing is logged as a warning, so look for those too.
3. Use the creative menu (`U`, needs debug or creative mode) to spawn items and loot containers.
4. Keep a save from v0.2 with a planted tree, for the existing save check.

## Loot test

1. Place 30 or more Shamway shipping crates from the creative menu, break them open and loot them. Expect about 3 saplings from 30 crates. It's random, so 0 to 7 is normal.
2. Loot a Shamway food pile, kitchen cupboards, bins and dumpsters. None should ever hold a sapling. Carrot, Wheat and Tomato Seeds should still turn up.

## Seeds skill test

1. Read Southern Farming magazines (`giveself seedSkillMagazine 50`) and watch the Seeds page as the level goes up.
2. Stop at 12, 20, 21, 22, 26 and 30, and check what can be crafted.

## Acceptance checklist

- [ ] No XML errors or patch warnings, with and without Expanded Cooking installed.
- [ ] Shamway crates sometimes hold one sapling.
- [ ] No saplings in kitchens, junk, bins, food piles or other seed loot.
- [ ] Carrot, Wheat and Tomato Seeds are still found in those places.
- [ ] Tomato Seeds still unlock at Seeds level 12, and no sapling does.
- [ ] The Seeds skill goes up to 30 and stops there.
- [ ] Apple Sapling unlocks at 22, Coconut at 26 and Cocoa at 30, and not one level earlier.
- [ ] The Seeds page shows the three saplings in their own row, with the right names, icons and locks.
- [ ] Southern Farming magazines still turn up in loot after Seeds level 20.
- [ ] Trader Rekt still sometimes stocks saplings.
- [ ] A v0.2 save loads, keeps its Seeds level and planted trees, and can level past 20.
