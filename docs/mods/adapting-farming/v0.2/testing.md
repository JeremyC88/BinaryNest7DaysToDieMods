# Adapting Farming v0.2: Testing

How to test v0.2 of [Adapting Farming](../idea.md). The [spec](spec.md) has the exact values. v0.2 is released, and every check below passed.

## Setup

1. Copy `Mods/BinaryNest_Farming` into the game's `Mods` folder.
2. Start a new game and check the `F1` console for XML errors.
3. Use the creative menu (`U`, needs debug or creative mode) to spawn the items, or `giveself plantedCarrot1` in the console.
4. Work through the acceptance checklist below.

## Quick fruit tree test

Growing a tree from a sapling takes a while, so to test regrowth directly:

1. `giveself plantedAppleTree3HarvestPlayer` and place it on grass or dirt.
2. Hit it until its health runs out. You should get only apples (no sapling or grown tree), and it should turn into the young tree (`plantedAppleTree2`) instead of disappearing.
3. Wait for it to grow back into a fruiting tree (about one potato growth time), then harvest again.
4. Repeat with `plantedCoconutTree3HarvestPlayer` and `plantedCocoaTree3HarvestPlayer`, and check a wild tree (`plantedAppleTree3Harvest`) turns into a plain small oak after one harvest.

## Acceptance checklist

- [x] Find or buy Tomato Seeds, plant them in a farm plot and in soil, and see all three growth stages.
- [x] Harvest Tomatoes with the Living Off the Land bonus, and craft seeds after the unlock.
- [x] Plant an Apple, Coconut and Cocoa Sapling, and watch each reach the fruiting stage.
- [x] Harvest a fruiting tree, get fruit, and see it go back to the young stage and fruit again.
- [x] Chopping a young tree gives wood and sometimes the sapling back.
- [x] A wild fruiting tree gives fruit once, then becomes a plain vanilla tree.
- [x] Saplings can be planted in soil. They can also go in farm plots in v0.2, as expected.
- [x] Wild apple trees and forage plants spawn in the forest, and wild coconut and cocoa trees in the desert.
- [x] Wild carrots no longer spawn in a new forest world. Carrot Seeds still turn up in loot and Trader Rekt's stock.
- [x] Sunflower, flax and sesame drop seeds, have no seed or planting recipe, and can't be eaten.
- [x] No XML errors with and without Expanded Cooking installed.

