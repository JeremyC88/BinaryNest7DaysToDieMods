# Expanded Cooking v0.2.1: Spec

Exact requirements for v0.2.1 of [Expanded Cooking](../idea.md), a patch on [v0.2](../v0.2/spec.md) with one bug fix, four balance changes and one quality of life change. The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

**Status:** testing. Everything is built, and every XML patch applies to the vanilla files. It's released and loads in game, but the test checklist isn't finished.

Anything not listed here stays as it is in v0.2. It still needs Adapting Farming 0.2 or later, and doesn't need [Adapting Farming v0.2.1](../../adapting-farming/v0.2.1/spec.md).

## 1. Station and tool unlocks

**The bug:** the Food Preparation Station unlocks at Forge Ahead level 6, but its icon on the Workstations page comes after the Brooding Lamp, which unlocks at level 14. The unlock works, but the icons are out of order because the mod adds all of its icons to the end of each row.

**The fix:** the station moves to level 14, the Oven moves to the Apiary's level, and each station's tools follow 2 levels apart. Every icon goes in level order.

| Forge Ahead level | Unlocks | v0.2 level | Shares the level with |
| --- | --- | --- | --- |
| 14 | Food Preparation Station | 6 | Brooding Lamp |
| 16 | Mortar and Pestle | 10 | Dew Collector |
| 18 | Fruit Press | 40 | Chicken Run |
| 20 | Fermenting Crock | 16 | Anvil |
| 22 | Pasta Maker | 40 | Nothing (a new level on the page) |
| 30 | Oven | 12 | Apiary |
| 32 | Baking Tray | 12 | Tarp |
| 34 | Pizza Stone | 20 | Cement Mixer |

The Mortar and Pestle comes first because flour is the start of most recipes. The rest follow the order their foods unlock: juices (Expanded Cooking level 4), then Vinegar and Cheese (12), then Pasta (26).

### Workstations page

Vanilla uses all five rows, so the icons stay in the vanilla rows:

| Row | Order of icons (ours in bold) |
| --- | --- |
| Tier 1 | Forge, Chicken Coop, Bellows, Workbench, Lock Picks, Brooding Lamp, **Food Preparation Station** |
| Tier 2 | Dew Collector, **Mortar and Pestle**, Chicken Run, **Fruit Press**, Anvil, **Fermenting Crock**, **Pasta Maker**, Nesting Box, Gatherer |
| Tier 3 | Apiary, **Oven**, Tarp, **Baking Tray**, Cement Mixer, **Pizza Stone** |

- Use `insertAfter` on the vanilla `unlock_entry` instead of `append`, so the icons land in order.
- Vanilla's Tier 2 row has no level 22. Add it between 20 and 24 in the row's `unlock_level`, `icon` and `name_key` lists, with the label "Tier 2: Pasta Maker". The Nesting Box then moves from `unlock_tier` 4 to 5 and the Gatherer from 5 to 6. Their levels don't change.
- The `passive_effect` levels and the page must match, as in v0.2.
- The longest row has 9 icons, and the page fits 14.

### What this changes for players

- **The Pasta Maker and Fruit Press are no longer "find it first" tools.** They were craftable only from level 40 in v0.2. All six tools can still be found in kitchen loot and bought from traders, with the same chances, so a lucky find still gets a player ahead.
- **Baked food now waits for the Oven at level 30.** Bread unlocks at Expanded Cooking level 8, but it's baked. Everything made with Bread waits too: both burgers, the Meatball Sub, Beans on Toast, both sandwiches and the Tuna Melt. See [Open questions](#open-questions).
- **Existing saves:** stations and tools already built keep working. A player between the old and new levels can't craft another until they reach the new one.

### Expanded Cooking levels

Some early foods swap places, so the skill starts with simple snacks and drinks, and baking comes after. Levels 12 and up are the same as v0.2, apart from Chicken Meat leaving level 12.

| Expanded Cooking level | Unlocks | Change from v0.2 |
| --- | --- | --- |
| 4 | Trail Mix, Coconut Water, Apple / Carrot / Tomato Juice | Juices down from 8 |
| 8 | Wheat Flour, Dough, Bread, Beans on Toast, Chicken Meat, Coconut Oil | Flour and Dough up from 4, Chicken Meat down from 12 |

- The first two labels on the skill's page become "Tier 1: Trail Mix & Juices" and "Tier 1: Bread & Chicken".
- The juices still need the Food Preparation Station (Forge Ahead 14) and a Fruit Press (18, or found earlier).

## 2. Trail Mix by hand

Trail Mix no longer needs the Food Preparation Station. Its recipe loses `craft_area`, so it's crafted from the backpack. Its Expanded Cooking level (4), ingredients, yield and craft time stay the same. It no longer shows in the station's own recipe list.

## 3. Required station in descriptions

