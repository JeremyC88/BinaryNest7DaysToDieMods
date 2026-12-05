# Adapting Farming v0.1: Testing

How to test v0.1 of [Adapting Farming](../idea.md). The [spec](spec.md) has the exact values. v0.1 is released, and every check below passed.

## Setup

1. Copy `Mods/BinaryNest_Farming` into the game's `Mods` folder.
2. Start a new game and check the `F1` console for XML errors.
3. Use the creative menu (`U`, needs debug or creative mode) to spawn the items, or `giveself plantedCarrot1` in the console.
4. Work through the acceptance checklist below.

## Acceptance checklist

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

