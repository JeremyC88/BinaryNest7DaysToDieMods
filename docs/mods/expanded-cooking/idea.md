# Expanded Cooking: Idea

**Status:** v0.2 testing, v0.2.1 spec ready. See the [roadmap](roadmap.md) for what each version adds.

**Requires:** [Adapting Farming](../adapting-farming/idea.md)

This page describes what the mod is for and what it adds. It changes as the mod grows. Exact values are in each version's spec, such as the [v0.2 spec](v0.2/spec.md).

## Summary

An add-on to Adapting Farming that turns the new crops into food. It adds new recipes and new cooking stations, such as an oven, so farming leads into a proper cooking system instead of everything being made at the campfire.

## Goals

- Give every new crop a use, so farming feels worth doing.
- Make food progress over time: simple campfire meals early, better meals from advanced stations later.
- Make better food worth the effort, with longer-lasting or stronger buffs.
- Keep it a separate modlet, so players can use the farming mod without the cooking changes.

## Why a separate mod

- Adapting Farming stays focused on growing things, and stays smaller and easier to keep compatible.
- Players who use a different food or cooking mod can still use the farming mod.
- Cooking can be built and balanced at its own pace once the crops exist.

## Dependency on Adapting Farming

There's no strict "requires" setting in a modlet, so the dependency is handled through load order and documentation:

- **Load order:** mods load alphabetically by folder name, and cooking needs to load after farming because it uses the farming items. Naming it `BinaryNest_Farming_Cooking` makes it sort straight after `BinaryNest_Farming`. A name like `BinaryNest_Cooking` would load first and break.
- **Documentation:** the mod's README and `ModInfo.xml` description should say it needs Adapting Farming.
- **Failure mode:** if farming is missing, recipes that use its items will cause XML errors or simply not show up. This should be tested so the result is known.

## Cooking stations

**Decided in v0.2:** a few grouped stations, each upgraded with tool add-ons, rather than one block per job. Vanilla already does this with the cooking pot and grill in the campfire. The [v0.2 spec](v0.2/spec.md#stations) has the details.

| Station | Used for | Tool add-ons |
| --- | --- | --- |
| **Campfire** (vanilla) | Boiling, frying, grilling | Vanilla Cooking Pot, Cooking Grill |
| **Food Preparation Station** | Mixing, assembling, grinding, pressing, fermenting | Mortar and Pestle, Pasta Maker, Fruit Press, Fermenting Crock |
| **Oven** | Bread, pies, cakes, pizza, bakes | Baking Tray, Pizza Stone |

Later jobs become new add-ons where they fit, before anyone considers a new station: for example a smoking rack or brewing kit. A smoker or still only becomes its own block if it really needs a different fuel or input setup.

## Recipe ideas

Grouped by the farming crop they use.

| Crop | Recipes |
| --- | --- |
| **Wheat** | Flour → bread, pastry dough, pie crust, pasta. Beer. |
| **Carrot** | Carrot soup, roast vegetables, carrot cake |
| **Apple** | Apple pie, cider, apple juice, baked apples |
| **Coconut** | Coconut water (hydration), coconut milk, coconut curry |
| **Cocoa** | Chocolate bar, hot chocolate (warmth buff?), chocolate cake |
| **Vanilla crops** | Combined with new items: potato and carrot stew, corn bread, blueberry pie |

Ideas for meal tiers:

- **Tier 1, snacks** (campfire): small food and water gain, short buffs.
- **Tier 2, meals** (oven or smoker): bigger food gain, a single buff such as stamina regen, warmth or carry weight.
- **Tier 3, feasts** (oven plus several ingredients): large food gain and several long-lasting buffs. Rare ingredients from trees.

## Open questions

- Should vanilla food recipes move to the new stations (for example, bread needs an oven), or should vanilla stay as it is with only additions?
- Do stations need fuel like the campfire, or something else (electricity for a late-game oven)?
- How strong should food buffs be compared to vanilla, and should they stack?
- Should food spoil? It would make the smoker and other preserving methods more useful, but it's a big change and probably needs C# code.
- Should drinks with alcohol have downsides (blurred vision, less accuracy)?
