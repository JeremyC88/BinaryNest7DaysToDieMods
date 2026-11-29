# Expanded Cooking v0.2 Meal Plan

Expanded Cooking v0.2 adds grilled cheese, cheeseburgers, and tomato-and-cheese pizza. It uses wheat from [Adapting Farming](adapting-farming.md) v0.1 and needs tomatoes from Adapting Farming v0.2 to ship all three meals. Coconut cheesemaking follows once coconut trees are harvestable.

## Meal recipes

Use the vanilla campfire for the first implementation. Quantities are starting values for playtesting.

| Makes one | Ingredients | Campfire tool |
| --- | --- | --- |
| Grilled Cheese | 1 Bread, 1 Cheese | Cooking Grill |
| Cheeseburger | 1 Bread, 1 Raw Meat, 1 Cheese | Cooking Grill |
| Tomato-and-Cheese Pizza | 1 Wheat Flour, 1 Boiled Water, 1 Tomato, 1 Cheese | Cooking Pot |

Bread serves as both sandwich bread and the burger bun. The pizza recipe handles dough and topping in one step. Bread and pizza can move to the oven when it is available.

## Ingredients and sources

| Ingredient | Source or recipe |
| --- | --- |
| Wheat | Existing Adapting Farming crop (`resourceCropWheat`). |
| Tomato | [Adapting Farming v0.2](adapting-farming.md#v02-tomatoes) adds Tomato Seeds through loot and Trader Rekt, plus a growable crop that supplies pizza. |
| Boiled Water | Reuse vanilla `drinkJarBoiledWater`. |
| Raw Meat | Reuse vanilla `foodRawMeat` from animal harvests. The cheeseburger recipe cooks it directly. |
| Wheat Flour | Basic crafting yields 1 Flour from 2 Wheat. Move milling to the grain mill when it is available. |
| Bread | Cooking Pot yields 2 Bread from 1 Wheat Flour and 1 Boiled Water. |
| Carton of Milk | Available only from kitchen food loot and trader stock in v0.2. |
| Cheese | Cooking Pot yields 1 Cheese from 1 Carton of Milk. The dairy recipe is available without a book. |

Milk supply affects all three meals. Tune kitchen loot and trader stock during playtesting so players have two practical ways to get it.

## Coconut cheesemaking follow-up

Once coconut trees are harvestable, add **Coconut → Coconut Milk → Cheese**. Start with one coconut per unit of milk and one unit of milk per cheese. Use basic crafting for extraction until the press is available, and the Cooking Pot for cheesemaking.

Add a **Coconut Cheesemaking** recipe book to kitchen loot and trader stock. Reading it unlocks the Coconut Milk → Cheese recipe. Players can make Coconut Milk before finding the book. Both routes yield the same Cheese item, so it works in all three meals. Ship the book and both coconut recipes together once the farming dependency is available.

## Implementation and acceptance

1. Add the items, recipes, localization, icons, milk loot, and trader stock to the Expanded Cooking modlet. Document the Adapting Farming dependency and load Cooking after Farming.
2. Test both bread meals against the existing wheat crop while tomatoes are in development. Test pizza with harvested tomatoes before releasing the full meal set.
3. Compare the meals with vanilla foods and adjust food values and ingredient quantities after playtesting.

- [ ] Loot and buy milk, then craft dairy cheese without reading a book.
- [ ] Turn harvested wheat into flour and bread, then make grilled cheese.
- [ ] Craft a cheeseburger at the Cooking Grill using Bread, vanilla Raw Meat, and Cheese.
- [ ] Make pizza from harvested tomato, flour, boiled water, and cheese.
- [ ] Eat all three meals, verify that they apply their listed food values, and check the game log for XML errors and missing item references.
- [ ] In the coconut follow-up, craft Coconut Milk before finding the book, verify that reading it unlocks coconut cheesemaking, and use the resulting cheese in all three meals. Verify that dairy cheesemaking is still available.
