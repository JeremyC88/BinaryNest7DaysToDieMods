# Expanded Cooking v0.2.2: Spec

Exact requirements for v0.2.2 of [Expanded Cooking](../idea.md), a small compatibility patch on [v0.2.1](../v0.2.1/spec.md). The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

**Status:** built, not yet tested in game.

**Goal:** sort the mod's cooking ingredients into the right type for [Typed Storage Boxes](../../typed-storage/idea.md). Anything not listed here stays as it is in v0.2.1. It still needs Adapting Farming 0.2 or later, and doesn't need [Adapting Farming v0.2.2](../../adapting-farming/v0.2.2/spec.md).

## 1. Storage types

Typed Storage Boxes sorts every item starting `food` into **Food**. That's right for the meals and drinks, but the in-between ingredients belong in **Ingredients**. Each gets the `StorageType` property from the [Typed Storage spec](../../typed-storage/v0.1/spec.md#for-other-mods):

```xml
<property name="StorageType" value="ingredients"/>
```

| Item | Internal name | Typed Storage type |
| --- | --- | --- |
| Wheat Flour | `foodWheatFlour` | Ingredients |
| Dough | `foodDough` | Ingredients |
| Pastry | `foodPastry` | Ingredients |
| Pasta | `foodPasta` | Ingredients |
| Tomato Sauce | `foodTomatoSauce` | Ingredients |
| Vinegar | `foodVinegar` | Ingredients |
| Mayonnaise | `foodMayonnaise` | Ingredients |
| Coconut Oil | `foodCoconutOil` | Ingredients |
| Milk | `foodMilk` | Ingredients |
| Cheese | `foodCheese` | Ingredients |

Milk and Cheese can be eaten too, but they go with the ingredients only, so they're flagged in a Food box.

Every other item already sorts correctly by name: meals, juices and smoothies go to Food, the station tools to Tools, the recipe book to Books (through the vanilla `books` tag it inherits), and the two stations to Construction, like the vanilla workstations.

- **No dependency:** Expanded Cooking doesn't need Typed Storage Boxes. Without it, the game keeps the property and ignores it.
- **Nothing else changes:** no recipes, values, unlocks or descriptions.

## 2. Files touched

| File | Changes |
| --- | --- |
| `ModInfo.xml` | Version `0.2.2` |
| `Config/items.xml` | The property on the ten items |
| `tools/gen-cooking-items.ps1` | Writes the property: on every ingredient, and on foods with a `StorageType` in the table (Milk and Cheese) |
| `README.md` in the mod folder | Version and what's new |

No new models, icons or C#.

## Note: the generator is out of date

`Config/items.xml` was hand-edited after it was last generated: Trail Mix's health and water effects, and the Fruit Press's and Fermenting Crock's `EconomicValue` (trader prices), differ from what `gen-cooking-items.ps1` writes. So for this version the ten lines were added to `items.xml` by hand, and the generator was changed to match. **Don't run the generator** until it has been brought up to date with those edits, or it will undo them.
