# Armour Perk Mods

**Status:** Idea.

## Summary

Adds a range of new armour mods that each give a small, perk-like ability: a better chance of seeds, more iron from each ore, better prices at traders, a higher jump. They fit in armour mod slots like the vanilla Storage Pockets or Night Vision, so players can tune their armour around how they play, instead of only around protection and carry weight.

Some mods only fit one armour set, where it suits the set's theme. For example, the seed and harvest mods only fit Farmer armour.

## Goals

- Give armour mod slots more interesting choices than the handful of vanilla mods.
- Let players lean into a playstyle (farmer, miner, trader, scavenger, fighter) without spending more skill points.
- Keep each bonus small, about the size of one perk level, so mods add up across a full set of armour, but never replace the perks.
- Give the themed armour sets more identity, by making some mods only fit the set they belong to.
- Stay XML-only, so it works with EAC on and on servers.

## How it fits with vanilla

- Each mod is a normal armour `item_modifier`, like the vanilla armour mods. It's found, bought or crafted, then put into an armour slot.
- Most bonuses use the same passive effects as vanilla perks, such as `HarvestCount`, `BarteringSelling` and `JumpStrength`, so they stack with perks in the way players expect.
- **Set-only mods** use the armour's tags. The Farmer, Scavenger, Ranger, Commando, Biker and Assassin pieces already have a set tag, such as `armorFarmerBonus`, which a mod's `installable_tags` can require. Other sets, such as Miner, Lumberjack and Enforcer, would need a tag added to their pieces first.
- **Avoid copying vanilla mods.** Vanilla already has Jump Jets (a big jump you switch on, which slows you down), Impact Bracing, Night Vision, the Water Purifier, Treasure Hunter, the stat boosters, Storage Pockets and Muffled Connectors. New mods should do something different, or be a small, always-on version of an effect.

## Mod ideas

A brainstorm, grouped by theme. "Fits" is the armour slot or set. The numbers are rough sizes, to be settled in the spec.

### Farming and food

| Mod | What it does | Fits | How |
| --- | --- | --- | --- |
| **Green Thumb** | About 10% more chance of a seed back when harvesting crops | Farmer armour only | Add an extra seed drop with a small chance to each crop, tagged for this mod, with a base count of 0. The mod adds 1 to its `HarvestCount`, so the drop only gives a seed with the mod fitted |
| **Bumper Crop** | +1 crop per harvest | Farmer armour only | `HarvestCount` on the crop harvest tags, like the Living Off The Land perk |
| **Forager's Satchel** | More from wild plants and forage, such as cotton, aloe and the Adapting Farming forage plants | Any chest piece | `HarvestCount` on `wildCropsHarvest` |
| **Butcher's Cuffs** | More meat, hides and bones from animals | Gloves | `HarvestCount` on `butcherHarvest`, like The Huntsman perk |
| **Iron Stomach** | Food goes down more slowly | Chest | `FoodLoss` |
| **Canteen Lining** | Water goes down more slowly | Chest | `WaterLoss` |
| **Chef's Apron** | Food and drinks craft faster | Farmer armour only, or any chest piece | `CraftingTime` on food recipe tags |

### Mining and gathering

One mod per resource, so a player who needs lead fits lead mods, and can't get every bonus at once.

| Mod | What it does | Fits | How |
| --- | --- | --- | --- |
| **Stone Cutter** | About 10% more stone | Any piece | Each ore's harvest drops already have `oreWoodHarvest`. Add a per-resource tag beside it, such as `oreWoodHarvest,bnStoneHarvest`, then `HarvestCount` on that tag |
| **Iron Prospector** | About 10% more iron from iron ore | Any piece | As above, on iron ore |
| **Lead Prospector** | About 10% more lead | Any piece | As above, on lead ore |
| **Shale Prospector** | About 10% more oil shale | Any piece | As above, on oil shale |
| **Nitrate Prospector** | About 10% more potassium nitrate | Any piece | As above, on nitrate ore |
| **Coal Prospector** | About 10% more coal | Any piece | As above. Coal already has a `coalHarvest` tag |
| **Timber!** | About 10% more wood | Lumberjack armour only, or any piece | `HarvestCount` on the wood harvest tags |
| **Salvager's Gloves** | More from salvaging cars, appliances and furniture | Gloves | `HarvestCount` on `salvageHarvest`, like the Salvage Operations perk |
| **Lucky Strike** | A small extra chance of gems and nuggets when mining | Miner armour only | `HarvestCount` on `artOfMiningLuckyStrikeHarvest` |

### Trading and looting

| Mod | What it does | Fits | How |
| --- | --- | --- | --- |
| **Silver Tongue** | Traders pay more for what you sell | Helmet | `BarteringSelling`, like the Better Barter perk |
| **Haggler** | Traders charge less | Helmet, or Enforcer armour only | `BarteringBuying` |
| **Quick Fingers** | Search containers faster | Gloves | `ScavengingTime`, like the Lucky Looter perk |
| **Sticky Fingers** | A small chance of more items in each container | Scavenger armour only | `LootQuantity`. Keep it small: it's very strong |
| **Lockpick Set** | Picks locks faster and breaks fewer lockpicks | Gloves | `LockPickTime` and `LockPickBreakChance` |
| **Contract Clause** | A better chance of a bonus item from quest rewards | Helmet | `QuestBonusItemReward` |

