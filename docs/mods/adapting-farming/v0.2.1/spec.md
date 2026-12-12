# Adapting Farming v0.2.1: Spec

Exact requirements for v0.2.1 of [Adapting Farming](../idea.md), a balance patch on [v0.2](../v0.2/spec.md). The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

**Status:** testing. Everything is built, and every XML patch applies to the vanilla files. It's released and loads in game, but the test checklist isn't finished.

**Goal:** make fruit trees a later reward. A sapling keeps producing for good, so it shouldn't turn up in a kitchen cupboard on day one. Anything not listed here stays as it is in v0.2.

## 1. Saplings in loot

Apple, Coconut and Cocoa Saplings come out of every seed loot group and go into **Shamway crates only**. Carrot, Wheat and Tomato Seeds stay where they are.

| Loot group | Where it's used | Change |
| --- | --- | --- |
| `seeds` | Kitchen cupboards, junk, bins, dumpsters, cardboard boxes, backpacks, tents, cars, farm trucks, pig troughs | Remove the three saplings |
| `seedsNoFlowers` | Food piles in Shamway stores (`shamwayProduce`), some tier 2 and 3 mission rewards, Twitch farmer boxes | Remove the three saplings |
| `groupSaplings` (new) | Shamway crates | Holds the three saplings, 1 at a time, with equal chances |
| `groupShamwayCrate` | The `shamwayCrate` container | Add `groupSaplings` with a **10% chance** per crate |

- The 10% uses the vanilla `lower` probability template with `force_prob="true"`, the same way vanilla rolls the extra rows in that crate. That works out at about 1 crate in 30 for any one kind of sapling.
- "Shamway crates" means the sealed Shamway shipping crates (`cntShippingCrateShamway`), which break open into `cntLootCrateShamway`. Shamway safes, shelves and freezers don't get saplings.
- Saplings also stop being mission rewards, because those rewards use `seedsNoFlowers`.

**Other ways to get a sapling, unchanged:** crafting, the 50% chance from chopping a young tree, the Living Off the Land bonus when harvesting, and trader stock (see [Decisions](#decisions)).

## 2. Sapling unlocks

| Seeds level | v0.2 | v0.2.1 |
| --- | --- | --- |
| 12 | Tomato, Apple, Coconut, Cocoa | Tomato |
| 22 | | Apple Sapling |
| 26 | | Coconut Sapling |
| 30 | | Cocoa Sapling |

The vanilla Seeds skill stops at level 20, so this version raises it to **30**:

- `max_level` of `craftingSeeds` goes from 20 to 30.
- Living Off the Land makes Southern Farming magazines easier to find until Seeds level 20, then switches the bonus off. Both checks move to 30, or the last 10 levels would be much slower to reach.
- The vanilla developer magazine that maxes every skill sets Seeds to 20. It moves to 30 too.

Saplings get their own third row on the Seeds page, after Potato. The page fits five rows and vanilla uses two.

| Row | Levels | Labels |
| --- | --- | --- |
| Tier 3 (new) | 22, 26, 30 | Tier 3: Apple Sapling, Tier 3: Coconut Sapling, Tier 3: Cocoa Sapling |

**Existing saves:** a player keeps their Seeds level and can read past 20. Saplings they already hold or have planted aren't affected, but they can't craft more until the new level. Crates that have already been looted don't change.

## 3. Files touched

| File | Changes |
| --- | --- |
| `ModInfo.xml` | Version `0.2.1` |
| `Config/loot.xml` | Saplings out of both seed groups, new `groupSaplings`, Shamway crate entry |
| `Config/progression.xml` | Seeds max level, sapling levels, the new row, the Living Off the Land checks |
| `Config/items.xml` | The developer magazine's Seeds level |
| `Config/Localization.csv` | The three row labels |
| `README.md` in the mod folder | Version, unlock levels and where saplings come from |

No new models, icons or C#.

## Build order

1. Loot changes.
2. Seeds skill: max level, unlocks and the new row.
3. Version, README and a full run of the [testing doc](testing.md).

## Decisions

- **Traders still sell saplings.** The request was about loot, so Trader Rekt's random stock and the general traders' seed rolls stay. A sapling costs enough that buying one is a choice. If it turns out to skip the unlock too easily, remove them from the `seeds` trader group.
- **One sapling per find.** v0.2 gave up to two.

## Open questions

- Is 10% per Shamway crate about right? Settle in playtesting.