Every craftable food, drink and cooking ingredient says where it's made, on its own line at the end of its description:

> Tomato sauce and cheese on a stone-baked base.
>
> Required Station: Oven

| Item | Line |
| --- | --- |
| Made at a station | `Required Station: ` and the station's in-game name: Campfire, Food Preparation Station, Oven or Chemistry Station |
| Crafted by hand (Trail Mix, Cornmeal, Yucca Juice Smoothie and the four biome smoothies) | `Required Station: None` |
| No recipe (raw crops, tins, Honey, Eggs, Mega Crush) | No line |

- **Ours:** every item in this mod with a food, drink or ingredient recipe, including everything made at the Food Preparation Station, such as Wheat Flour, Dough and Vinegar.
- **Vanilla:** 41 campfire foods and drinks, Beer at the Chemistry Station, and the hand-crafted ones above.
- **Left out:** Raw Meat, whose only recipe is unpacking a bundle, the Raw Meat Bundle and the Empty Water Jar.
- Milk says Food Preparation Station and keeps its line about the recipe book.
- The line names the station only. The crafting menu already shows the tool.

**How it works:** the game can't add to a description, only replace it. A new script, `tools/gen-cooking-descriptions.ps1`, reads the vanilla and mod recipes, and writes the full descriptions into the mod's `Localization.csv`. Working from the recipes keeps the station right if one changes. Run it again after a game update, or a changed vanilla description would be replaced with the old text.

**Languages:** only the English text is replaced. The game patches each language separately, so other languages keep their vanilla descriptions without the new line.

## 4. Plant-Based Dairy book

The recipe book becomes a rare mission reward and nothing else.

| Source | v0.2 | v0.2.1 |
| --- | --- | --- |
| Loot (`schematicsModsAndGeneralT1`) | Yes | Removed |
| Traders (`cookingPotsQ1`) | Yes | Removed |
| Tier 3, 4 and 5 trader missions | No | Rare |

**Chance:** the same as the Shamway Secret Recipe, which is 2.6% of each schematic reward roll (a weight of .05 out of 1.93). That puts it among the reward choices on roughly **3% to 4% of tier 3 to 5 missions**. Vanilla's Shamway recipe can also be found in Shamway safes, but this book can't.

**How it works:** vanilla's `groupQuestSchematics` reward is used by every tier, and tier 2 and 6 missions share some of its reward levels with tiers 3 to 5. Adding the book there would leak it into them. Instead:

1. Add a loot group `groupQuestSchematicsDairy`: `groupQuestSchematics` at weight .974 and the book at .026.
2. In `quests.xml`, swap `groupQuestSchematics` for it in the reward rows of the tier 3, 4 and 5 fetch, clear, infested clear, restore power, fetch and clear, and buried supplies missions. Four different reward lists need swapping, 71 rows in all.

- `schematicsModsAndGeneralT1` also feeds challenge rewards and lower tier missions, so removing the book from it closes those routes too.
- Looted and bought **Milk** stays, so dairy recipes never depend on the book.
- The book's description and the mod README should say it's a mission reward.
- **Existing saves:** books already found or read still work. Missions already offered keep their rewards.

## 5. Files touched

| File | Changes |
| --- | --- |
| `ModInfo.xml` | Version `0.2.1` |
| `Config/progression.xml` | Station and tool levels, icon order, the new level 22, the first two Expanded Cooking levels |
| `Config/recipes.xml` | Trail Mix |
| `Config/loot.xml`, `Config/traders.xml` | Book removed, new reward group |
| `Config/quests.xml` (new) | Tier 3 to 5 reward rows |
| `Config/Localization.csv` | Station lines, the level 22 label, two Expanded Cooking labels, the book's description |
| `tools/gen-cooking-descriptions.ps1` (new) | Writes the station lines |
| `README.md` in the mod folder | Version, unlock levels and the book |

No new models, icons or C#.

## Build order

1. Unlock levels and icon order.
2. Trail Mix and the recipe book.
3. The description script, run last so it picks up the Trail Mix change.
4. Version, README and a full run of the [testing doc](testing.md).

## Decisions

- **Tools are 2 levels apart.** That's inside the 2 to 3 asked for, and it lines up with levels vanilla already shows, apart from 22.
- **Fruit Press before Fermenting Crock,** because the foods that need it unlock first.
- **XML only.** Adding the station line with C# would cover every language, but the mod doesn't have a DLL and this doesn't justify one.

## Open questions

- **Should Bread wait for the Oven?** With the Oven at level 30, the sandwiches and burgers at Expanded Cooking levels 8 to 18 can unlock long before they can be made. This version leaves it that way. If it feels bad in playtesting, the simplest fix is a second, slower Bread recipe at the campfire with the Cooking Pot, like vanilla Corn Bread.