### Movement

| Mod | What it does | Fits | How |
| --- | --- | --- | --- |
| **Spring Heels** | Jump a little higher, always on | Boots | A small `JumpStrength` bonus. Unlike Jump Jets, it doesn't slow you down or need switching on |
| **Sprinter's Laces** | Run a little faster | Boots, or Athletic armour only | `RunSpeed`. Doesn't fit heavy armour |
| **Creeper Soles** | Move faster while crouched | Boots | `CrouchSpeed` |
| **Rebreather** | Hold your breath longer underwater | Helmet | `BreathHoldDuration` |
| **Second Wind** | More stamina | Chest | `StaminaMax` |
| **Fast Hands** | Swap and reload weapons faster | Gloves | `ReloadSpeedMultiplier` |

### Combat

| Mod | What it does | Fits | How |
| --- | --- | --- | --- |
| **Steady Grip** | Less spread while aiming | Gloves, or Ranger armour only | `SpreadMultiplierAiming` |
| **Headhunter Visor** | A little more headshot damage | Helmet | `HeadshotDamageModifier` |
| **Bloodletter Spikes** | More chance to dismember | Gloves | `DismemberChance` |
| **Adrenaline Pump** | A short burst of speed after a kill | Chest | `onSelfKilledOther` adds a short buff with `RunSpeed` |
| **Last Stand** | Stamina regenerates faster when health is low | Chest | A buff that checks the player's health, adding `StaminaChangeOT` below about a quarter health |
| **Leech Rig** | Heal a tiny amount with each melee hit | Gloves, or Assassin armour only | `HealthSteal`. Keep it tiny |
| **Sterile Lining** | Better resistance to infection and bleeding | Chest | `BuffResistance` on the infection and bleeding buffs |
| **Ember Weave** | Less fire and burn damage | Any piece | `ElementalDamageResist` on heat, like vanilla armour |

### Crafting and building

| Mod | What it does | Fits | How |
| --- | --- | --- | --- |
| **Tinkerer's Kit** | Craft at workstations a little faster | Gloves | `CraftingTime` |
| **Builder's Gloves** | Repair and upgrade blocks with more each hit | Gloves | `BlockRepairAmount` |
| **Scrapper's Mitts** | Scrap items faster | Gloves | `ScrappingTime` |
| **Field Medic Pouch** | Bandages and medkits heal more | Chest | `HealthGain`, or a bonus when using medical items. Check which works |
| **Study Lamp** | A little more XP | Helmet, or Nerd armour only | `PlayerExpGain`. Vanilla Treasure Hunter already gives some XP, so this may not be needed |

### Ideas that need checking first

- **Fuel Saver** (vehicles use less fuel while worn): vehicle stats probably come from the vehicle, not the driver's armour. Check before planning it.
- **Night Owl** (perks or stats better at night): needs a time-of-day requirement on a passive effect. Check that one exists.
- **Sensor Pulse** (a helmet mod that briefly shows nearby enemies): only useful with the [Minimap](../minimap/idea.md) mod, which needs C#. See its later versions.
- **Pack Rat** (a bigger backpack): vanilla Storage Pockets already cover carrying weight, and changing `BagSize` may break the inventory UI.

## Balance rules

- **About one perk level each.** A mod's bonus should be smaller than a perk at full rank, so perks stay the main way to specialise.
- **Stacking:** decide whether the same mod stacks across all four armour pieces. If it does, four mods should still be below the matching perk at full rank. Mods with the same `modifier_tags` can't share one piece, so similar mods compete for slots.
- **Set-only mods** can be a little stronger, because they need that set's armour.
- **One resource per mod**, so mining mods mean choosing what you need.
- **No new must-haves.** No mod should be so good that every player fits it.

## How players get them

To decide in the spec. Options:

- Found in loot, like vanilla armour mods, and sold by traders.
- Crafted at the workbench once a perk or magazine unlocks them, such as farming mods from Living Off The Land.
- Set-only mods found or bought only where that set's theme fits, such as farm or trader loot.

## Out of scope for now

- Changes to vanilla armour mods.
- New armour sets.
- Mods for weapons or tools.
- Anything that needs C#.

## Inspiration

- The vanilla armour mods, perks and armour set bonuses.
- Perk-like "modules" or "attachments" in other survival games.

## Mod structure

- **`BinaryNest_ArmourPerkMods`:** this mod, XML-only.
- **Adapting Farming support:** Green Thumb and Bumper Crop should also work on the Adapting Farming crops. Adapting Farming's crops could carry the same tags, so either mod works with or without the other.

## Open questions

- Which mods are in the first version? A first set could be the farming pair, the mining resources, Silver Tongue and Spring Heels.
- Do mods stack across pieces, and if so, how far?
- Which armour sets get a set-only mod, and which sets need a tag added?
- Loot, traders, crafting, or all three?
- Should they have tiers, like vanilla's Insulated Liner T1 to T3?
- Custom icons, made with Krea 2 like the High Tech icons, or tinted vanilla mod icons?
