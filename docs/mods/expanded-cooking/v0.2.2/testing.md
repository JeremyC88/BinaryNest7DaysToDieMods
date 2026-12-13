# Expanded Cooking v0.2.2: Testing

How to test v0.2.2 of [Expanded Cooking](../idea.md). The [spec](spec.md) has the details. The XML has been checked to parse, the only change to `items.xml` is the ten new lines, and the generator writes exactly that file. v0.2.2 is released, but the checks below haven't been done yet.

## Setup

1. Close the game and run `tools/deploy-mods.ps1`, with Adapting Farming and [Typed Storage Boxes](../../typed-storage/v0.1/testing.md) deployed too.
2. Start a game and check the `F1` console for XML errors.

## Tests

1. Run `ts item` with each of `foodWheatFlour`, `foodDough`, `foodPastry`, `foodPasta`, `foodTomatoSauce`, `foodVinegar`, `foodMayonnaise`, `foodCoconutOil`, `foodMilk` and `foodCheese`. **Expected:** `ingredients (Property)`.
2. Run `ts item foodMeatBurger`, `ts item toolPizzaStone` and `ts item cookPlantBasedDairyBook`. **Expected:** `food (Rule)`, `tools (Rule)` and `books (Rule)`.
3. Put Milk and Cheese in a box with the Food type. **Expected:** both highlighted. In an Ingredients box, neither is.
4. Eat Cheese and drink Milk. **Expected:** the same effects as v0.2.1.
5. Remove Typed Storage Boxes and start the game again. **Expected:** no XML errors.

## Acceptance checklist

- [ ] No XML errors, with and without Typed Storage Boxes
- [ ] The ten items are Ingredients in Typed Storage Boxes, and the rest sort as the spec says
- [ ] Nothing else about the items changed
