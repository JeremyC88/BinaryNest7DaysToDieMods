# Expanded Cooking v0.2 Spec

Expanded Cooking v0.2 turns the [Adapting Farming](adapting-farming.md) crops into a full set of ingredients, meals and drinks. It adds **two new stations, each upgraded with tool add-ons**, rather than one station per job. It needs Adapting Farming v0.1 (carrot, wheat) and v0.2 (tomato, apple, coconut, forest forage).

All quantities are starting values for playtesting.

**Status:** in progress. The XML, custom models and matching inventory icons are in [`Mods/BinaryNest_Farming_Cooking`](../../Mods/BinaryNest_Farming_Cooking/README.md). The asset bundle passed Unity validation and a local dedicated server boot. Client playtesting is pending.

## Stations

**Principle:** keep the number of blocks small. Each station has a broad job, and tool add-ons in its tool slots unlock specific kinds of processing, the same way the vanilla campfire uses the Cooking Pot, Grill and Beaker. Players build one station and grow it over time, instead of filling the base with single-purpose blocks.

| Station | Job | Fuel | Tool add-ons | Works without tools? |
| --- | --- | --- | --- | --- |
| **Campfire** (vanilla, unchanged) | Hot cooking on the hob: boiling, frying, grilling | Yes | Vanilla Cooking Pot, Cooking Grill | No, same as vanilla |
| **Food Preparation Station** (new) | Cold prep and processing: mixing, assembling, grinding, pressing, fermenting | No | Mortar and Pestle, Pasta Maker, Fruit Press, Fermenting Crock | Yes: mixing and assembly |
| **Oven** (new) | Baking | Yes (wood or coal, like the campfire) | Baking Tray, Pizza Stone | No |

The campfire stays as it is, so this mod doesn't touch any vanilla window or recipe. Recipes that need a hob (sauces, stovetop pasta, burgers) reuse the vanilla Cooking Pot and Grill.

### Food Preparation Station

A kitchen counter workstation. It's cheap and early, so wheat → flour → dough is possible soon after the first wheat harvest.

| Tool add-on | Unlocks | Suggested recipe (Workbench) |
| --- | --- | --- |
| *(none)* | Dough, pastry, mayonnaise, milk, sandwiches, trail mix, coconut water and smoothie | |
| Mortar and Pestle | Wheat Flour | 6 Small Stones, 2 Wood |
| Pasta Maker | Pasta | 5 Forged Iron, 2 Mechanical Parts, 1 Spring |
| Fruit Press | Coconut Oil, juices | 10 Wood, 4 Forged Iron, 2 Mechanical Parts |
| Fermenting Crock | Vinegar, Cheese | 10 Clay Lumps, 2 Cloth |

