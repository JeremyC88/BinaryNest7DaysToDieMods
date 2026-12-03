# High Tech Weapons: Roadmap & Phase 2 Spec

This covers the first complete path through [High Tech Weapons](../ideas/high-tech-weapons.md): find materials in the wasteland, unlock and build the Prototype Bench, then craft or find four weapons. The design document covers the whole mod. This spec covers what to build in Phase 2.

All quantities, chances and weapon stats are **starting values for playtesting**.

**Status:** in progress. The [recommendations](#recommendations) are agreed. **Stage 1 passed its main checks in single-player. Stages 2–5 are built and pass the offline checks, but haven't been tested in game.** Stage 6 (balance) comes with full playtesting. [Phases 3–7](#phases-37-built-early) have also been built, so the whole weapon set can be tested together. Follow the [Phase 2 tests](../../Mods/BinaryNest_Weapons/README.md#phase-2-tests).

| Phase | What it adds | Status |
| --- | --- | --- |
| 1 | [Prototypes](../../Mods/BinaryNest_Weapons/README.md) | Working in game, some detailed checks left |
| **2** | **First complete path (this spec)** | **In progress (Stages 1–5 built. Stage 1 tested in single-player)** |
| 3–7 | [Other weapons, explosives and launchers](#phases-37-built-early) | Built early, not tested in game |
| 8–9 | [Balance and custom assets](../ideas/high-tech-weapons.md#plan) | Not started |

## Scope

**Included:**

- Trinitite, Prototype Components, Trinitite Alloy and Power Cores
- The Prototype Bench and its three add-ons
- Prototype Engineering and its magazines
- High Tech Rifles: **Judgement** and **Farsight**
- High Tech Blades: **Power Scythe** and **Laser Sword**
- Trinitite Slugs
- Loot for materials, magazines, these weapons and Slugs

**Not included:**

- Other weapons, skills, ammo, grenades, mines and charges. The Volley Crossbow, Siren Grenade and Arc Mine stay as creative menu prototypes, with no recipes or loot.
- Relic building. Prototype Engineering stops at 25, but its unlocks must still work once the Wasteland Relics add-on raises it to 35.
- Custom models, effects and sounds. Use tinted vanilla models and icons for now.
- C#. Everything in this phase is planned as XML only. Stage 1 checks the parts we're least sure about.

## Recommendations

| # | Decision | Recommendation | Why |
| --- | --- | --- | --- |
| 1 | Which weapons use Power Cores? | **Judgement and Laser Sword do. Farsight and Power Scythe don't.** | The Induction Coil (15), Precision Lathe (20) and Core Calibrator (25) each open up new weapons. The downside is that players can craft one weapon of each type before they can choose between both. |
| 2 | Does the bench need fuel? | **No** | Materials and add-ons are already enough to collect. The Food Preparation Station doesn't use fuel either. |
| 3 | How much should things cost? | [Starting costs below](#recipes) | Q1 is affordable after a few trips, and Q6 is a long-term goal. |
| 4 | Where can High Tech weapons be found? | **Only T4 and T5 hardened chests** | Both loot lists are only used by those chests, so this won't affect other loot. |
| 5 | Where can Slugs be found? | **Those chests, plus military footlockers, shelves and goods** | They're separate from weapons and players have to search for them. |
| 6 | Where can materials and magazines be found? | **The same places as Slugs, plus army trucks** | Adding army trucks gives players more places to look before level 10. |
| 7 | How should weapon and ammo chances work? | **Two tables: `ProbT4` for weapons and `ProbT4Supplies` for Slugs.** Both start at loot stage 185 | An entry uses one chance table. Slugs need to be more common, so they need their own. |
| 8 | Can magazines give a bonus level? | **Yes, with the Nerd outfit or Intellect Mastery, like vanilla magazines** | Intellect builds get the bonus they expect. Balance the number of magazines for players without it. |
| 9 | What do repairs use? | **Trinitite only, without a Repair Kit** | Vanilla items only list one repair item each, and this keeps Trinitite useful. |
| 10 | Where does Trinitite appear? | **In the wasteland's Radiated Mushrooms areas** | They fit the theme and don't have any ore, so this won't replace any vanilla ore. |

**Army trucks don't have Slugs or weapons.** They only have materials and magazines, so there are more ways to reach level 10 without making High Tech loot too common.

## Materials

| Item | Internal name | Source | Stack |
| --- | --- | --- | --- |
| **Trinitite** | `resourceTrinitite` | Wasteland rocks and ore | 1,000 |
| **Prototype Components** | `resourcePrototypeComponents` | Wasteland military and hardened chest loot | 50 |
| **Trinitite Alloy** | `resourceTrinititeAlloy` | Crafted | 100 |
| **Power Core** | `resourcePowerCore` | Crafted | 10 |

The raw materials aren't in trader stock, quest rewards or zombie loot. Don't add them to any shared resource groups. Check whether other players can buy items that were sold to a trader. If they can, set `SellableToTrader` to `false` on raw materials, Prototype Engineering magazines and all High Tech items.

There's no vanilla loot list for tech containers such as computers or servers. `zPackLab` is a zombie loot bag, so it can't have raw materials. For now, Components come from military loot and the hardened chests. A custom tech container can come later.

### Trinitite in the world

| Block | Based on | Starting yield | How it appears |
| --- | --- | --- | --- |
| `oreTrinititeBoulder` | `oreBoulderMaster`, with the lead boulder model | 80 Trinitite | Surface rock above ore veins, chance `.03` |
| `terrOreTrinitite` | Vanilla ore blocks, without `Extends` | 5 Trinitite | 20% of the blocks in each underground vein (`.2`) |

- Add both to the **Radiated Mushrooms** sub-biome. Find it by its noise and offset **inside the `wasteland` biome**, because another biome has a sub-biome with the same values. Don't use its position, so another mod adding a sub-biome doesn't break the patch. The checker must confirm it matches exactly one.
- Add the ore to the existing `depth="*"` `terrStone` layer. Ore only appears in veins, and `prob` is the **share of a vein's blocks that become ore**. Other wasteland ores use `.7`. Start much lower, because we haven't measured how large the Radiated Mushrooms areas are.
- **Use the `MoreStone` material for the ore, not `MoreMetal`.** `MoreMetal` is in the forge's lead category.
- **Place the boulder as a block.** Vanilla boulders are inside `deco_*_vein` prefabs. Our boulder inherits from `resourceRock01`, which vanilla already places as a block, so we don't need a new prefab.
- **Use `checkresource="-7"` on the boulder.** This only allows it if there's a vein 7 blocks below. Vanilla only uses this for prefabs, but the code for blocks supports it too. **Playtesting:** boulders, ore and the green map colour work in game, with ore under the boulder. At `.01`, boulders were too rare, and the one-block ore boulder was small. The chance is now `.03`, which feels about right. Boulders give 80 Trinitite instead of 20. The large 3 by 3 wilderness boulder was too big, so it now uses the lead ore boulder model, like vanilla. That model is one block, but looks like a small group of rocks. The game can't scale models.
- **Put the boulder first in the list.** The game tries decorations in order and stops at the first one it places. This list ends with very common grass, so the boulder would be much rarer after it.
- **Replace every inherited drop.** Use `<dropextendsoff />`, then add our own. Otherwise, blocks could still drop lead, stone or lucky-strike items. Decide which mining perks and tools affect the yield, and test them.
- Boulders show players where to dig. Only 20% of a vein is ore, so players may need to dig around. Check that this still makes sense in game.
- Trinitite will **probably only appear in newly generated areas**. Use a new world for every world generation test.

## Prototype Bench

The bench is based on the vanilla workbench, using `prototypeBench` as its block and crafting area name. It has tools and output, but no fuel. Its tool window has three slots. Copy a vanilla three-slot window and change its `required_tools` to our add-ons, without changing any vanilla windows.

| Bench or add-on | Internal name | Crafted at | Unlocks at |
| --- | --- | --- | --- |
| **Prototype Bench** | `prototypeBench` | Workbench | Prototype Engineering 10 |
| **Induction Coil** | `toolInductionCoil` | Prototype Bench | 15 |
| **Precision Lathe** | `toolPrecisionLathe` | Prototype Bench | 20 |
| **Core Calibrator** | `toolCoreCalibrator` | Prototype Bench | 25 |

**Each recipe can only need one add-on.** This still works for weapons that use Power Cores. The recipe needs the Coil or Lathe, and the Calibrator is needed to craft the Power Core. The Calibrator doesn't have to be in the same bench when crafting the weapon.

## Recipes

Costs go up with weapon quality. "Each level" is added for every quality level above Q1.

### Materials, bench, add-ons and ammo

| Makes | Ingredients | Crafted at | Add-on |
| --- | --- | --- | --- |
| 1 Trinitite Alloy | 10 Trinitite, 2 Forged Steel | Prototype Bench | None |
| 1 Power Core | 40 Trinitite, 5 Prototype Components | Prototype Bench | Core Calibrator |
| Prototype Bench | 50 Trinitite, 5 Prototype Components, 50 Forged Steel, 20 Mechanical Parts, 10 Electrical Parts | Workbench | None |
| Induction Coil | 10 Trinitite Alloy, 5 Prototype Components, 10 Electrical Parts | Prototype Bench | None |
| Precision Lathe | 15 Trinitite Alloy, 5 Prototype Components, 20 Mechanical Parts, 10 Springs | Prototype Bench | None |
| Core Calibrator | 20 Trinitite Alloy, 10 Prototype Components, 20 Electrical Parts | Prototype Bench | None |
| 1 Trinitite Slug | 5 Trinitite, 10 Gunpowder, 2 Bullet Tips, 1 Bullet Casing | Prototype Bench | Precision Lathe |

The bench and all three add-ons need **500 Trinitite and 25 Components** in total, including the Trinitite in the alloy. At the starting yield, that's about 7 boulders, or 100 ore blocks, before any mining bonuses.

### Weapons

All four are crafted at the Prototype Bench.

| Weapon | Add-on | Q1 cost | Each level | Extra at Q4–Q6 |
| --- | --- | --- | --- | --- |
| **Farsight** | Precision Lathe | 13 Rifle Parts, 10 Alloy, 6 Components, 10 Duct Tape | 1 Rifle Part, 2 Alloy, 1 Component, 1 Duct Tape | None |
| **Judgement** | Precision Lathe | 13 Rifle Parts, 12 Alloy, 4 Components, 1 Power Core, 10 Duct Tape | 1 Rifle Part, 2 Alloy, 1 Component, 1 Duct Tape | 1 Power Core in total |
| **Power Scythe** | Induction Coil | 2 Machete Parts, 12 Alloy, 2 Components, 3 Duct Tape | 1 Machete Part, 2 Alloy, 1 Duct Tape | None |
| **Laser Sword** | Induction Coil | 2 Machete Parts, 8 Alloy, 4 Components, 1 Power Core, 3 Duct Tape | 1 Machete Part, 1 Alloy, 1 Component | 1 Power Core in total |

- **Q6 also needs 1 Legendary Part**, like vanilla T3 weapons.
- The second Power Core is a one-off extra cost, so Q4, Q5 and Q6 each need **two**.
- Vanilla uses `CraftingIngredientCount` for this. Add fixed amounts with `base_add`. Don't use the T3 machete's `perc_add`, which raises its costs to six times the Q1 cost at Q6.
- Use `resourceForgedSteel`, `resourceElectricParts`, `gunRifleT1HuntingRifleParts` and `meleeWpnBladeT3MacheteParts` for the vanilla parts.

Total raw materials, including those used in Alloy and Power Cores:

| Weapon | Q1 | Q6 |
| --- | --- | --- |
| **Farsight** | 100 Trinitite, 6 Components | 200 Trinitite, 11 Components |
| **Judgement** | 160 Trinitite, 9 Components | 300 Trinitite, 19 Components |
| **Power Scythe** | 120 Trinitite, 2 Components | 220 Trinitite, 2 Components |
| **Laser Sword** | 120 Trinitite, 9 Components | 210 Trinitite, 19 Components |

**Repairs:** set each weapon's `RepairTools` to `resourceTrinitite`. Start Trinitite's `RepairAmount` at 100. Test how much a full repair uses, because we've only seen where the code reads this value.

## Skills

### Prototype Engineering

Use `craftingPrototype`, with `min_level="0"` and `max_level="25"`.

| Level | Unlocks |
| --- | --- |
| **10** | Prototype Bench, Trinitite Alloy, and the skill check for weapon and Slug loot |
| **15** | Induction Coil |
| **20** | Precision Lathe and Trinitite Slugs |
| **25** | Core Calibrator and Power Cores |

- **Unlock effects must last to level 100**, such as `level="10,100"`. Otherwise they'd lock again when the Wasteland Relics add-on raises the maximum.
- **Magazine:** create `prototypeSkillMagazine`, based on `masterSkillMagazine`. Give it the tags `prototypeCSM,csm`, set `Unlocks` to `craftingPrototype`, and copy the normal level, XP and bonus level effects from a vanilla magazine.
- **Keep it in wasteland loot only.** Don't put it in vanilla magazine groups, trader stock or quest rewards. The `csm` tag can affect magazine loot settings, so check that Magazine Progress and loot abundance work as expected.
- Include Prototype Engineering and both High Tech weapon skills in `adminSkillMagazine`.

### High Tech weapon skills

| Skill | Internal name | Vanilla start level | Q1 unlocks at (in effect) | Weapons |
| --- | --- | --- | --- | --- |
| **High Tech Rifles** | `craftingHighTechRifles` | Rifles 100 | 101 | Judgement and Farsight |
| **High Tech Blades** | `craftingHighTechBlades` | Blades 75 | 76 | Power Scythe and Laser Sword |

- Both use `min_level="0"` and `max_level="40"`. Q1–Q6 unlock at **1, 8, 16, 24, 32 and 40**. Keep `display_entry` and `CraftingTier` the same, and unlock recipes at level 1.
- High Tech Rifles already exists as a prototype. Add Judgement to it, and don't change its starting level.
- Add the same book patch for Blades, using `insertBefore` so it checks the vanilla level first. It must match **both** vanilla effects that raise Blades. Set the book's `Unlocks` to the new skill, as with Rifles.
- Add a book-finding bonus to the Rifles perk (Dead Eye) and Blades perk (Deep Cuts). It starts when the vanilla skill is full and stops at High Tech level 40. Vanilla also uses `base_set` on `LootProb` when the skill is full, so test them together.
- **Skills and workstations are separate.** A weapon recipe needs its High Tech skill, the right add-on and the materials. Prototype Engineering doesn't directly unlock weapon recipes.

## Weapons and Slugs

Each weapon needs its own full `effect_group` and `stats`, because `Extends` doesn't copy them. Test them **without** random stats first. Add comparable T4 random stats before the final balance test, leaving out any that would cancel a drawback.

### Farsight

- Keep the prototype's working distance effects: 0.6× under 10 m, 1× at 10–30 m, 1.5× at 30–60 m and 2× over 60 m.
- Replace its cheap test recipe with the Prototype Bench recipe.
- Finish the [Phase 1 tests](../../Mods/BinaryNest_Weapons/README.md#2-farsight). The bonuses add to quality and perk bonuses, so test fully upgraded characters before changing the numbers.

### Judgement

| Stat | Starting value |
| --- | --- |
| Base damage with a Slug (Q1) | 450: 400 from the Slug and 50 from the rifle |
| Magazine | 1 |
| Reload | About 4 seconds. Start `ReloadSpeedMultiplier` at `.675`, based on the sniper's listed 2.7 seconds |
| Full damage range | 40 m |
| Maximum range | 80 m |
| Armour piercing | 50% (`TargetArmor` `-.5` on the Slug) |
| Enemies hit | One, including when using perks |
| Ammo | Trinitite Slug only (`ammoTrinititeSlug`) |

- Use `gunRifleT4Judgement`. Leave out the T3 sniper's `magazine` tag, which the Magazine Extender needs. Also leave out the `firingMode` tag, and check every other mod that could affect its one-round magazine or reload.
- **Don't copy the sniper's random `MagazineSize` stat.** It could give Judgement a second round.
- Slugs mustn't inherit extra penetration or ammo perk effects by accident. Check how Penetrator affects both armour and the number of enemies hit.
- If this needs the Slug to be a separate ammo type instead of extending 7.62 ammo, do that. It still needs the rifle perk tag, so rifle perks work.

### Power Scythe

- Keep the prototype's working wide swing, 80% damage to other enemies, slower attacks and higher stamina use.
- Finish the [Phase 1 tests](../../Mods/BinaryNest_Weapons/README.md#3-power-scythe), especially low frame rates, walls and the 80% damage.
- It doesn't use a Power Core, so describe it as a salvaged, motor-assisted blade. Its name is still a working name.

### Laser Sword

Use `meleeWpnBladeT4LaserSword`. It looks like a converted industrial cutter with a short, flat beam, not a lightsaber. Until we have custom models, use a tinted machete.

| Stat | Starting value |
| --- | --- |
| Base damage (Q1) | 27 (T3 machete: 25) |
| Attacks per minute | 75 (T3 machete: 65) |
| Stamina | 14 for a normal attack and 30 for a power attack (T3 machete: 16 and 32.7) |
| Range | 2.1 m (T3 machete: 2.3 m) |
| Durability | 500 at Q1 to 1,000 at Q6, half that of the T3 machete |
| Armour piercing | 25% |
| Cauterise | Vanilla `buffRadiatedRegenBlock30`, refreshed by each hit |
| Burn | A short burn based on an existing burn buff |

**Bleeding needs a separate fix.** Deep Cuts applies bleeding to any weapon with the `perkDeepCuts` tag, even at rank 0. Leaving bleeding off the sword **isn't enough**. Removing the tag would stop the bleeding, but the sword would also lose its Blades perk bonuses.

1. Give the sword a new tag, `bnNoBleed`. Leave the `perkDeepCuts` tag on.
2. Add `!ItemHasTags` with that tag to **every** perk effect that could make the sword start, add to or extend bleeding. Don't change any damage, stamina or loot bonuses. There are 12 groups:
   - **Deep Cuts:** 10 groups, covering normal, power and grazing hits, plus the slowdown it adds to bleeding enemies.
   - **Agility Mastery and Perception Mastery:** one group each. They can keep an enemy bleeding when **any** weapon hits it, not just blades.
3. Add the `noBlades` tag, which blocks the Serrated Blade mod. Check for any other mods that cause bleeding.
4. Test hits on an enemy that's **already bleeding**. Don't clear the bleeding or reset `bleedCounter`, because that would remove another player's bleeding. The sword shouldn't make it last longer either.

This changes the perks' XML, but it shouldn't affect any other weapons. In the offline check, the Laser Sword can't trigger any of these bleeding effects. The T3 machete and Power Scythe can each still trigger all 35 that apply to them. **This still needs testing in game.** If it doesn't work, change the design before building the rest of the sword.

The glow also needs to affect stealth. A light that only looks bright isn't a real drawback. Check whether item lights affect stealth, and add a clear penalty if they don't.

## Loot

### How the loot code works

From V3.4.0's game code. **Not tested in game yet.**

- **The place check looks at the player, not the container.** It uses the biome where the player opening it is standing. Near a border, someone could stand in the wasteland and open a container just outside it, or the other way round. That's a small risk, so it's fine for now.
- **Servers create the loot.** The game uses the player who opens the container for the biome and skill checks, and the highest loot stage in their party. Test that the server has both the correct biome and Prototype Engineering level.
- **Use `force_prob="true"` on every entry with a chance.** The groups we're adding to use `count="all"`. Without this setting, they **ignore the chance and drop the item every time** once its requirements pass.
- **An entry uses either its chance table or its own `prob`, not both.** When a table covers the current loot stage, its chance replaces `prob`. Perks and game settings can still change some chances.
- **The weapons' own group sets their quality.** Set `loot_quality_template="QLTemplateT4"` on the group that directly lists them. It's used instead of the container's table. Hardened chests normally use better-quality loot, so without it players could find weapons above Q3.
- **A full container has no room for our items.** Our entries go at the end of each group. Check how often there's no space left, especially in footlockers.

### Where to add it

All these groups use `count="all"`. No other loot lists or groups use these four groups:

| Vanilla group | Containers | Components | Magazines | Weapons | Slugs |
| --- | --- | --- | --- | --- | --- |
| `groupHardenedChestT5` | T5 hardened chests | ✅ | ✅ | ✅ | ✅ |
| `groupHardenedChestT4` | T4 hardened chests | ✅ | ✅ | ✅ | ✅ |
| `groupMilitaryFootlocker` | Footlockers, military wooden chests, shelves and goods | ✅ | ✅ | ❌ | ✅ |
| `groupArmyTruck` | Army trucks | ✅ | ✅ | ❌ | ❌ |

**Don't use** infested caches, air drops, treasure, general weapon groups or zombie bags. Infested caches are for infested quests, and the others aren't limited to tough wasteland locations.

### Components and magazines

These only need the **wasteland check**. They don't need Prototype Engineering or a loot stage, because players need them to unlock and build the bench.

| Container | Components | Magazines |
| --- | --- | --- |
| **T5 hardened chest** | 4–6, every time | 2, every time |
| **T4 hardened chest** | 2–4, every time | 1, every time |
| **Military containers and army trucks** | 35% chance of 1–2 | 35% chance of 1 |

Using `medLow` (35%), with no bonuses or loot setting changes:

- A POI with one T5 chest and **four** military containers would give an average of about **7 Components and 3.4 magazines**.
- At that rate, players would reach level 10 after about **three** of these POIs, and level 25 after about **eight**. They'd get the 25 Components for the bench and all add-ons after about **four**.
- With military containers alone, level 10 takes about 29 containers.

**The four containers are only an example.** We haven't measured how many a typical POI has. Count them in several POIs before changing the chances.

In co-op, **each player has their own Prototype Engineering level**. Magazines are shared between the group, so one player can focus on unlocking the bench. Other players still need level 10 for weapons or Slugs to appear in containers they open.

### Weapons and Slugs

Both need **all three checks**: the wasteland, Prototype Engineering 10 and loot stage 185 or above.

| Loot stage | Weapon chance in each T4 or T5 chest (`ProbT4`) | Slug chance in each allowed container (`ProbT4Supplies`) |
| --- | --- | --- |
| 0–184 | 0% | 0% |
| 185–199 | 5% | 10% |
| 200–219 | 8% | 15% |
| 220 and above | 12% | 20% |

| Loot stage | Q1 | Q2 | Q3 |
| --- | --- | --- | --- |
| 185–219 | 60% | 30% | 10% |
| 220 and above | 40% | 40% | 20% |

- The game uses cumulative values for quality, so write these as `.6, .9, 1` and `.4, .8, 1`.
- Each weapon drop chooses **one of the four weapons**, with an equal chance for each.
- Slugs come in stacks of **2–4**, with a separate roll.
- Weapons are found **empty**. Slugs never come with a weapon, but can be in the same container by chance.
- The T5 chest tries to roll other weapons and armour too. Our separate entry doesn't replace any of those rolls.

An entry should look like this:

```xml
<append xpath="/lootcontainers/lootgroup[@name='groupHardenedChestT5']">
	<item group="groupBNHighTechWeapons" loot_prob_template="ProbT4" force_prob="true">
		<requirement class="Biome" biomes="wasteland"/>
		<requirement class="Progression" name="craftingPrototype" operation="GTE" value="10"/>
	</item>
</append>
```

**When do players reach loot stage 185?** Without other bonuses or game setting changes, the code uses:

`player level × (1 + biome modifier + POI modifier) + biome bonus + POI bonus`

Containers can add their own modifiers. This is when players reach 185 in the wasteland without any:

| Location | Formula | Player level needed |
| --- | --- | --- |
| Outside POIs | `level × 3 + 20` | 55 |
| T4 POI | `level × 3.2 + 32` | 48 |
| T5 POI | `level × 3.25 + 35` | 47 |

This means Prototype Engineering 10 will probably unlock before loot stage 185. Compare this with when players usually finish Rifles 100 and Blades 75. If they can usually craft High Tech weapons well before 185, finding one might not feel special.

## Implementation

Keep everything in [`Mods/BinaryNest_Weapons`](../../Mods/BinaryNest_Weapons/README.md). Use `BN` in shared group, buff and tag names to avoid conflicts with other mods.

| File | Work |
| --- | --- |
| `blocks.xml` | Trinitite boulder and ore, and the Prototype Bench |
| `biomes.xml` | Trinitite in the Radiated Mushrooms sub-biome |
| `items.xml` | Materials, add-ons, magazine, Slug, Judgement and Laser Sword. Finish Farsight and the Power Scythe. Add the Blades book patch and update the developer magazine |
| `recipes.xml` | All recipes above. Replace Farsight's test recipe |
| `progression.xml` | Prototype Engineering, High Tech Blades, Judgement's unlocks, both book-finding bonuses and the bleeding fix for all three perks |
| `loot.xml` | `ProbT4`, `ProbT4Supplies`, `QLTemplateT4`, the weapon group and entries in the four vanilla groups |
| `buffs.xml` | The Laser Sword's burn, if a vanilla buff doesn't fit |
| `XUi_InGame/windows.xml` and `xui.xml` | The tool window and `workstation_prototypeBench` window group |
| `Localization.csv` | Names and descriptions that explain sources, unlocks, strengths and drawbacks |
| `ModInfo.xml` and `README.md` | Version, contents, install and save warnings, and new testing steps |

- Every recipe players unlock needs the `learnable` tag. Its name must match its unlock effect and its skill's menu entry.
- Keep `gunRifleT4Farsight`, `meleeWpnBladeT4PowerScythe` and `craftingHighTechRifles` as they are, so existing test items and skill levels aren't lost. Still use a new world to test the starting levels and Trinitite.
- Update the checker to cover biomes, loot and XUi files. Every XPath must match the expected number of vanilla entries. Check that every item, recipe, skill, loot group and localisation name exists. Make deliberate mistakes to confirm each new check fails when it should.

## Build and test stages

Finish each stage's tests before starting the next. Each stage should load without errors, and can be deployed and committed separately.

| Stage | Build | Move on when |
| --- | --- | --- |
| **1. Risk checks** | Trinitite, its boulder and ore, Prototype Engineering and its magazine, four temporary test loot items, and the bleeding fix on a Laser Sword with the T3 machete's base stats | Trinitite appears in a new world. The place and skill checks work in single-player **and on a dedicated server**. Chances below 100% don't drop every time. The test blade doesn't cause or extend bleeding |
| **2. Materials and bench** | Other materials, the bench, add-ons, recipes and unlocks, plus Component and magazine loot | Each unlock works in order, and players can craft everything without getting stuck |
| **3. Rifles** | Judgement, Slugs, the final Farsight recipe and the rifle book-finding bonus | Both rifles work, with the right add-on, quality, ammo and costs |
| **4. Blades** | High Tech Blades, its book patch and book-finding bonus, then both blades | Q1 unlocks at 76 in effect. The Laser Sword stops regeneration without bleeding |
| **5. High Tech loot** | Weapon and Slug groups, chances and quality | All checks, qualities, empty weapons and separate Slugs work. Repeat the checks on a dedicated server |
| **6. Full test** | Balance changes, random stats, mod restrictions, descriptions and README updates | Everything in the acceptance checklist passes |

**Progress:**

- **Stage 1:** passed in single-player. The wasteland check, skill check, `force_prob` chance, Trinitite and bleeding fix all work. After testing, boulders became three times as common, use the lead boulder model and give 80 Trinitite. The temporary test items have been removed. The dedicated server check moves to full playtesting. That means High Tech loot is built before that check has passed, so if it fails, remove the weapon and Slug loot as described in the fallback below.
- **Stages 2–5:** built together and checked offline. They haven't been tested in game.
- **Stage 6:** not started. Random stats, mod restrictions for the blades, and balance come with full playtesting.

**Choices made while building Stages 2–5:**

- **Placeholders:** the bench uses a tinted workbench model, so its add-ons don't show on it. The add-ons use the sack model. Components, Alloy and Power Cores use tinted vanilla icons.
- **Materials:** none of them can be scrapped, and none can be smelted. Trinitite repairs 100 durability per piece.
- **Laser Sword:** Cauterise uses `buffRadiatedRegenBlock30` on radiated, charged and infernal enemies. Each hit has a 25% chance of a 5-second burn. The glow adds 0.28 to `LightMultiplier`, like the Burning Shaft mod. That makes the player easier to spot. The sword doesn't look as if it glows until it has a custom model.
- **Judgement:** it doesn't have the `magazine` and `firingMode` tags, so magazine and trigger group mods can't fit. Its durability is lower than the T3 sniper's, because each shot does far more damage.
- **Slug:** stacks of 50. Like 7.62 ammo, but its own type, so only Judgement can load it.

**Stage 1 tests the approaches we're least sure about.** If one doesn't work, change the design before building more around it:

| Problem | Fallback |
| --- | --- |
| Trinitite boulders don't appear as blocks | Put them in a small prefab, like vanilla ore boulders |
| A loot check doesn't work on a dedicated server | Don't release High Tech loot yet. Keep weapons craft-only while we find another approach |
| The bleeding fix doesn't work | Redesign this drawback, or drop it. Keep the Blades perk bonuses |

Test loot by opening lots of **new** containers, because each container creates its loot the first time it's opened. Use a temporary 100% chance for the place and skill checks, then test a lower chance. **Remove all temporary loot and chances before Stage 2.** Only containers created by the world have loot. Ones placed by players are always empty, so Stage 1 puts its test items in trash cans and rolling trash bins. Use the `loot container` command to measure chances over a large sample. It **skips every requirement**, because it doesn't use a player, so use real containers to test the place and skill checks.

## Acceptance checklist

**World and materials**

- [ ] New worlds have Trinitite rocks and ore in the wasteland's Radiated Mushrooms areas, and nowhere else. Test generated maps and Navezgane.
- [ ] Rocks and ore only give the intended drops. Yields work with mining tools and perks.
- [ ] Vanilla ore and decorations still appear as normal.
- [ ] Check an existing save's explored and unexplored areas, then add the result to the README.
- [ ] Raw materials don't come from traders, quest rewards, zombies or other biomes.

**Prototype Engineering and the bench**

- [ ] The skill starts at 0/25. One magazine normally gives one level, and bonus levels work like vanilla.
- [ ] Nothing unlocks at level 9. The bench and Alloy unlock at 10, the Coil at 15, the Lathe and Slugs at 20, and the Calibrator and Power Cores at 25.
- [ ] Earlier unlocks stay available at every level up to 25. With a temporary maximum of 35, they also work after level 25.
- [ ] Players can craft the bench at a vanilla workbench, and all add-ons without Power Cores or each other.
- [ ] The bench doesn't need fuel. All three slots only accept the correct add-ons, and they're still there after saving and reloading.
- [ ] Picking up or destroying the bench doesn't delete or duplicate add-ons or crafted items. Check it during crafting too.
- [ ] Recipes don't work if their add-on is missing. Weapons that use Power Cores don't need two add-ons in the bench.
- [ ] The bench works with a mouse, with a controller and in multiplayer.

**Skills and recipes**

- [ ] High Tech Rifles still passes its Phase 1 checks and unlocks both rifles at level 1.
- [ ] High Tech Blades stays at 0 when Blades reaches 75. The next book unlocks both blades at Q1.
- [ ] Test Q1–Q6 for both skills, plus bonus levels, saving and reloading, and saves that are already past the start level.
- [ ] Both books look unread until High Tech level 40, then look read. Players can read them from the inventory and in their hand.
- [ ] Both book-finding bonuses start and stop at the right levels, and don't change the vanilla bonuses.
- [ ] The skill menu shows the new skills clearly, and the developer magazine maxes all three.
- [ ] All four weapons show the correct costs for Q1–Q6, including the second Power Core from Q4 and Legendary Part at Q6.
- [ ] Repairs only use Trinitite, and use a sensible amount.

**Weapons**

- [ ] All remaining Phase 1 checks for Farsight and the Power Scythe pass.
- [ ] Judgement only uses Slugs, only ever loads one, takes about 4 seconds to reload and only hits one enemy. Test this with every allowed mod and perk.
- [ ] Judgement's damage starts falling after about 40 m. Armour piercing helps without making it the best choice against every enemy.
- [ ] The Laser Sword stops regeneration on radiated zombies. Burn kills give XP, and its glow makes stealth harder.
- [ ] The Laser Sword doesn't start or extend bleeding with normal attacks, power attacks, perks, books or mods. It doesn't remove bleeding caused by another player.
- [ ] Other blades still cause bleeding, and the Laser Sword still gets its other Blades perk bonuses.
- [ ] Compare all four weapons with T3 weapons of the same quality, both in and out of their niche. Test with and without perks, mods and special ammo.

**Loot**

- [ ] Components and magazines only appear in the planned containers. They don't need Prototype Engineering or loot stage 185.
- [ ] At Prototype Engineering 9, weapons and Slugs don't drop. They can at 10 if the other checks pass, even though Slugs can't be crafted until 20.
- [ ] At loot stage 184, weapons and Slugs don't drop. They can at 185 if the other checks pass.
- [ ] Weapons only appear in T4 and T5 hardened chests. They're Q1–Q3, empty and never bundled with Slugs.
- [ ] Slugs use a separate roll, and don't appear in army trucks.
- [ ] Chances are close to the planned numbers over a large test. Record the sample size, perks, outfit and loot settings.
- [ ] Vanilla loot drops at its normal rate, and full containers don't often stop our items appearing.
- [ ] On both sides of a biome border, loot uses the biome where the player is standing.
- [ ] In a party, test players with different Prototype Engineering levels. Note whose level is used each time.
- [ ] All loot checks work on a dedicated server, including after players reconnect.
- [ ] High Tech items and Prototype Engineering magazines don't appear in trader stock, quest rewards or infested caches.

**Full playthrough**

- [ ] Starting in a new world, go from finding Trinitite and magazines to crafting each weapon without using spawned items.
- [ ] Unlock the bench, then find a weapon and Slugs through normal loot.
- [ ] Record how long each step takes, and adjust materials, costs and magazine chances if needed. You can use faster leveling and testing commands first, but also do a normal playthrough.
- [ ] There are no console errors in single-player or multiplayer, or on a dedicated server.
- [ ] Test removing the mod from a copy of a save before saying whether it's safe.

## Phases 3–7 (built early)

You asked for Phases 3–7 to be built straight after Phase 2, so the whole weapon set can be tested at once. They don't have their own specs. They follow the [design](../ideas/high-tech-weapons.md) and this spec's patterns. **Nothing in them has been tested in game.** The [mod's README](../../Mods/BinaryNest_Weapons/README.md#phase-37-tests) lists the tests.

**How they're built:**

- **Weapons:** each copies its vanilla base weapon's effect groups, because `Extends` doesn't copy them. Then our changes are applied, and each one is marked with a `High Tech:` comment. A script did this from the vanilla files, and stopped if any change didn't match exactly one value.
- **Skills:** the same pattern as High Tech Rifles and Blades. Each uses its vanilla books, with our effect before both vanilla effects, `Unlocks` pointing at the new skill, the developer magazine and a book-finding bonus. **High Tech Batons** starts at Robotics 50, keeps the Robotics book's vanilla `Unlocks`, and its two book-finding bonuses start at Robotics 100.
- **Costs:** the same as the Phase 2 weapons. Melee weapons use 2 of their T3 parts, ranged weapons use 13, and launchers use 2. Weapons with Power Cores use fewer other parts. Grenades, mines and charges are made in batches from Trinitite, gunpowder and vanilla parts, without Power Cores.
- **Loot:** all 24 weapons share one group. The Slug and both rockets share an ammo group. The three grenades and two mines share an explosives group. Ammo and explosives use `ProbT4Supplies`. Charges are craft-only.

**Choices made while building them:**

| Choice | Why |
| --- | --- |
| **Power Cores:** one weapon of each pair uses them: Gyro Bat, Rocket Hammer, Rail Lance, Reactive Gauntlets, Overload Rod, Coil Pistol, Spool Gun and Concussion Cannon. Both launchers use them. The bow and crossbow don't | Follows recommendation 1. Launchers are "powered weapons and launchers" in the design |
| **Crack, Disrupt and Anchor** are marker buffs that don't do anything yet | New Zombie Types will check for them by name. Grounded isn't built, because it reacts to that mod's shock buff |
| **Knockdowns** use the vanilla `Ragdoll` action, like the Stun Baton's Repulsor mod. They don't treat Infernal, Fused or Bulwark zombies differently yet | Needs testing against Infernals before adding limits |
| **Caustic Charge** poisons everything caught in its blast for 10 seconds, instead of leaving a lingering cloud | Vanilla's lingering area only damages players. A real cloud would need more work |
| **Breaching Charge** is included, with 1,500 block damage in 1.5 m and no extra damage against doors and safes | Decide whether to keep it after testing it against land claims |
| **Bows** start after Bows 75, like the design says | Checked: Bows is full at 75 in V3.4 |
| **Coil Pistol's quietness** uses `NoiseMultiplier` | The silencer mod is commented out in V3.4 |
| **Torsion Bow** draws twice as slowly. It doesn't need extra rules for partial draws | Vanilla already scales arrow damage by how far the bow is drawn |
| **Random stats and mod restrictions** aren't set yet for Phases 3–7 | Part of Stage 6 (balance) |

## Open questions

These can only be answered by playtesting:

- How common are Radiated Mushrooms areas, and how much Trinitite can players mine in an hour?
- How many T4/T5 chests and military containers do wasteland POIs have? Are 35% and the hardened chest amounts right?
- Is 10 magazines too many before the first unlock?
- Is using Power Cores for only one weapon of each type a good choice? Does waiting for both weapons feel fair?
- Is loot stage 185 the right place to start, and are the weapon and Slug chances right?
- Do found Q1–Q3 weapons feel special without making crafting pointless?
- Does Judgement's 450 damage still work once perks, mods and headshots are included?
- Does the name "Power Scythe" still make sense if it doesn't use a Power Core?
