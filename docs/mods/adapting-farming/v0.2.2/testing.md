# Adapting Farming v0.2.2: Testing

How to test v0.2.2 of [Adapting Farming](../idea.md). The [spec](spec.md) has the details. The XML has been checked to parse. v0.2.2 is released, but the checks below haven't been done yet.

## Setup

1. Close the game and run `tools/deploy-mods.ps1`, with [Typed Storage Boxes](../../typed-storage/v0.1/testing.md) deployed too.
2. Start a game and check the `F1` console for XML errors.

## Tests

1. Run `ts item` with each of `resourceSunflowerSeeds`, `resourceFlaxSeeds`, `resourceSesameSeeds` and `resourceCocoaBeans`. **Expected:** `ingredients (Property)`.
2. Run `ts item foodCropCarrot` and `ts item plantedCarrot1`. **Expected:** `ingredients (Rule)`.
3. Put the four items in a box with the Ingredients type. **Expected:** no highlights.
4. Remove Typed Storage Boxes and start the game again. **Expected:** no XML errors, and the four items still work as before.

## Acceptance checklist

- [ ] No XML errors, with and without Typed Storage Boxes and Expanded Cooking
- [ ] The four items are Ingredients in Typed Storage Boxes
- [ ] Nothing else about the items changed