- Station recipe: 25 Wood, 4 Forged Iron, 10 Nails, crafted in the backpack, unlocked at Forge Ahead level 6 (see [Unlocks](#unlocks)).
- Four tool slots. Vanilla tool windows have three, so this needs its own XUi window (`windowToolsFoodPrep`, a copy of `windowToolsCampfire` with `cols="4"` and a wider frame) and a `workstation_foodPrep` window group. Both are plain XML, no C#.
- Model: a salvaged kitchen cabinet with a laminate worktop, mismatched drawers and open shelving.

### Oven

A wood- or coal-fired oven for everything baked.

| Tool add-on | Unlocks | Suggested recipe |
| --- | --- | --- |
| Baking Tray | Bread, pies, cakes, pastry bakes, pasta bakes, tuna melt | 4 Forged Iron (Workbench) |
| Pizza Stone | Pizzas and calzone | 8 Clay Lumps, 2 Crushed Sand (Forge) |

- Station recipe: 20 Cobblestones, 10 Forged Iron, 4 Mechanical Parts, crafted at the Workbench, unlocked at Forge Ahead level 12. It comes early because every sandwich and burger needs Bread, and Bread is baked.
- Uses the vanilla fuel module, so it burns wood and coal like the campfire.
- Model: a retro stove converted to wood firing, with a reinforced door, ash drawer and salvaged flue.
- No battery or electric version in v0.2. A workstation can't run off power without C#, and a recipe can only need one tool, so a battery add-on couldn't sit alongside the Baking Tray. An electric oven is a possible later C# feature.

### Getting the tool add-ons

Cheap, basic tools are craftable as soon as their recipes unlock. The two mechanical tools are **found or bought first**, and only become craftable later, so getting them feels like progress.

| Tool | How players get it |
| --- | --- |
| Mortar and Pestle | Craftable from Forge Ahead level 10. Also in kitchen loot. |
| Baking Tray | Craftable from Forge Ahead level 12. Also in kitchen loot. |
| Fermenting Crock | Craftable from Forge Ahead level 16. Also in kitchen loot. |
| Pizza Stone | Craftable from Forge Ahead level 20. Also in kitchen loot. |
| Pasta Maker | Kitchen loot and trader stock only, until it becomes craftable at Forge Ahead level 40. |
| Fruit Press | Kitchen loot and trader stock only, until it becomes craftable at Forge Ahead level 40. |

All six tools go in the same kitchen loot and trader groups as the vanilla Cooking Pot. The Pasta Maker and Fruit Press should be a bit more common there than the others, since loot is the only early way to get them.

## Ingredients

Processed ingredients are crafted from crops, vanilla items, or other ingredients on this list. Water always means vanilla Boiled Water (`drinkJarBoiledWater`).

| Makes | Ingredients | Station | Tool |
| --- | --- | --- | --- |
| 1 Wheat Flour | 2 Wheat | Food Prep | Mortar and Pestle |
| 2 Dough | 2 Wheat Flour, 1 Boiled Water | Food Prep | |
| 2 Pastry | 2 Wheat Flour, 1 Animal Fat, 1 Boiled Water | Food Prep | |
| 1 Bread | 1 Dough | Oven | Baking Tray |
| 2 Pasta | 2 Wheat Flour, 1 Boiled Water | Food Prep | Pasta Maker |
| 2 Pasta (egg pasta) | 2 Wheat Flour, 1 Egg | Food Prep | Pasta Maker |
| 1 Tomato Sauce | 3 Tomato, 1 Boiled Water | Campfire | Cooking Pot |
| 1 Vinegar | 3 Apple, 1 Boiled Water | Food Prep | Fermenting Crock |
| 2 Mayonnaise | 2 Egg, 1 Vinegar | Food Prep | |
| 4 Chicken Meat | 1 Domesticated Chicken | Campfire | Cooking Grill |
| 1 Coconut Oil | 2 Coconut | Food Prep | Fruit Press |
| 2 Milk | 1 Coconut Oil, 2 Boiled Water | Food Prep | **Needs the recipe book (see [Coconut milk](#coconut-milk-recipe-book))** |
| 1 Cheese | 2 Milk | Food Prep | Fermenting Crock |

- Both pasta recipes make the same Pasta item. 7 Days to Die allows two recipes for one item.
- Pastry uses vanilla Animal Fat (`resourceAnimalFat`) from hunting, like a lard shortcrust, so sausage rolls, pasties and apple pie don't depend on the milk supply.
- Chicken Meat is cooked, so it can go straight into cold sandwiches. The Domesticated Chicken comes from the vanilla chicken coop.
- Vinegar and Cheese have long craft times (about 3 and 2 in-game hours), since they ferment.

### Bought and looted only

| Item | Source |
| --- | --- |
| Baked Beans (tin) | Kitchen and food loot, trader stock. No recipe. `Extends` vanilla Can of Peas for food values. |
| Milk | Kitchen and fridge loot and trader stock, so dairy recipes work before the recipe book is found. |
| Tuna (tin) | Vanilla `foodCanTuna` |

### Coconut milk recipe book

The Coconut Oil → Milk recipe is locked behind a **recipe book**, "Plant-Based Dairy" (working name). It isn't tied to a skill, so it can turn up at any point.

- Players can always press Coconut Oil, and can always loot or buy Milk. Reading the book adds a renewable, farmed source of Milk, which makes Cheese and the dairy meals sustainable.
- The book is a single-unlock schematic, like vanilla recipe schematics. It's found in kitchen and book loot, and sold by traders at a mid-game trader stage.
- Milk is the same item whether it's looted, bought or made from coconut, so it works in every recipe.

### Sweetener

There's no sugar in vanilla 7 Days to Die. Recipes that need sugar use vanilla **Honey** (`foodHoney`), which players already get from harvesting trees, beehives, loot and traders. It's a believable post-apocalyptic sweetener and adds no new item. A crafted sweetener (sugar beet or sugar cane) can come later with more farm plot crops.

## Food

| Makes | Ingredients | Station | Tool |
| --- | --- | --- | --- |
| **Snacks** | | | |
| 1 Trail Mix | 1 Pumpkin Seeds, 2 Sunflower Seeds, 2 Flax Seeds, 2 Sesame Seeds | Food Prep | |
| **Burgers and sandwiches** | | | |
| 1 Meat Burger | 1 Bread, 3 Raw Meat, 1 Tomato, 1 Cheese | Campfire | Cooking Grill |
| 1 Veggie Burger | 1 Bread, 2 Mushrooms, 1 Tomato, 1 Cheese | Campfire | Cooking Grill |
| 1 Meatball Sub | 1 Bread, 3 Raw Meat, 1 Tomato Sauce, 1 Cheese | Campfire | Cooking Pot |
| 1 Egg Mayo Sandwich | 1 Bread, 2 Boiled Egg, 1 Mayonnaise | Food Prep | |
| 1 Chicken Mayo Sandwich | 1 Bread, 1 Chicken Meat, 1 Mayonnaise | Food Prep | |
| 1 Tuna Melt | 1 Bread, 1 Can of Tuna, 1 Cheese | Oven | Baking Tray |
| 1 Beans on Toast | 1 Bread, 1 Baked Beans | Campfire | Cooking Grill |
| **Pizza** | | | |
| 1 Margherita Pizza | 1 Dough, 1 Cheese, 1 Tomato Sauce | Oven | Pizza Stone |
| 1 Meat Feast Pizza | 1 Dough, 1 Cheese, 1 Tomato Sauce, 2 Raw Meat, 1 Chicken Meat | Oven | Pizza Stone |
| 1 Veggie Pizza | 1 Dough, 1 Cheese, 1 Tomato Sauce, 2 Mushrooms, 1 Pumpkin | Oven | Pizza Stone |
| 1 Calzone | 1 Dough, 1 Cheese, 1 Tomato Sauce, 3 Raw Meat | Oven | Pizza Stone |
| **Pasta** | | | |
| 1 Tuna Pasta Bake | 1 Pasta, 1 Can of Tuna, 1 Milk, 1 Wheat Flour | Oven | Baking Tray |
| 1 Chicken and Mushroom Pasta | 1 Pasta, 1 Chicken Meat, 2 Mushrooms, 1 Milk | Campfire | Cooking Pot |
| 1 Mac and Cheese | 1 Pasta, 1 Cheese, 1 Milk, 1 Wheat Flour | Campfire | Cooking Pot |
| 1 Lasagne | 2 Pasta, 1 Tomato Sauce, 1 Tomato, 1 Milk, 1 Cheese, 3 Raw Meat | Oven | Baking Tray |
| 1 Pumpkin Ravioli | 1 Pasta, 1 Pumpkin, 1 Cheese, 1 Milk | Campfire | Cooking Pot |
| **Pastry** | | | |
| 2 Sausage Rolls | 2 Raw Meat, 1 Pastry | Oven | Baking Tray |
| 1 Pasty | 2 Raw Meat, 1 Carrot, 1 Potato, 1 Pastry | Oven | Baking Tray |
| **Desserts** | | | |
| 1 Apple Pie | 1 Pastry, 3 Apple | Oven | Baking Tray |
| 1 Apple Crumble | 1 Wheat Flour, 1 Egg, 1 Milk, 3 Apple | Oven | Baking Tray |
| 1 Carrot Cake | 1 Wheat Flour, 1 Egg, 1 Milk, 2 Carrot, 1 Honey | Oven | Baking Tray |
| 3 Coconut Macaroons | 1 Coconut, 1 Wheat Flour, 1 Egg, 1 Milk, 1 Honey | Oven | Baking Tray |

Notes on the choices:

- **Pumpkin Seeds** in Trail Mix are the vanilla pumpkin seed item (`plantedPumpkin1`). Sunflower, flax and sesame seeds are forest forage from Adapting Farming v0.2.
- **Egg Mayo** uses vanilla Boiled Egg (`foodEggBoiled`) rather than raw eggs, since it's a cold recipe.
- **Tuna Melt** adds Cheese, which the original list didn't have, because a melt needs it. Drop it if the simpler recipe is preferred.
- **Veggie Pizza** keeps Pumpkin as its second vegetable.
- **Calzone** uses 3 Raw Meat against the Meat Feast's 2 Raw Meat and 1 Chicken, so the two pizzas need different inputs.
- **Sugar** is replaced with Honey in Carrot Cake and Coconut Macaroons (see [Sweetener](#sweetener)).
- Raw Meat is always cooked by the recipe it's in, which is why every Raw Meat recipe is at the campfire or the oven.

## Drinks

| Makes | Ingredients | Station | Tool |
| --- | --- | --- | --- |
| 1 Apple Juice | 2 Apple, 1 Boiled Water | Food Prep | Fruit Press |
| 1 Carrot Juice | 2 Carrot, 1 Boiled Water | Food Prep | Fruit Press |
| 1 Tomato Juice | 2 Tomato, 1 Boiled Water | Food Prep | Fruit Press |
| 1 Coconut Water | 1 Coconut | Food Prep | |
| 1 Coconut Smoothie | 1 Coconut, 1 Milk, 1 Snowball | Food Prep | |

Coconut Water needs no jar, because it's drunk from the shell. Snowball is vanilla `resourceSnowBall`.

## Meal tiers

Food and water values are tuned in playtesting, but each meal starts in one of these tiers, measured against vanilla food:

| Tier | Meals | Starting point |
| --- | --- | --- |
| Snack | Trail Mix, juices, Coconut Water, Beans on Toast | Like vanilla Corn on the Cob or Yucca Juice |
| Meal | Sandwiches, burgers, Meatball Sub, pizzas, pasta dishes, pastries | Like vanilla Bacon and Eggs or Steak and Potato |
| Feast | Lasagne, Meat Feast Pizza, desserts, Coconut Smoothie | Like vanilla Shepherd's Pie or Gumbo, plus a small buff in a later version |

## Unlocks

Vanilla unlocks food recipes through the **Food crafting skill** (`craftingFood`, levels 0–100), which goes up as players read Home Cooking Weekly magazines. The Master Chef perk doesn't unlock recipes: it only speeds up crafting and improves loot. Our foods have their own skill, **Expanded Cooking** (`craftingExpandedCooking`, levels 0â€“51), listed after Food. Each Home Cooking Weekly raises both skills, so there's no new magazine to find. Every food, drink and ingredient here (except Milk) gets an Expanded Cooking level in `progression.xml`. The skill starts at 0, even in existing saves.

The levels follow vanilla's pace. For reference, vanilla unlocks Corn on the Cob at 2, Pumpkin Bread and Blueberry Pie at 11, Steak and Potato at 26, Shepherd's Pie at 70 and Spaghetti at 90.

| Expanded Cooking level | Unlocks |
| --- | --- |
| 4 | Wheat Flour, Dough, Trail Mix, Coconut Water |
| 8 | Bread, Beans on Toast, Coconut Oil, Apple / Carrot / Tomato Juice |
| 12 | Vinegar, Cheese, Mayonnaise, Tomato Sauce, Chicken Meat, Egg Mayo Sandwich, Chicken Mayo Sandwich |
| 18 | Meat Burger, Veggie Burger, Meatball Sub, Tuna Melt, Pastry, Sausage Rolls, Pasty |
| 26 | Pasta (both recipes), Margherita Pizza, Veggie Pizza, Mac and Cheese, Chicken and Mushroom Pasta, Pumpkin Ravioli |
| 35 | Meat Feast Pizza, Calzone, Tuna Pasta Bake, Apple Pie, Coconut Smoothie |
| 51 | Lasagne, Apple Crumble, Carrot Cake, Coconut Macaroons |
| Recipe book | Milk from Coconut Oil |

The stations and their tool add-ons unlock through the **Workstations skill** (`craftingWorkstations`, Forge Ahead magazines), like the vanilla stations and their tools. They share levels with vanilla unlocks, because the skill's page has no room for another row.

| Forge Ahead level | Unlocks |
| --- | --- |
| 6 | Food Preparation Station |
| 10 | Mortar and Pestle |
| 12 | Oven, Baking Tray |
| 16 | Fermenting Crock |
| 20 | Pizza Stone |
| 40 | Pasta Maker and Fruit Press become craftable |

- A recipe can be unlocked before its tool is in hand. For example, Coconut Oil and the juices unlock at Expanded Cooking level 8, but need a looted or bought Fruit Press until Forge Ahead level 40. A recipe can also unlock before its station.
- Every food except Milk is unlocked by Expanded Cooking level 51, the end of the skill, so the full menu is reachable by mid game.

## Implementation

1. **Stations first:** the Food Prep Station and Oven blocks, their tool items, XUi windows and window groups, with placeholder vanilla models. Test that each tool unlocks only its own recipes.
2. **Ingredients:** flour, dough, bread, pasta, sauce, oil, milk, cheese, vinegar, mayo, chicken meat, plus Milk and Baked Beans in loot and trader stock, and the recipe book.
3. **Meals and drinks**, in the order above.
4. **Unlocks:** add the foods to the Expanded Cooking skill, and the stations and tools to the Workstations skill, at the levels in [Unlocks](#unlocks), and set up the tool loot and trader entries in [Getting the tool add-ons](#getting-the-tool-add-ons).
5. Localization and icons for every new item, block and tool.

The modlet is `BinaryNest_Farming_Cooking`, so it loads after `BinaryNest_Farming` (see [the idea page](../ideas/cooking.md#dependency-on-adapting-farming)).

### Implementation notes

- **Station windows:** the game opens the window group `workstation_<blockName>`, so the stations are `foodPrepStation` and `cookingOven`, with groups and tool windows in `Config/XUi_InGame/`. The prep station's tool window is a copy of the campfire's with 4 slots.
- **Master Chef:** prep station and oven recipes leave out the `perkMasterChef` tag. At rank 0, Master Chef makes tagged recipes 4 times slower, and only the vanilla Cooking Pot and Grill make up for it. Campfire recipes keep the vanilla tags.
- **Long crafts:** Vinegar takes 450 seconds (about 3 in-game hours) and Cheese takes 300 seconds (about 2).
- **The recipe book** works like vanilla mod schematics: reading it sets a `foodMilk` cvar, which unlocks the Milk recipe.
- **`items.xml` is generated** by `tools/gen-cooking-items.ps1` from tables of food values, icons and bases.
- **Food values** are first guesses in the [meal tiers](#meal-tiers), for example 40 food and 15 health for a burger, and 60 food, 25 health and 15 stamina for Lasagne. They're in the generator tables.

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

## Decisions

- **No oven battery in v0.2.** Powering a workstation needs C#. An electric oven could come later.
- **Mechanical tools are found first.** The Pasta Maker and Fruit Press are loot and trader only until Forge Ahead level 40. The other tools are craftable as soon as they unlock.
- **Foods unlock with our own Expanded Cooking skill, and stations and tools with the Workstations skill (Forge Ahead).** Home Cooking Weekly raises Expanded Cooking as well as Food. The Food page only had room for one more row, and our own page has room for an icon for every food. The Master Chef perk isn't used.

## Open questions

- Is 2 Coconuts per Coconut Oil and 2 Milk per Cheese about right, given how often Cheese shows up? (Settle in playtesting.)
- Final name for the "Plant-Based Dairy" recipe book.
- **Station windows need an in-game check.** A dedicated server doesn't load the UI, so the boot test couldn't prove the tool windows open correctly.
