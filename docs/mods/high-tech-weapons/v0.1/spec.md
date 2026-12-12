# High Tech Weapons v0.1: Spec

Exact requirements for v0.1 of [High Tech Weapons](../idea.md): how each system works, the recipes, unlock levels, loot and assets. The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

All quantities, chances and weapon stats are **starting values for playtesting**.

**Goal:** find materials in the wasteland, unlock and build the Prototype Bench, then craft or find every High Tech weapon, plus special ammo, grenades, mines and charges. Every item gets a custom model and icon. Effects and sounds stay vanilla.

**Status:** implementing. The custom models and icons are being made. The [recommendations](#recommendations) are agreed. **Stage 1 passed its main checks in single-player. Stages 2–5 are built and pass the offline checks, but haven't been tested in game.** The [other weapons and explosives](#other-weapons-and-explosives) are built too, so the whole set can be tested together. Stage 6 (balance) comes with full playtesting.

## Scope

### What's in v0.1

- Trinitite, Prototype Components, Trinitite Alloy and Power Cores
- The Prototype Bench and its three add-ons
- Prototype Engineering and its magazines
- All 12 High Tech weapon skills and 24 weapons. The [first four](#first-four-weapons-and-slugs) are specified in detail: **Judgement**, **Farsight**, **Power Scythe** and **Laser Sword**
- High Tech Explosives: both launchers and their rockets, three grenades, two mines and two charges
- Trinitite Slugs and Trinitite Grenade Shells
- Loot for materials, magazines, weapons, ammo, grenades and mines
- Custom models and inventory icons, described in [Assets](#assets)

### Out of scope for v0.1

- Relic building. Prototype Engineering stops at 25, but its unlocks must still work once the [Wasteland Relics](../../wasteland-relics/idea.md) add-on raises it to 35.
- Custom effects and sounds. Use vanilla ones for now. They're in the [backlog](../roadmap.md#later-versions).
- Anything that would need a lot of C#. This version was planned as XML only, but playtesting led to a few changes XML can't make. See [C# in this version](#c-in-this-version).

## Materials

| Item | Internal name | Source | Stack |
| --- | --- | --- | --- |
| **Trinitite** | `resourceTrinitite` | Wasteland rocks and ore | 1,000 |
| **Prototype Components** | `resourcePrototypeComponents` | Wasteland military and hardened chest loot | 50 |
| **Trinitite Alloy** | `resourceTrinititeAlloy` | Crafted | 100 |
| **Power Core** | `resourcePowerCore` | Crafted | 10 |

The raw materials aren't in trader stock, quest rewards or zombie loot. Don't add them to any shared resource groups. Check whether other players can buy items that were sold to a trader. If they can, set `SellableToTrader` to `false` on raw materials, Prototype Engineering magazines and all High Tech items.

There's no vanilla loot list for tech containers such as computers or servers. `zPackLab` is a zombie loot bag, so it can't have raw materials. For now, Components come from military loot and the hardened chests. A custom tech container can come later.

Rules to keep the raw materials wasteland-only:

- No trader stock or quest rewards.
- No radiated zombie drops, because those zombies aren't limited to the wasteland.
- Loot entries use the vanilla biome requirement: `<requirement class="Biome" biomes="wasteland"/>`.
- Don't rely on biome hazards as the only barrier. They depend on the `BiomeProgression` game setting.

Trinitite will probably only appear in newly generated areas of an existing save. Test it in a new world, and mention this in the mod's README if it's true.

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
- **The ore looks like oil shale.** `terrOreTrinitite` uses texture 440, which is vanilla oil shale's (`terrOreOilDeposit`). Only its green map colour and its drops set it apart. Keep this for v0.1, because the boulder already shows where veins are. A better texture is in the [backlog](../roadmap.md#later-versions).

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
| 1 Trinitite Grenade Shell | 5 Trinitite, 10 Gunpowder, 1 Mechanical Parts, 1 Forged Iron | Prototype Bench | Precision Lathe |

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

### Crafting rules

- **Perks:** each weapon keeps its type's vanilla perk tags, so existing builds still work. Launchers, their rockets, grenades and charges use the `perkDemolitionsExpert` tag.
- **Weapon recipes:** High Tech materials plus the matching vanilla weapon parts. Higher qualities cost more materials, so lower ones are still worth making. Q6 also needs Legendary Parts, like vanilla T3. Batons use Stun Baton parts, and launchers use Rocket Launcher parts.
- **Grenade, mine and charge recipes:** craft these in batches, mostly from Trinitite and gunpowder. They don't use Power Cores, so players are less likely to hoard them.
- **Picking up mines:** use the `Mine4` tag, so players need rank 4 of the Infiltrator perk, like the Air Filter Mine.
- **Crafting or finding:** crafting lets players choose a weapon and reach Q6. They can also find some High Tech items by following the [loot rules](#loot-rules).
- **Repairs:** use Trinitite, so there's always a use for it.

## Skills

### Prototype Engineering

Use `craftingPrototype`, with `min_level="0"` and `max_level="25"`.

| Level | Unlocks |
| --- | --- |
| **10** | Prototype Bench, Trinitite Alloy, and the skill check for weapon and Slug loot |
| **15** | Induction Coil |
| **20** | Precision Lathe, Trinitite Slugs and Trinitite Grenade Shells |
| **25** | Core Calibrator and Power Cores |

- **Unlock effects must last to level 100**, such as `level="10,100"`. Otherwise they'd lock again when the Wasteland Relics add-on raises the maximum.
- **Magazine:** create `prototypeSkillMagazine`, based on `masterSkillMagazine`. Give it the tags `prototypeCSM,csm`, set `Unlocks` to `craftingPrototype`, and copy the normal level, XP and bonus level effects from a vanilla magazine.
- **Keep it in wasteland loot only.** Don't put it in vanilla magazine groups, trader stock or quest rewards. The `csm` tag can affect magazine loot settings, so check that Magazine Progress and loot abundance work as expected.
- Include Prototype Engineering and both High Tech weapon skills in `adminSkillMagazine`.

Its magazines are found only in the wasteland. Each one normally gives one level. The main mod has **25 levels**, and the Wasteland Relics add-on raises this to **35**.

Planned levels, including the Wasteland Relics add-on:

| Level | Unlocks | What it lets players make |
| --- | --- | --- |
| **10** | Prototype Bench and the [loot](#loot-rules) skill check | Trinitite Alloy |
| **15** | Induction Coil | Melee weapons that don't use Power Cores |
| **20** | Precision Lathe | Guns, bows and crossbows that don't use Power Cores, plus Trinitite Slugs, Trinitite Grenade Shells, Hailstorm Rockets, Tankbuster Rockets, grenades, mines and charges |
| **25** | Core Calibrator | Power Cores. With the Induction Coil or Precision Lathe, players can now make the rest of the weapons, including launchers. |
| **35** | Relic building (Wasteland Relics add-on only) | Wasteland Relics, using the Core Calibrator |

Except for the Wasteland Relics themselves, weapons, grenades, mines and charges also need their High Tech skill unlock. Alloy, special ammo and Power Core recipes unlock at the levels in the table.

- **Special ammo:** its recipes unlock at level 20 and need the Precision Lathe, but not Power Cores. From level 10, players can also find it through the [loot rules](#loot-rules). If they find Judgement or a launcher before level 20, they can use any matching ammo they find. Crafting gives them a steady supply from level 20.
- **Add-ons:** craft them at the Prototype Bench. They don't need each other or Power Cores, so players can't get stuck.
- **Relic building:** the 10-level gap makes it the long-term goal. Vanilla does something similar with the Crucible: the second-to-last Forge Ahead unlock is at 56, and the Crucible is at 75.
- **Levels 0–9:** the skill starts at 0, so it also needs `min_level="0"`. Otherwise, the bench would only take nine magazines. These levels don't unlock anything, so the first 10 magazines must be reasonably easy to find. If this feels too slow, make early magazines more common or lower the bench level. Keep the loot skill check at the same level as the bench.
- **Magazine supply:** it's up to us whether the Nerd outfit and Intellect Mastery can give an extra level. Players should be able to reach the maximum at a reasonable pace without them.
- **Keep unlocks working past 25:** make every Prototype Engineering unlock effect last to level 100, e.g. `level="10,100"`. If they stopped at the main mod's maximum, they'd lock again when the add-on raised it.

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

Each weapon type has its own High Tech skill, such as **High Tech Rifles**. It uses the same books as the vanilla skill, but stays at **0** until the vanilla skill reaches the level below. The **next** book gives level 1 and unlocks Q1. Other than batons, the start level is the vanilla skill's maximum.

| High Tech skills | Vanilla start level | Q1 unlocks at (in effect) |
| --- | --- | --- |
| Clubs, Sledgehammers, Spears, Knuckles, Blades and Bows (including crossbows) | 75 | 76 |
| Handguns, Shotguns, Rifles, Machine Guns and Explosives (launchers, grenades, mines and charges) | 100 | 101 |
| Batons (uses Robotics books) | 50 | 51 |

High Tech Batons start at 50 because that's when the Stun Baton reaches Q6. The rest of Robotics is for turrets and drones. A Robotics book read at levels 50 to 99 raises both skills.

Every High Tech weapon skill has **40 levels**. The spacing matches the T3 sniper rifle and the steel melee weapons, other than batons, which don't have a steel version. Both weapons of a type unlock together, so players still get to choose.

| Quality | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 |
| --- | --- | --- | --- | --- | --- | --- |
| **High Tech skill level** | 1 | 8 | 16 | 24 | 32 | 40 |

**How books raise the skill:** add our effect straight **before** each vanilla `AddProgressionLevel` effect, and check the vanilla skill's level. For rifles:

```xml
<insertBefore xpath="/items/item[@name='riflesSkillMagazine']/effect_group/triggered_effect[@action='AddProgressionLevel'][@progression_name='craftingRifles']">
	<triggered_effect trigger="onSelfPrimaryActionEnd" action="AddProgressionLevel" progression_name="craftingHighTechRifles" level="1">
		<requirement name="ProgressionLevel" progression_name="craftingRifles" operation="GTE" value="100"/>
	</triggered_effect>
</insertBefore>
```

- **Start at 0:** give all 13 new skills, including Prototype Engineering, `min_level="0"`. Without it, they start at 1 like vanilla crafting skills. The first prototype test showed that this unlocks Q1 from the start. The game only uses `min_level` when it first adds a skill to a player, so changing it later doesn't lower the level in existing saves. It must be right before release.
- **Reaching the start level:** effects run in order, so ours checks the vanilla level before the book raises it. The book that takes a player to Rifles 100 only finishes Rifles. The next one, in effect level 101, unlocks Q1 High Tech rifles. If ours came after the vanilla effect, the book that reaches 100 would unlock Q1 too early.
- **Existing saves:** a player who's already at or past the start level when the mod is added unlocks Q1 with their next book. If the High Tech skill went up alongside the vanilla one, like Expanded Cooking does, a player already at Rifles 100 would need another 100 books.
- **Bonus levels:** this patch also covers the possible extra level from the Nerd outfit or Intellect Mastery. Each weapon book has two vanilla effects, and the patch matches both. If a player one level below the start level gets the bonus, the book reaches the start level and the bonus counts as the next level, so it unlocks Q1.
- **Quality settings:** use `CraftingTier` values 1–5 at levels 8, 16, 24, 32 and 40. Recipes unlock at level 1.
- **Book-finding bonus:** weapon perks make matching books easier to find until the vanilla skill is full. Add a new bonus that runs from then until High Tech level 40, without changing the vanilla checks. This needs 13 additions, because two perks boost Robotics books. The Robotics bonuses start at level 100 and stop at High Tech Batons level 40, so they don't overlap with vanilla. If High Tech Batons reaches 40 first, they never start.
- **Books that look used up:** menus show a book as already read once the skill in its `Unlocks` setting is full. Point each book's `Unlocks` at its High Tech skill, such as `craftingHighTechRifles`. That skill can only fill up after the vanilla one, so the book looks unread until both are full. Outside `ItemClass`'s own setup code, `Unlocks` is only used by menus, so this doesn't affect reading or levels. **Leave the Robotics book as it is:** High Tech Batons can reach 40 at Robotics 90, so pointing it there would make the book look read too early. With the vanilla setting, the book looks read at Robotics 100. By then, a new player will already have High Tech Batons 40. If a player is already past Robotics 60 when the mod is added, the book may look read before High Tech Batons is full. Another mod that changes the same setting could bring the wrong icon back, but books would still work.
- **Skill menu:** put each High Tech skill after its vanilla version. With Prototype Engineering, this adds 13 skills to vanilla's 24. Expanded Cooking adds one more, making 38. Check how the menu looks before adding them all.
- **Developer magazine:** add all 13 skills to `adminSkillMagazine`, so it maxes them too. Expanded Cooking does the same.

### High Tech Explosives

This skill uses Explosives books and stays at 0 until Explosives reaches 100. The next book, in effect level 101, gives level 1. Launchers use the same quality levels as every other High Tech weapon. Grenades, mines and charges don't have quality levels, so they unlock halfway between the launcher upgrades. That gives players something new every 3–4 levels.

| Level | Unlocks |
| --- | --- |
| **1** | Q1 Hailstorm and Tankbuster |
| **4** | Nova Grenade and Punch Mine |
| **8** | Q2 launchers |
| **12** | Stasis Grenade and Arc Mine |
| **16** | Q3 launchers |
| **20** | Siren Grenade |
| **24** | Q4 launchers |
| **28** | Caustic Charge |
| **32** | Q5 launchers |
| **36** | Breaching Charge, if we keep it |
| **40** | Q6 launchers |

Leaving out the Breaching Charge doesn't change any other levels. Unlock effects last to level 40, the skill's maximum.

The launchers' rockets unlock with the Precision Lathe at Prototype Engineering 20, not through this skill.

## Weapons

Each weapon needs its own full `effect_group` and `stats`, because `Extends` doesn't copy them. Test them **without** random stats first. Add comparable T4 random stats before the final balance test, leaving out any that would cancel a drawback.

### Starting values

**Judgement and Farsight:** these need different jobs, so they don't both become "the long-range rifle".

- **Judgement:** full damage only to about 40 m. It pierces armour, but doesn't shoot through several enemies; that's [The Penetrator](../../wasteland-relics/idea.md)'s ability. Start at 450 base damage. The T3 sniper does 100 base damage with regular 7.62 ammo. Counting reloads, that's about **112 damage per second for Judgement and 157 for the sniper**. This is before perks and mods, and uses the listed reload time, so check it in game.
- **Farsight:** start with the damage below. The T3 sniper's damage starts dropping at 80 m, so Farsight's needs to start much further out or it will cancel the bonus.

| Distance | Damage |
| --- | --- |
| Under 10 m | 0.6× |
| 10–30 m | 1× |
| 30–60 m | 1.5× |
| Over 60 m | 2× |

**Starting explosive values:** these are base values to test and adjust.

| Explosive | Enemy damage | Enemy blast radius |
| --- | --- | --- |
| **Hailstorm Rocket** | About 250 each | 3 m |
| **Tankbuster Rocket** | About 2,000 | 2 m |
| **Punch Mine** | About 2,000 | 2 m, with no delay |
| **Nova Grenade** | About 700 | 6 m |

### First four weapons and Slugs

#### Farsight

- Keep the prototype's working distance effects: 0.6× under 10 m, 1× at 10–30 m, 1.5× at 30–60 m and 2× over 60 m.
- Replace its cheap test recipe with the Prototype Bench recipe.
- Finish the [Phase 1 tests](testing.md#2-farsight). The bonuses add to quality and perk bonuses, so test fully upgraded characters before changing the numbers.

#### Judgement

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

#### Power Scythe

- Keep the prototype's working wide swing, 80% damage to other enemies, slower attacks and higher stamina use.
- Finish the [Phase 1 tests](testing.md#3-power-scythe), especially low frame rates, walls and the 80% damage.
- It doesn't use a Power Core, so describe it as a salvaged, motor-assisted blade. Its name is still a working name.

#### Laser Sword

Use `meleeWpnBladeT4LaserSword`. It looks like a converted industrial cutter with a short, flat beam, not a lightsaber. The middle of its grip is in the hand, and its tip is about 0.63 m above it (machete: 0.42 m).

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

### Other weapons and explosives

The other 20 weapons, the rest of the explosives and both rockets were built straight after the first four, as Phases 3–7. They don't have their own specs. They follow the [idea](../idea.md) and the patterns above. **Nothing in them has been tested in game.** The [testing doc](testing.md#phase-37-tests) lists the tests. The choices made while building them are under [Decisions](#choices-made-while-building-the-other-weapons).

**How they're built:**

- **Weapons:** each copies its vanilla base weapon's effect groups, because `Extends` doesn't copy them. Then our changes are applied, and each one is marked with a `High Tech:` comment. A script did this from the vanilla files, and stopped if any change didn't match exactly one value.
- **Skills:** the same pattern as High Tech Rifles and Blades. Each uses its vanilla books, with our effect before both vanilla effects, `Unlocks` pointing at the new skill, the developer magazine and a book-finding bonus. **High Tech Batons** starts at Robotics 50, keeps the Robotics book's vanilla `Unlocks`, and its two book-finding bonuses start at Robotics 100.
- **Costs:** the same as the Phase 2 weapons. Melee weapons use 2 of their T3 parts, ranged weapons use 13, and launchers use 2. Weapons with Power Cores use fewer other parts. Grenades, mines and charges are made in batches from Trinitite, gunpowder and vanilla parts, without Power Cores.
- **Loot:** all 24 weapons share one group. The Slug, the Trinitite Grenade Shell and both rockets share an ammo group. The three grenades and two mines share an explosives group. Ammo and explosives use `ProbT4Supplies`. Charges are craft-only.

#### FBI Tactical Shotgun

The FBI Tactical Shotgun replaces the Concussion Cannon, based on Ekalb's idea. It changes from a double-barrelled shotgun to a pump-action shotgun with a grenade barrel.

- **Name:** FBI Tactical Shotgun, with the internal name `gunShotgunT4FBITacticalShotgun`.
- **Look:** an all-black tactical pump-action shotgun, with a narrow shotgun barrel on top and a wider grenade barrel below it, like a rifle with a grenade attachment. It still uses a Power Core, so it keeps a small Power Core window.
- **Normal shells:** it loads vanilla shotgun shells, slugs and breaching slugs, but holds only 4, half as many as a vanilla pump shotgun, to limit how many knockdowns it can do in a row. Hits within 8 m knock zombies down, as before.
- **Trinitite Grenade Shell:** a special round, fired as a real grenade. It falls as it flies, and explodes on the first block, zombie or player it hits. It holds only one at a time, and each one wears the shotgun out at twice the normal rate.

| Stat | Normal shells | Trinitite Grenade Shell |
| --- | --- | --- |
| Magazine | 4, half the pump shotgun's 8 | 1 |
| Damage | The pump shotgun's, with the High Tech changes | About 700 to a zombie it hits directly: 380 or more from the shell, which rises with quality and Boomstick, and about 270 from the blast. Others within 3 m take up to 300, less further out. The vanilla Contact Grenade does 341 in 5 m |
| Block damage | The pump shotgun's | 10 in 2 m, so it doesn't dig into bases |
| Knockdown | Every hit within 8 m (`Ragdoll`, 1.5 seconds) | The blast knocks zombies down |
| Range | Full damage to 8 m, maximum 20 m | Fired at 30 m/s. Held level it lands about 17 m away, and aimed about 12° up it reaches about 40 m |
| Wear | Normal | Twice the normal rate |
| Ammo | `ammoShotgunShell`, `ammoShotgunSlug`, `ammoShotgunBreachingSlug` | `ammoTrinititeGrenadeShell` |

**How it's built:**

- **Base weapon:** `Extends` `gunShotgunT2PumpShotgun`, with its effect groups copied, as for the other weapons. It keeps the knockdown effect, short range, slow reload and Power Core recipe. Its damage offset goes from the pump shotgun's 5 to 10, like the other shotguns' High Tech bonus. The recipe still uses double barrel parts, because the vanilla pump shotgun is made from them too.
- **Magazine:** `MagazineSize` is 4, and `ammoTrinititeGrenadeShell` is added to the end of the pump shotgun's `Magazine_items`. It has no stats block, and it drops the pump shotgun's `modGunShotgunTubeExtenderMagazine` tag, so neither random stats nor magazine mods can change the magazine.
- **The shell's own effect group:** the game applies a loaded round's effects to the gun and sends it the gun's events. We checked this in `ItemValue.ModifyValue` and `ItemValue.FireEvent`. The round's effects are applied first and the gun's after, so the gun's `base_set` values win over the round's. The shell changes the gun's values with `perc_add` instead:
  - `MagazineSize` `perc_add` -0.75, so the gun's 4 becomes 1. This depends on the magazine staying at 4
  - `RoundRayCount` `base_set` 1, like a slug, so it makes one blast instead of one per pellet. The gun doesn't set this
  - `DegradationPerUse` `perc_add` 1, so it wears the gun twice as fast. Normal shells still wear it at the normal rate
  - `EntityPenetrationCount` `base_set` 0, so it only hits one zombie
- **Firing the grenade:** this part is [C#](#c-in-this-version), because in XML one gun action can fire bullets or projectiles, but not both.
- **Switching ammo:** vanilla unloads the current shells when the player switches ammo type, so firing a grenade shell takes a reload each way. That's part of the cost.
- **No headshot bonus:** the shell cancels it with `HeadshotDamageModifier` `perc_add` -1.5. Otherwise a direct hit on the head would do about 4 times the shell's damage.
- **Knockdown:** it stays on the gun, so it also triggers when a grenade shell hits within 8 m. The blast would knock the zombie down anyway.
- **Model:** built from round parts like a real tactical pump shotgun, in `assets_guns.py`. It copies the vanilla pump shotgun's layout, whose origin is ahead of the trigger: the trigger is at -0.155 m, the pump at 0.13 to 0.3 m and the muzzle at 0.444 m, against vanilla's 0.442 m.

**Limits and checks:**

- **The blast** uses the timed charge's explosion effect (particle 21). It's credited to the player, like a rocket.
- **It hurts the player** within 3 m of where it lands.
- **Magazine size:** check that a grenade shell loads one at a time and normal shells load 4. If anything else ever changes the gun's magazine, change the shell's `perc_add` to match.
- **One muzzle:** the game uses one `Muzzle` per gun, so both kinds of shot flash from the top barrel.
- **Balance:** four knockdown shots in a row is still twice the old two. Watch the [knockdown limits](#special-zombie-effects), and add a chance or cooldown if zombies can be kept down too easily.

### Ammo

- High Tech weapons use vanilla ammo of the matching type, except Judgement and the launchers. The FBI Tactical Shotgun also loads Trinitite Grenade Shells. Recipes for their ammo unlock at Prototype Engineering 20. It's crafted at the Prototype Bench with the Precision Lathe, and doesn't use Power Cores. Players can also find it by following the [loot rules](#loot-rules).
- **Hailstorm Rocket and Tankbuster Rocket:** each launcher only uses its own rocket. Base damage and blast size are set on the rocket, so sharing rockets would blur the launchers' roles.

### Special zombie effects

- **Cauterise:** use one of the vanilla `buffRadiatedRegenBlock` buffs, so it also works on vanilla radiated zombies.
- **Separate mods:** this mod adds the Crack, Disrupt and Anchor buffs, and New Zombie Types checks for them by name. Grounded reacts to New Zombie Types' shock buff. It must not cause errors if that mod isn't installed. Test High Tech Weapons with and without New Zombie Types.
- **`blunt` tag:** all High Tech clubs, sledgehammers and knuckles need this tag, like the vanilla steel versions, so they work against shells.
- **Knockdown:** the 23 vanilla entity classes with 75% knockdown resistance are all Infernals. Test the `Ragdoll` action on the Seismic Hammer and FBI Tactical Shotgun. The Stun Baton already uses it with the Repulsor mod. Use a shorter effect on Infernal and Fused zombies, and a separate limit on Bulwarks. Players mustn't be able to keep zombies down forever.
- **Stun:** test the Hydraulic Gauntlets separately, because they use stun instead of knockdown.

## Loot

### Loot rules

High Tech weapons, special ammo, grenades and mines only appear in loot when **all three** checks pass:

| Check | Rule |
| --- | --- |
| **Place** | Wasteland only. The game checks where the player opening the container is standing, not where the container is |
| **Skill** | The player has reached the Prototype Engineering level that unlocks the Prototype Bench (start with level 10) |
| **Loot stage** | New `ProbT4` tables, starting around loot stage 185. Weapons use `ProbT4`. Special ammo uses `ProbT4Supplies`, so it can be more common. The phase that adds grenades and mines will decide which table they use |

Vanilla's `ProbT3` table starts at loot stage 146 and reaches its maximum at 184. Our tables start after that. The wasteland and high-tier POIs raise loot stage. Without other bonuses, players reach 185 at about level 47 in a wasteland T5 POI, or level 55 outside POIs. Check this in game, and don't rely on loot stage alone.

A loot entry could look like this. The group and skill names are placeholders:

```xml
<item group="groupWeaponsT4" loot_prob_template="ProbT4" force_prob="true">
	<requirement class="Biome" biomes="wasteland"/>
	<requirement class="Progression" name="craftingPrototype" operation="GTE" value="10"/>
</item>
```

**Use `force_prob="true"` on every entry with a chance.** The groups we're adding to use `count="all"`. Without this setting, they ignore the chance and drop the item every time once its requirements pass. Nothing's been tested in game yet. [How the loot code works](#how-the-loot-code-works) explains the rest.

- **Ammo is separate:** Judgement and the launchers are always found empty and never come bundled with ammo. Special ammo has its own loot rolls, so players have to find or craft it. Both can still appear in the same container by chance. Vanilla's loot code sets a gun's loaded rounds (`Meta`) to 0, so this shouldn't need extra code. Check that found weapons are empty in game.
- **Where they drop:** put weapons, special ammo, grenades and mines only in a few places, such as the main loot in tough wasteland POIs and some military containers. Keep them out of general loot groups.
- **Traders and quests:** High Tech weapons, ammo, explosives and Prototype Engineering magazines aren't in trader stock or quest rewards. Vanilla weapon books keep their normal loot, trader and quest sources. Traders use a separate stage system, so the loot checks don't cover them. Raw materials follow the [same rule](#materials).
- **Skill check:** it checks that the player has unlocked the bench, not that they've built or used it. The vanilla workbench unlocks at Workstations level 10 out of 75, which is too early to use for this tier.
- **Don't use a `CVar` requirement** to track whether a player has built the bench. A vanilla comment says it doesn't work on servers.
- **Already opened containers:** loot is created when a container is first opened. Unlocking the bench later doesn't add anything to it. If it respawns, the new loot should use the player's current skill level.
- **Trading:** these rules only control drops. Players can still give items to someone who hasn't unlocked the bench.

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

## Assets

v0.1 replaces the placeholder models and icons below with custom ones. The models are now in the game, in the [model bundle](#model-bundle). Every item has a custom icon. Most effects and all sounds stay vanilla, and custom ones are in the [roadmap's backlog](../roadmap.md#later-versions). Draft models of every item and block below, except the magazine and the terrain ore, are in [art/drafts/high-tech-models](../../../../art/drafts/high-tech-models/). Icons and models follow the [art guide](../../../guides/art-guide.md).

### Items

Each item uses the model of the vanilla item it `Extends`, and a tinted vanilla icon. Tints are RGB values on `CustomIconTint`.

| Item | Internal name | Model from | Icon | Tint |
| --- | --- | --- | --- | --- |
| Trinitite | `resourceTrinitite` | `resourcePotassiumNitratePowder` | `resourceRawDiamond` | 110,220,160 |
| Prototype Components | `resourcePrototypeComponents` | `resourceElectricParts` | `resourceElectricParts` | 110,220,160 |
| Trinitite Alloy | `resourceTrinititeAlloy` | `resourcePotassiumNitratePowder` | `resourceForgedSteel` | 110,220,160 |
| Power Core | `resourcePowerCore` | `resourceElectricParts` | `carBattery` | 110,220,160 |
| Induction Coil | `toolInductionCoil` | `toolCookingPot` (sack model) | `resourceElectricParts` | 255,170,60 |
| Precision Lathe | `toolPrecisionLathe` | `toolInductionCoil` (sack model) | `toolAnvil` | 110,220,160 |
| Core Calibrator | `toolCoreCalibrator` | `toolInductionCoil` (sack model) | `carBattery` | 80,160,255 |
| Prototype Engineering magazine | `prototypeSkillMagazine` | `masterSkillMagazine` | `bookForgeAhead` | 110,220,160 |
| Trinitite Slug | `ammoTrinititeSlug` | `ammo762mmBulletBall` | `ammo762mmBulletAP` | 110,220,160 |
| Hailstorm Rocket | `ammoRocketT4Hailstorm` | `ammoRocketHE` | `ammoRocketHE` | 255,170,60 |
| Tankbuster Rocket | `ammoRocketT4Tankbuster` | `ammoRocketHE` | `ammoRocketHE` | 255,110,90 |
| Trinitite Grenade Shell | `ammoTrinititeGrenadeShell` | `ammoShotgunSlug` | `ammoShotgunSlug` | 110,220,160 |
| Skullbreaker | `meleeWpnClubT4Skullbreaker` | `meleeWpnClubT3SteelClub` | Same as model | 200,200,255 |
| Gyro Bat | `meleeWpnClubT4GyroBat` | `meleeWpnClubT3SteelClub` | Same as model | 255,170,60 |
| Seismic Hammer | `meleeWpnSledgeT4SeismicHammer` | `meleeWpnSledgeT3SteelSledgehammer` | Same as model | 110,220,160 |
| Rocket Hammer | `meleeWpnSledgeT4RocketHammer` | `meleeWpnSledgeT3SteelSledgehammer` | Same as model | 255,110,90 |
| Rail Lance | `meleeWpnSpearT4RailLance` | `meleeWpnSpearT3SteelSpear` | Same as model | 80,160,255 |
| Stasis Pike | `meleeWpnSpearT4StasisPike` | `meleeWpnSpearT3SteelSpear` | Same as model | 160,120,255 |
| Hydraulic Gauntlets | `meleeWpnKnucklesT4HydraulicGauntlets` | `meleeWpnKnucklesT3SteelKnuckles` | Same as model | 255,170,60 |
| Reactive Gauntlets | `meleeWpnKnucklesT4ReactiveGauntlets` | `meleeWpnKnucklesT3SteelKnuckles` | Same as model | 80,160,255 |
| Arc Baton | `meleeWpnBatonT4ArcBaton` | `meleeWpnBatonT2StunBaton` | Same as model | 110,220,160 |
| Overload Rod | `meleeWpnBatonT4OverloadRod` | `meleeWpnBatonT2StunBaton` | Same as model | 255,110,90 |
| Power Scythe | `meleeWpnBladeT4PowerScythe` | `meleeWpnBladeT3Machete` | Same as model | 110,220,160 |
| Laser Sword | `meleeWpnBladeT4LaserSword` | `meleeWpnBladeT3Machete` | Same as model | 255,110,90 |
| Torsion Bow | `gunBowT4TorsionBow` | `gunBowT3CompoundBow` | Same as model | 200,200,255 |
| Volley Crossbow | `gunBowT4VolleyCrossbow` | `gunBowT3CompoundCrossbow` | Same as model | 110,220,160 |
| Coil Pistol | `gunHandgunT4CoilPistol` | `gunHandgunT3DesertVulture` | Same as model | 110,220,160 |
| Flechette SMG | `gunHandgunT4FlechetteSMG` | `gunHandgunT3SMG5` | Same as model | 255,110,90 |
| Spool Gun | `gunMGT4SpoolGun` | `gunMGT3M60` | Same as model | 255,170,60 |
| Burst Carbine | `gunMGT4BurstCarbine` | `gunMGT2TacticalAR` | Same as model | 80,160,255 |
| Judgement | `gunRifleT4Judgement` | `gunRifleT3SniperRifle` | Same as model | 255,170,60 |
| Farsight | `gunRifleT4Farsight` | `gunRifleT3SniperRifle` | Same as model | 110,220,160 |
| Scorcher | `gunShotgunT4Scorcher` | `gunShotgunT3AutoShotgun` | Same as model | 255,110,90 |
| FBI Tactical Shotgun | `gunShotgunT4FBITacticalShotgun` | `gunShotgunT2PumpShotgun` | Same as model | 255,170,60 |
| Hailstorm | `gunExplosivesT4Hailstorm` | `gunExplosivesT3RocketLauncher` | Same as model | 255,170,60 |
| Tankbuster | `gunExplosivesT4Tankbuster` | `gunExplosivesT3RocketLauncher` | Same as model | 255,110,90 |
| Siren Grenade | `thrownGrenadeT4Siren` | `thrownGrenade` | Same as model | 110,220,160 |
| Stasis Grenade | `thrownGrenadeT4Stasis` | `thrownGrenadeContact` | Same as model | 160,120,255 |
| Nova Grenade | `thrownGrenadeT4Nova` | `thrownGrenadeContact` | Same as model | 255,170,60 |
| Caustic Charge | `thrownChargeT4Caustic` | `thrownTimedCharge` | Same as model | 160,255,80 |
| Breaching Charge | `thrownChargeT4Breaching` | `thrownTimedCharge` | Same as model | 255,110,90 |

### Blocks

| Block | Internal name | Placeholder | Tint |
| --- | --- | --- | --- |
| Prototype Bench | `prototypeBench` | Extends `workbench`, so its add-ons don't show on it | 110,220,160 |
| Trinitite boulder | `oreTrinititeBoulder` | Vanilla lead ore boulder model (`oreLeadBoulderPrefab`) | 110,220,160 |
| Trinitite ore | `terrOreTrinitite` | Terrain texture 440, vanilla oil shale's. Green map colour 110,220,160 | None |
| Arc Mine | `mineT4Arc` | Extends `mineAirFilter` | 110,220,160 |
| Punch Mine | `mineT4Punch` | Extends `mineAirFilter` | 255,110,90 |

### Custom models and icons

These replace the placeholders above:

- **Models:** finish a custom model for every weapon, explosive, ammo item and material, plus the bench, its add-ons, the Trinitite boulder and both mines. Fit each weapon to its vanilla base weapon's animations and attachment points, so the vanilla animations still work. Export them through Unity to a `.unity3d` bundle in `Resources/`, and point each item and block at its prefab.
- **Bench add-ons:** the bench model shows each add-on when it's in its slot, like the Expanded Cooking stations.
- **Icons:** a custom inventory icon for every item, matching its model, in `UIAtlases/ItemIconAtlas/` and named after the item. The Prototype Engineering magazine gets its own cover. Remove the `CustomIcon` and `CustomIconTint` placeholders.
- **Trinitite ore:** keeps texture 440 in v0.1. A better texture is in the [roadmap's backlog](../roadmap.md#later-versions).
- **Multiplayer:** the mod now ships an asset bundle, so clients need it installed too, not just the server.

### Model bundle

The approved drafts are built into `Resources/binarynesthightech.unity3d`, with one prefab per item or block, named after it.

- **Pipeline:** [export_high_tech_assets.py](../../../../art/drafts/high-tech-models/export_high_tech_assets.py) joins each model, bakes base colour, metallic and smoothness, normal and glow maps, and writes an FBX to `unity/BinaryNestModAssets/Assets/HighTech/Source`. Then `HighTechBundleBuilder.cs` makes the prefabs, builds the bundle, checks it and copies it into the mod.
- **Weapons and explosives** use `Meshfile`, so the model is used in the hand and when dropped. Each prefab copies its vanilla base's layout, as described in the [art guide](../../../guides/art-guide.md#held-weapons-in-unity). Their `TintColor` is white, because any other tint colours the model's own textures.
- **Materials, add-ons, Slugs and rockets** use `DropMeshfile`. They keep the vanilla held sack, like vanilla resources, and the rockets keep the vanilla projectile with its smoke trail.
- **Blocks:** both mines, the Trinitite boulder and the Prototype Bench use `Model`. The bench has hidden slots `1`, `2` and `3`, holding the Induction Coil, Precision Lathe and Core Calibrator in `ToolNames` order. The bench and boulder lose their `TintColor`, which only tinted the vanilla models.
- **Gauntlets:** worn on both hands, though only the right one attacks. Each is a slim shell over the back of the hand with a short cuff and one strap round the fingers. The palm side is open because it's what the wearer sees in first person. The left hand uses a mirrored `...GauntletsLeft` prefab, added with `AddPart`. Vanilla knuckles also move it between first and third person from the item, but the game sends that event to the player's armor instead when any is worn, so we do it from `playerMale` in `entityclasses.xml`.
- **Arc Baton length:** 45 cm above the hand, like the vanilla pipe baton (46 cm). Only about 32 cm fits on screen in first person, so the tip is out of view until you swing.
- **Fitting changes:** after the first playtest, the Laser Sword is 30% shorter overall and its grip moved into the hand. The Power Scythe is 10% smaller, and is held by a cloth grip above its lower handle instead of at the foot of the pole. The Gyro Bat is 20% longer above its gyro. The Arc Baton, Overload Rod and Skullbreaker are held at the middle of their grips. The sledgehammers' grip moves up the shaft to match the vanilla sledgehammer, and the boulder is scaled down to 1.1 m across, like the vanilla ore boulders.
- **Gun fitting:** each gun uses the pose of the vanilla gun it extends, and each pose holds the grip in a different place. `GripShifts` in `HighTechBundleBuilder.cs` moves each model so its grip meets the right hand. A sight has to sit on the pose's aim line, which is 111 mm above the grip for the Flechette SMG and 140 mm for the Burst Carbine. The sniper rifle's line drops 35 mm per metre towards the muzzle, the pump shotgun's rises 42 mm per metre, and the rocket launcher's runs 94 mm to the left of the tube and 112 mm above its middle. Sight glass uses a separate see-through shader (`OpticGlass.shader`).
- **Not done yet:** stencil lettering is left out of the game models, because text geometry doubles the triangle count, and should be baked into the textures. There are no LODs and no weapon animators, so magazines and bolts don't move. Glow is capped at 3, because the game's emission is much brighter than Blender's previews.

### Effects

- **Effects:** use vanilla particle effects in every phase before Phase 9, and make only a few of our own.
- **Vanilla:** guns keep their base weapon's muzzle flash, and the Coil Pistol uses the silencer's. Explosives and rockets choose from about 50 vanilla explosions with `Explosion.ParticleIndex`. Buffs attach `p_onFire` (Scorcher, Laser Sword), `p_electric_shock` (Arc Baton, Arc Mine) and `p_bleeding` (Flechette SMG). The Caustic Charge uses the lingering cloud at index 7.
- **Custom:** a stasis burst for the Stasis Grenade and Stasis Pike, and a ground shockwave for the Seismic Hammer, the Reactive Gauntlets and possibly the FBI Tactical Shotgun. Until those exist, use a small vanilla dust explosion for the shockwave. The Laser Sword blade needs an animated glowing material rather than particles.
- **Optional:** markers on zombies hit by Crack, Disrupt or Anchor, so other players can see them. They only matter with New Zombie Types.
- **Test first:** whether a buff can attach a particle from our bundle with `particle="#@modfolder:Resources/<bundle>.unity3d?<prefab>"`, which vanilla has no example of. Also test whether an explosion can use a custom particle without C#. If it can't, attach the stasis burst to the zombies it hits.

### Sounds

Each item keeps its vanilla base item's sounds. There are no custom sounds in v0.1.

## Files touched

Keep everything in [`Mods/BinaryNest_Weapons`](../../../../Mods/BinaryNest_Weapons/README.md). Use `BN` in shared group, buff and tag names to avoid conflicts with other mods.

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
| `ModInfo.xml` and `README.md` | Version, contents, and install and save warnings |
| [Testing doc](testing.md) | New testing steps and results |

- Every recipe players unlock needs the `learnable` tag. Its name must match its unlock effect and its skill's menu entry.
- Keep `gunRifleT4Farsight`, `meleeWpnBladeT4PowerScythe` and `craftingHighTechRifles` as they are, so existing test items and skill levels aren't lost. Still use a new world to test the starting levels and Trinitite.
- Update the checker to cover biomes, loot and XUi files. Every XPath must match the expected number of vanilla entries. Check that every item, recipe, skill, loot group and localisation name exists. Make deliberate mistakes to confirm each new check fails when it should.

### Game systems involved

- `items.xml`: materials, bench add-ons, Prototype Engineering magazines, High Tech ammo, weapons, grenades and charges. It also adds our effects to the 12 vanilla weapon books and the developer magazine, and points `Unlocks` at the High Tech skill for every weapon book except Robotics.
- `blocks.xml`: Trinitite rocks and ore, the Prototype Bench and mines.
- `biomes.xml`: Trinitite in the wasteland.
- `recipes.xml`: materials, the bench, add-ons, ammo, weapons and explosives.
- `XUi_InGame/`: the Prototype Bench window.
- `progression.xml`: Prototype Engineering, the 12 High Tech weapon skills and the 13 book-finding bonuses.
- `loot.xml`: wasteland-only Prototype Components and magazines, plus the `ProbT4` and `ProbT4Supplies` tables, a Q1–Q3 quality table, and loot groups for weapons, special ammo, grenades and mines.
- `buffs.xml`: charge, slow, burn, shock, stun, caustic and other effects, including Crack, Disrupt and Anchor.
- `item_modifiers.xml`: check which mods fit each weapon.
- `Localization.csv`: names, and descriptions that explain the strength and drawback of each weapon and explosive. The skill and book descriptions explain when each High Tech skill starts.
- **Code:** XML first. All the Phase 1 prototypes work in XML. Siren Grenades can't lure zombies that are already chasing a player without C#. If we use C#, follow the [C# modding guide](../../../guides/csharp-modding.md).

## Build plan

### Phases

**How it was built:** v0.1 covers Phases 1–7 of the plan below. This spec was first written for Phase 2, the first complete path through the mod: the materials, the bench, Prototype Engineering, both rifles, both blades and Slugs. Phase 2 originally left out the other weapons, skills, ammo, grenades, mines and charges, and kept the Volley Crossbow, Siren Grenade and Arc Mine as creative menu prototypes with no recipes or loot. Phases 3–7 were then built straight after it, so the whole weapon set can be tested at once.

There are 12 weapon types and 24 High Tech weapons, plus 7 grenades, mines and charges. That makes 31 High Tech items, not counting ammo. The 13 Wasteland Relics, including both a bow and a crossbow, bring the total to 44. Models, animations and sounds will probably take more work than the XML, so start with placeholders.

1. **Phase 1, prototypes** (built in [`BinaryNest_Weapons`](../../../../Mods/BinaryNest_Weapons/README.md), main ideas confirmed in game, some detailed checks left)**:** test Farsight, the Power Scythe, the Volley Crossbow, the Siren Grenade and the Arc Mine using debug-spawned items. Change any design that doesn't work. Also make a basic High Tech Rifles skill to test reading Rifles books at the vanilla limit. **This works in game**, so we can keep the skill plan. The book icon fix, the Q2 unlock at level 8, and saving and reloading work too.
2. **Phase 2, first complete path** (this spec, Stages 1–5 built, Stage 1 tested in single-player)**:** the materials, Prototype Bench, Prototype Engineering, both rifles and both blades, along with their loot rules. Finish High Tech Rifles and High Tech Blades, which cover the 100 and 75 start levels, and run all the skill tests on them. In phases 3 and 4, add the High Tech skills for those weapons. Test the level 50 start with batons in Phase 3. High Tech Explosives is added in Phase 5. Test each Prototype Engineering unlock in order. Check that special ammo recipes stay locked until level 20 and need the Precision Lathe, that Trinitite Slugs can drop from level 10 when the other loot checks pass, and that players can craft every add-on. Include the Precision Lathe, Induction Coil, Core Calibrator and Trinitite Slugs. Test it from finding Trinitite to crafting a weapon, and from unlocking the bench to finding a weapon. Test the skill check on a dedicated server before adding more loot. Add later weapons, special ammo, grenades and mines to loot in the phase that adds them.
3. **Phase 3, other melee weapons** (built, not tested)**:** clubs, sledgehammers, spears, knuckles and batons.
4. **Phase 4, other ranged weapons** (built, not tested)**:** the bow, crossbow, pistols, machine guns and shotguns.
5. **Phase 5, grenades and mines** (built, not tested)**:** add the High Tech Explosives skill and its grenade and mine unlocks. Finish the Siren Grenade and Arc Mine, then add the Stasis Grenade, Nova Grenade and Punch Mine.
6. **Phase 6, charges** (built, not tested. The Caustic Charge poisons what's in its blast instead of leaving a cloud, and the Breaching Charge is included until it's tested against land claims)**:** prototype the Caustic Charge's cloud. Test the Breaching Charge, then decide whether to include it. Add the charge unlocks to High Tech Explosives.
7. **Phase 7, launchers** (built, not tested)**:** prototype Hailstorm's reload, then finish both launchers and their rockets. Add the launcher unlocks and quality levels to High Tech Explosives, and unlock the rockets at Prototype Engineering 20.
8. **Phase 8, balance** (Stage 6 of this spec)**:** compare every weapon with T3 in and out of its niche, including perks, mods, ammo types and multiplayer. Test explosives for damage to bases, crafting cost, perks and multiplayer. Check loot stages and drop rates, and make sure crafting is still worthwhile. Add each special zombie effect when its weapon or explosive is built, but test it on vanilla zombies or a simple test zombie so this mod doesn't have to wait for New Zombie Types. Once that mod is ready, test them together.
9. **Phase 9, custom assets:** replace the placeholder models, effects and sounds. Custom models and icons are now part of v0.1, and custom effects and sounds are in the [roadmap's backlog](../roadmap.md#later-versions).

Wasteland Relics have [their own plan](../../wasteland-relics/idea.md#plan).

### Build and test stages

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

**Stage 1 tests the approaches we're least sure about.** If one doesn't work, change the design before building more around it:

| Problem | Fallback |
| --- | --- |
| Trinitite boulders don't appear as blocks | Put them in a small prefab, like vanilla ore boulders |
| A loot check doesn't work on a dedicated server | Don't release High Tech loot yet. Keep weapons craft-only while we find another approach |
| The bleeding fix doesn't work | Redesign this drawback, or drop it. Keep the Blades perk bonuses |

## Technical findings

### Vanilla reference

Checked against the V3.4.0 (b10) game files.

- **Tier name:** use T4 in item names (e.g. `gunRifleT4...`) and "High Tech" in game.
- **Vanilla tiers are uneven:** most melee weapons have T0, T1 and T3, so High Tech is their fourth tier. Most guns have T0 to T3, so it's their fifth.
- **Copying vanilla items:** `Extends` copies properties but not `effect_group` or `stats`, so each weapon needs its full set of effects. Leave out `stats` in prototypes, so random bonuses don't affect the results.
- **Batons stop at T2:** `meleeWpnBatonT3PlasmaBaton` is only an empty, commented-out entry. Balance the High Tech batons against the steel melee weapons, not against the Stun Baton.
- **Armour is uncommon:** only four base zombies set their own armour: Utility Worker and Biker (20), Soldier (50) and Demolisher (60). Variants can inherit it. Insect and bee swarms have their own high resistance. Ignoring armour can be a bonus, but not a weapon's main strength. Being poor against armour isn't enough of a drawback. This will still be true with [New Zombie Types](../../new-zombies/idea.md), because Glassbacks will be uncommon.
- **Explosives mostly focus on blast damage:** that's why most of ours do something different. These are base values, before perks and launcher quality.

| Vanilla explosive | Enemy damage | Enemy blast radius | Block damage |
| --- | --- | --- | --- |
| Grenade / Contact Grenade | 341 | 5 m | 10 |
| Dynamite | 550 | 6 m | 3,000 |
| Timed Charge | 800 | 1.2 m | 110, with bonuses against some targets |
| Air Filter Mine | 690 | 5 m (seems to be inherited) | 10 (seems to be inherited) |
| HE Rocket | 420 | 4 m | 2,500 |
| Frag Rocket | 730 | 6 m | 10 |

### Prototypes and technical checks

| Feature | What vanilla already has | What to check |
| --- | --- | --- |
| **Farsight** | `TargetRange` is used within 3 m for armour and dismemberment, but the code has no distance limit. Guns set the target before they work out damage, so XML should work. The bonus adds to quality and perk bonuses instead of multiplying them. | **Confirmed in game:** damage changes with distance in XML, so this doesn't need C#. Record the damage at each distance, and check headshots and switching between close and far targets. |
| **Power Scythe** | `SwingDegrees`, `IsHorizontalSwing` and graze settings. `GrazeDamagePercentage` sets the damage to other enemies in the sweep. It defaults to 10%, and no vanilla weapon changes it. The steel club sweeps 120° horizontally. | **Confirmed in game:** one swing can do useful damage to several enemies. Check the 80% damage, low frame rates, walls and how the swing feels. |
| **Volley Crossbow** | Crossbows use the `Launcher` class. A vanilla comment says `BurstRoundCount` fires that many projectiles at once. The Nailgun uses the same class and holds 10 rounds. Each shot uses `BurstRoundCount` bolts, but the code only checks that at least one is loaded. Guns also use it for burst fire, so a fixed value of 3 leaves two shots waiting after each volley. Launchers don't clear the burst when they reload. **Found in game:** three bolts fire at once, but empty clicks don't reload, R is unreliable and it can fire by itself. The fix uses 3 only when three bolts are loaded, with a very short buff to launch them all. **Confirmed in game:** this fixes the trigger and reload problems. | Do one or two bolts fire one at a time, with no free bolts? Check the spread, reload speed, loaded bolts and multiplayer. |
| **Reactive Gauntlets** | `onOtherAttackedSelf` triggers when you're attacked. | Do blocked or harmless hits build charge? Does charge reset properly when switching weapons? |
| **Laser Sword** | Burn and radiated regeneration-blocking buffs. Deep Cuts applies bleeding to any weapon with the `perkDeepCuts` tag, even at rank 0. | Do the buffs work together, and do burn kills give XP? Does the `bnNoBleed` fix stop Deep Cuts, Agility Mastery and Perception Mastery bleeding with this sword, without changing other blades or removing another player's bleeding? Does its glow affect stealth? |
| **Overload Rod** | Counters on the target, such as the one used for bleeding. | Does the burst give kill XP, and do counters work in multiplayer? |
| **Siren Grenade** | Rocks and snowballs have 25 m and 15 m distraction radius settings, but aren't timed bombs. Vanilla comments say timed fuses have a 6-second maximum, but the code has no limit. The lure AI won't start if a zombie already has a target, and distractions skip sleeping zombies. The game ignores noise from thrown items with `ThrowableDecoy`, so making it noisier won't help. | **Confirmed in game:** it lures zombies that aren't chasing the player, so the ambush version doesn't need C#. Do lured zombies arrive in time, and is 10 seconds right? Luring zombies already chasing the player needs C# or a different design. |
| **Arc Mine** | No vanilla block blast uses the `Buff` setting. But mines read it with the same code as item explosions, and the blast code applies it to anything it hits that survives, so XML should work. | **Confirmed in game:** the blast shocks a group, so this doesn't need C#. Damage was a little too high, so blast damage is now 40 instead of 60. Check that it feels right, then test different zombie types and the effect on players. |
| **Caustic Charge** | `ParticleIndex` 7 has a lingering area, used with `buffRadiationPool`. That buff's damage only affects players. | Does the area work with a placed charge, and can our own buff damage zombies and players? Who gets kill XP? |
| **Knockdown and `Ragdoll`** | Infernals resist the knockdown buffs. The Stun Baton's Repulsor effect uses the `Ragdoll` action. | Does `Ragdoll` get around their resistance? Can it be shorter for Infernal, Fused and Bulwark zombies? Can players keep them down forever? |
| **Crack, Disrupt and Anchor** | Vanilla buffs can turn other effects off, such as radiated regeneration. | Do they turn abilities off and back on reliably, including in multiplayer? Does Anchor stop leaping without breaking movement? |
| **Cauterise** | Vanilla already has buffs that block radiated regeneration. | Does it work on radiated zombies and Knitters from every weapon that uses it, including the Caustic Charge's cloud? |
| **Grounded** | `onOtherAttackedSelf` triggers when you're attacked. | Can shock damage be reduced and turned into charge, without Livewire's shock counting twice? |
| **Hailstorm** | The Nailgun uses the `Launcher` class and holds 10 rounds. The Rocket Launcher holds one. | Reloading, firing speed, and how the loaded rockets look. |
| **Mine spacing** | A vanilla comment says mines destroyed by an explosion have only a 33% chance to go off. | How far apart should High Tech mines be? Explain this in their descriptions if needed. |
| **Reading books at the vanilla limit** | **Confirmed in game:** books still raise High Tech Rifles once Rifles is full. Q1 unlocked with the first book after Rifles 100, and High Tech Rifles later reached 3/40. Vanilla shows the book as already read at Rifles 100, so `Unlocks` now points at the High Tech skill. **Confirmed in game:** the book looks unread below 40/40. | Does the book look read at 40/40? Can players read it both from the inventory and in their hand? Check the Blades book too. |
| **High Tech skill start** | Skills start at 1 unless they set `min_level="0"` (confirmed in game). Effects run in order, and vanilla already uses requirements on effects that change a player's skills or perks when they read. | **Confirmed in game for Rifles:** at Rifles 100, High Tech Rifles is 0 and Farsight is locked. The next book unlocks Q1. Check the other start levels, including 75 and 50. Test saves already past it, bonus levels and the **Magazine Progress** setting. A book that gives several levels could skip past High Tech level 1. |
| **Book-finding bonus** | Vanilla stops the perk bonus and uses `base_set` on `LootProb` when the skill is full. | Does our extra bonus work alongside `base_set`, and stop at High Tech level 40? Check both Robotics perks. |
| **Skills in saves and multiplayer** | Vanilla saves skill levels by name. | **Confirmed in game for Rifles:** Q1 up to level 7, Q2 at level 8, and both skill levels stay the same after saving and reloading. Test Q3 to Q6 and a dedicated server. Also test removing the mod before saying it's safe, because the save will still contain our skills. |
| **Skill check on loot** | `Progression` loot requirements can look up any progression name, and all requirements on an entry must pass. Vanilla only uses them for Treasure Hunter. | Does it work with our crafting skill in single-player and on a dedicated server? Test just below, at and above the bench's unlock level. |
| **Loot in a party** | Containers use the highest loot stage in the party. In the code, the server checks the biome and skill of the player who opens the container. | Does the result change when players with and without the skill open containers? Test loot bags too. |
| **Drop rates** | In a `count="all"` group, entries ignore their chance unless they use `force_prob="true"`. | Check that chances below 100% work, measure real drop rates, and check that our entries don't push out too much vanilla loot. |

### What we know from the game code

These come from V3.4.0's code. They **haven't been tested in game unless they say so**:

- **`Extends` doesn't copy `effect_group` or `stats`.** It copies properties, including sections such as `Action0` and `Explosion`, and we can override single values inside them. Every weapon needs its full set of effects.
- **Farsight:** guns set the target before they work out damage. `TargetRange` has no distance limit. **Confirmed in game:** damage changes with distance. The bonus is `perc_add`, so it adds to quality and perk bonuses instead of multiplying them. A player with lots of bonuses sees a smaller relative change, which matters for balance.
- **Power Scythe:** `GrazeDamagePercentage` sets how much damage the other zombies in a sweep take. The default is 10%, and no vanilla weapon changes it. **Confirmed in game:** one swing can do useful damage to several enemies.
- **Volley Crossbow:** launchers use `BurstRoundCount` for the bolts per shot, the bolts taken from the loaded count **and** the burst. They take the bolts before launching them, and don't clear the burst when they reload. A fixed value of 3 leaves a burst running. Aiming (`ItemActionZoom`) doesn't fire the weapon. **Confirmed in game:** the fix works.
- **Siren Grenade:** `EAIApproachDistraction` won't start if a zombie already has a target, and distractions skip sleeping zombies. Luring zombies that are already chasing a player needs C# or a different design. `NotifyNoise` ignores thrown items with `ThrowableDecoy`, so making this grenade noisier won't help. The code doesn't limit `FuseTime` to six seconds. **Confirmed in game:** it lures zombies that aren't chasing the player.
- **Arc Mine:** mines and item explosions read `Buff` with the same code. **Confirmed in game:** the blast shocks a group. The blast code applies the effect to anything it hits that's still alive, including players.
- **Rifle books:** menus show a book as already read once the skill in its `Unlocks` setting is full. Outside `ItemClass`'s own setup code, only menus use this setting, so pointing it at High Tech Rifles only changes the display. The Robotics book needs to keep its vanilla setting, because High Tech Batons can fill up before Robotics. **Confirmed in game:** books still count once Rifles is full.

## Acceptance checklist

The checklist is in the [testing doc](testing.md#acceptance-checklist). v0.1 is done when everything in it passes.

## Decisions

### Recommendations

| # | Decision | Recommendation | Why |
| --- | --- | --- | --- |
| 1 | Which weapons use Power Cores? | **Judgement and Laser Sword do. Farsight and Power Scythe don't.** | The Induction Coil (15), Precision Lathe (20) and Core Calibrator (25) each open up new weapons. The downside is that players can craft one weapon of each type before they can choose between both. |
| 2 | Does the bench need fuel? | **No** | Materials and add-ons are already enough to collect. The Food Preparation Station doesn't use fuel either. |
| 3 | How much should things cost? | [Starting costs above](#recipes) | Q1 is affordable after a few trips, and Q6 is a long-term goal. |
| 4 | Where can High Tech weapons be found? | **Only T4 and T5 hardened chests** | Both loot lists are only used by those chests, so this won't affect other loot. |
| 5 | Where can Slugs be found? | **Those chests, plus military footlockers, shelves and goods** | They're separate from weapons and players have to search for them. |
| 6 | Where can materials and magazines be found? | **The same places as Slugs, plus army trucks** | Adding army trucks gives players more places to look before level 10. |
| 7 | How should weapon and ammo chances work? | **Two tables: `ProbT4` for weapons and `ProbT4Supplies` for Slugs.** Both start at loot stage 185 | An entry uses one chance table. Slugs need to be more common, so they need their own. |
| 8 | Can magazines give a bonus level? | **Yes, with the Nerd outfit or Intellect Mastery, like vanilla magazines** | Intellect builds get the bonus they expect. Balance the number of magazines for players without it. |
| 9 | What do repairs use? | **Trinitite only, without a Repair Kit** | Vanilla items only list one repair item each, and this keeps Trinitite useful. |
| 10 | Where does Trinitite appear? | **In the wasteland's Radiated Mushrooms areas** | They fit the theme and don't have any ore, so this won't replace any vanilla ore. |

**Army trucks don't have Slugs or weapons.** They only have materials and magazines, so there are more ways to reach level 10 without making High Tech loot too common.

### Choices made while building Stages 2–5

- **Placeholders:** the bench uses a tinted workbench model, so its add-ons don't show on it. The add-ons use the sack model. Components, Alloy and Power Cores use tinted vanilla icons.
- **Materials:** none of them can be scrapped, and none can be smelted. Trinitite repairs 100 durability per piece.
- **Laser Sword:** Cauterise uses `buffRadiatedRegenBlock30` on radiated, charged and infernal enemies. Each hit has a 25% chance of a 5-second burn. The glow adds 0.28 to `LightMultiplier`, like the Burning Shaft mod. That makes the player easier to spot. The sword doesn't look as if it glows until it has a custom model.
- **Judgement:** it doesn't have the `magazine` and `firingMode` tags, so magazine and trigger group mods can't fit. Its durability is lower than the T3 sniper's, because each shot does far more damage.
- **Slug:** stacks of 50. Like 7.62 ammo, but its own type, so only Judgement can load it.

### Choices made while building the other weapons

| Choice | Why |
| --- | --- |
| **Power Cores:** one weapon of each pair uses them: Gyro Bat, Rocket Hammer, Rail Lance, Reactive Gauntlets, Overload Rod, Coil Pistol, Spool Gun and FBI Tactical Shotgun. Both launchers use them. The bow and crossbow don't | Follows recommendation 1. Launchers are "powered weapons and launchers" in the design |
| **Crack, Disrupt and Anchor** are marker buffs that don't do anything yet | New Zombie Types will check for them by name. Grounded isn't built, because it reacts to that mod's shock buff |
| **Knockdowns** use the vanilla `Ragdoll` action, like the Stun Baton's Repulsor mod. They don't treat Infernal, Fused or Bulwark zombies differently yet | Needs testing against Infernals before adding limits |
| **Caustic Charge** leaves a 4 m poison cloud for 10 seconds. Anything that enters is poisoned once, for 10 seconds | Vanilla's lingering area only damages players, so this is C#. Poisoning once keeps the total damage the same as before |
| **Breaching Charge** is included, with 1,500 block damage in 1.5 m and no extra damage against doors and safes | Decide whether to keep it after testing it against land claims |
| **Bows** start after Bows 75, like the design says | Checked: Bows is full at 75 in V3.4 |
| **Coil Pistol's quietness** uses `NoiseMultiplier` | The silencer mod is commented out in V3.4 |
| **Torsion Bow** draws twice as slowly. It doesn't need extra rules for partial draws | Vanilla already scales arrow damage by how far the bow is drawn |
| **Random stats and mod restrictions** aren't set yet for Phases 3–7 | Part of Stage 6 (balance) |
| **The Concussion Cannon becomes the FBI Tactical Shotgun:** a pump-action shotgun with a single Trinitite Grenade Shell, keeping the knockdown on normal shells | Ekalb's idea. It gives the shotgun a clearer emergency role, and the grenade shell's double wear and one-at-a-time loading stop it replacing grenades. See [FBI Tactical Shotgun](#fbi-tactical-shotgun) |

## C# in this version

The DLL is in the main mod, because other parts of the combined mod already need EAC turned off. The source is in `src/BinaryNest.Weapons`.

- **Spool Gun spin-up** (`ItemActionSpoolGun`): hold fire for 1.5 seconds, shown on the throw power bar, and then it shoots. Letting go early cancels it. Within .6 seconds of the last shot it fires again straight away. Both times are set in `items.xml`.
- **FBI Tactical Shotgun grenades** (`ItemActionGrenadeShotgun`): a shell whose `Action1` is a `Projectile` is launched with the game's own rocket code. Its speed, gravity and blast are set on the shell in `items.xml`.
- **The Stasis dome and Caustic cloud** (`Bubble`, with the dome's lightning in `Lightning`): the Stasis Grenade and Caustic Charge use explosion numbers 90 and 91, which vanilla leaves empty. The game already sends that number to every client, so everyone sees them. The server gives the buff to anything inside, twice a second. The size comes from `RadiusEntities`.
- **Mines in the hand** (`HeldBlock`): the game never shows a placeable block in the hand, vanilla mines included. Blocks with `ShowInHand` set in `blocks.xml` now get a model, with separate grips for first and third person. Both mines use it.

**Found while making these:**

- **`RadiusEntities` is rounded down** to a whole number, so 1.5 m was really 1 m. The Punch Mine and Tankbuster are now 2 m.
- **Weak blasts don't give their buff.** The game ignores blast damage below 3, and the buff with it. The Stasis Grenade only did 5, so it slowed things within about 2.4 m, not 6 m.
- **Mines wait half a second,** and the wait starts again when something else steps on. The Punch Mine now has no `TriggerDelay`. The Arc Mine still does.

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

Questions from the design. The [recommendations](#recommendations) answer some of these as starting points, but they still need playtesting:

- How much Trinitite and how many Prototype Components should one weapon cost?
- How many grenades, mines or charges should one batch make, and how large should their stacks be?
- How much damage should the Breaching Charge do to blocks, especially inside land claims?
- Which weapons, apart from launchers, use Power Cores? These can't be crafted until the Core Calibrator unlocks at Prototype Engineering 25.
- Are 10, 15, 20, 25 and 35 the right Prototype Engineering levels?
- Are the grenades, mines and charges in the right order in High Tech Explosives?
- How common should Prototype Engineering magazines be, and can the Nerd outfit or Intellect Mastery give an extra level?
- Are 40 levels right for each High Tech weapon skill once we know how quickly players find books?
- What should the `ProbT4` chances be, and is loot stage 185 the right place to start?
- Which POIs and military containers should have High Tech loot?
- How likely should Q1, Q2 and Q3 be?
- How much special ammo, and how many grenades or mines, should be in a found stack?
- Does the Prototype Bench need fuel, or only its tool add-ons?
- Should repairs also need a Repair Kit?
- How long should Crack last for each hammer, and how long should Cauterise, Disrupt and Anchor last?
- How much shock damage should Grounded block, and how much charge should it give?
