# Expanded Cooking v0.2: Testing

How to test v0.2 of [Expanded Cooking](../idea.md). The [spec](spec.md) has the exact values.

## Setup

1. Copy both `Mods/BinaryNest_Farming` and `Mods/BinaryNest_Farming_Cooking` into the game's `Mods` folder.
2. Start a game and check the `F1` console for errors.
3. Quick setup from the console: `giveself foodPrepStation`, `giveself cookingOven`, then the tools and ingredients you need (for example `giveself resourceCropWheat 20`).
   Place both stations, then insert and remove each tool to check its in-world model and slot.
4. Expanded Cooking and Workstations skill unlocks: raise the skills with the creative menu or the `debugmenu` progression tools, or read Home Cooking Weekly and Forge Ahead magazines.
5. Work through the acceptance checklist below.

## Acceptance checklist

- [ ] Build a Food Prep Station and make Dough, Mayonnaise and a sandwich with no tools in it.
- [ ] Recipes that need a tool are hidden or locked until that tool is in the station: Mortar and Pestle → Flour, Pasta Maker → Pasta, Fruit Press → Oil and juices, Fermenting Crock → Vinegar and Cheese.
- [ ] Build an Oven, fuel it, and bake Bread with the Baking Tray and a Margherita Pizza with the Pizza Stone.
- [ ] Go from harvested wheat to Bread: Wheat → Flour → Dough → Bread.
- [ ] Make Pasta both ways (with water and with egg).
- [ ] Press Coconut Oil before finding the book, and check that Coconut Oil → Milk is locked.
- [ ] Read the recipe book and check that Coconut Oil → Milk unlocks.
- [ ] Looted Milk, bought Milk and coconut Milk all work in Cheese and the dairy meals.
- [ ] Find Baked Beans in loot and at traders, and make Beans on Toast.
- [ ] Make Chicken Meat from a coop chicken and use it in a sandwich and a pizza.
- [ ] Make and eat every food and drink, and check the values are applied.
- [ ] Each Home Cooking Weekly raises both Food and Expanded Cooking. Each food stays locked until its Expanded Cooking level, and each station and tool until its Forge Ahead level (spot-check Expanded Cooking 4, 12, 26 and 51, and Forge Ahead 6, 12 and 40).
- [ ] Before Forge Ahead level 40, the Pasta Maker and Fruit Press can be found in kitchen loot and bought from traders, but not crafted.
- [ ] No XML errors or missing item references in the log, with Adapting Farming v0.2 installed.

