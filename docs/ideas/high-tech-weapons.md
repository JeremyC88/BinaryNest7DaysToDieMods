# High Tech Weapons

**Status:** In progress (Phase 1 [prototypes](../../Mods/BinaryNest_Weapons/README.md) working in game. Phases 2–7 built, not tested in game yet)

**Roadmap:** [Phase 2 spec](../roadmap/high-tech-weapons-roadmap.md) (Phases 2–7 built. Stage 1 tested in single-player)

**Add-on:** [Wasteland Relics](wasteland-relics.md)

## Summary

A new weapon tier above steel, built from materials found only in the wasteland and crafted at a new station. Each weapon type gets **two** High Tech weapons. Each is very good in some situations and worse in others, so players choose between them instead of just taking the next upgrade. There are also three grenades, two mines and two charges. Most do a specific job, and the Nova Grenade is the simple, high-damage option. [Wasteland Relics](wasteland-relics.md) come after this tier.

## Goals

- Add a fourth step to weapon progression: stone/pipe → iron → steel → **High Tech**. Wasteland Relics come last.
- Give players a real choice between the two weapons of each type.
- Give endgame players a reason to go to the wasteland, and to keep going back.
- Make the weapons look like salvaged, improvised prototypes that fit the 7 Days to Die world.

## How it fits with vanilla

Checked against the V3.4.0 (b10) game files.

- **Tier name:** use T4 in item names (e.g. `gunRifleT4...`) and "High Tech" in game.
- **Vanilla tiers are uneven:** most melee weapons have T0, T1 and T3, so High Tech is their fourth tier. Most guns have T0 to T3, so it's their fifth.
- **Copying vanilla items:** `Extends` copies properties but not `effect_group` or `stats`, so each weapon needs its full set of effects. Leave out `stats` in prototypes, so random bonuses don't affect the results.
- **Batons stop at T2:** `meleeWpnBatonT3PlasmaBaton` is only an empty, commented-out entry. Balance the High Tech batons against the steel melee weapons, not against the Stun Baton.
- **Armour is uncommon:** only four base zombies set their own armour: Utility Worker and Biker (20), Soldier (50) and Demolisher (60). Variants can inherit it. Insect and bee swarms have their own high resistance. Ignoring armour can be a bonus, but not a weapon's main strength. Being poor against armour isn't enough of a drawback. This will still be true with [New Zombie Types](new-zombies.md), because Glassbacks will be uncommon.
- **Explosives mostly focus on blast damage:** that's why most of ours do something different. These are base values, before perks and launcher quality.

| Vanilla explosive | Enemy damage | Enemy blast radius | Block damage |
| --- | --- | --- | --- |
| Grenade / Contact Grenade | 341 | 5 m | 10 |
| Dynamite | 550 | 6 m | 3,000 |
| Timed Charge | 800 | 1.2 m | 110, with bonuses against some targets |
| Air Filter Mine | 690 | 5 m (seems to be inherited) | 10 (seems to be inherited) |
| HE Rocket | 420 | 4 m | 2,500 |
| Frag Rocket | 730 | 6 m | 10 |

## Materials

Names are working names.

| Material | Type | Source | Used for |
| --- | --- | --- | --- |
| **Trinitite** | Raw | Wasteland surface rocks and underground veins | All High Tech weapons and explosives, repairs and special ammo |
| **Prototype Components** | Raw | Military and tech loot in the wasteland | Mostly guns and powered weapons |
| **Trinitite Alloy** | Crafted | Trinitite + forged steel | Frames, blades and heads |
| **Power Core** | Crafted | Trinitite + Prototype Components | Powered weapons and launchers, but not grenades, mines or charges |

Trinitite is real glass formed by the first nuclear test. Having two raw materials means players need to both mine and loot.

Rules to keep the raw materials wasteland-only:

- No trader stock or quest rewards.
- No radiated zombie drops, because those zombies aren't limited to the wasteland.
- Loot entries use the vanilla biome requirement: `<requirement class="Biome" biomes="wasteland"/>`.
- Don't rely on biome hazards as the only barrier. They depend on the `BiomeProgression` game setting.

Trinitite will probably only appear in newly generated areas of an existing save. Test it in a new world, and mention this in the mod's README if it's true.

## Prototype Bench

The new crafting station. It's crafted at the workbench using a small amount of both raw materials, so players need to visit the wasteland first. It's upgraded with tool add-ons, like the [Expanded Cooking](cooking.md) stations. The bench and add-ons unlock one at a time through [Prototype Engineering](#prototype-engineering):

| Bench or add-on | Used for |
| --- | --- |
| **Prototype Bench** (no add-on needed) | Trinitite Alloy and the add-ons |
| **Induction Coil** | Melee weapons |
| **Precision Lathe** | Guns, launchers, bows, crossbows, special ammo, grenades, mines and charges |
| **Core Calibrator** | Power Cores, and later relic building for Wasteland Relics |

A recipe can only need one add-on. Weapons that use Power Cores need the Induction Coil or Precision Lathe, and the Core Calibrator is needed to craft the Power Core.

## Unlocks and crafting

- **Skills:** 12 [High Tech weapon skills](#high-tech-weapon-skills) unlock the weapons and set their quality. One of them, [High Tech Explosives](#high-tech-explosives), also unlocks grenades, mines and charges. [Prototype Engineering](#prototype-engineering) works like an advanced Forge Ahead. It unlocks the bench and its add-ons, along with High Tech parts and special ammo. Vanilla skill limits, recipes and unlocks stay the same.
- **Perks:** each weapon keeps its type's vanilla perk tags, so existing builds still work. Launchers, their rockets, grenades and charges use the `perkDemolitionsExpert` tag.
- **Weapon recipes:** High Tech materials plus the matching vanilla weapon parts. Higher qualities cost more materials, so lower ones are still worth making. Q6 also needs Legendary Parts, like vanilla T3. Batons use Stun Baton parts, and launchers use Rocket Launcher parts.
- **Grenade, mine and charge recipes:** craft these in batches, mostly from Trinitite and gunpowder. They don't use Power Cores, so players are less likely to hoard them.
- **Picking up mines:** use the `Mine4` tag, so players need rank 4 of the Infiltrator perk, like the Air Filter Mine.
- **Crafting or finding:** crafting lets players choose a weapon and reach Q6. They can also find some High Tech items by following the [loot rules](#loot-rules).
- **Repairs:** use Trinitite, so there's always a use for it.

To craft a High Tech rifle, for example, a player needs:

1. **High Tech Rifles** to unlock the recipe and set its quality.
2. **A Prototype Bench with the Precision Lathe.** Someone in the group needs Prototype Engineering 10 to craft the bench and 20 to craft the lathe.
3. **High Tech parts and wasteland materials.** If the rifle uses Power Cores, someone also needs Prototype Engineering 25 to craft the Core Calibrator and the cores.

In co-op, one player can build the bench for everyone, while each player specialises in different weapons.

### High Tech weapon skills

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

**Why not raise the vanilla limits?** Vanilla unlock and quality effects stop at the end of their level range. Going past the old limits would lock vanilla recipes unless we extended those effects. Recipes from other mods could also lock. Separate skills avoid this, but there are still some compatibility risks:

- Mods that replace or change the same books could stop our changes from working.
- Mods that raise a vanilla limit should be fine, because ours still start at 50, 75 or 100.
- If a mod lowers a vanilla limit below our start level, that High Tech skill can never start.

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

### Prototype Engineering

This skill works like an advanced version of vanilla's Forge Ahead. Players unlock the Prototype Bench, then its add-ons, then relic building for [Wasteland Relics](wasteland-relics.md). It doesn't unlock weapons, grenades, mines or charges, or set weapon quality.

Its magazines are found only in the wasteland. Each one normally gives one level. The main mod has **25 levels**, and the Wasteland Relics add-on raises this to **35**.

| Level | Unlocks | What it lets players make |
| --- | --- | --- |
| **10** | Prototype Bench and the [loot](#loot-rules) skill check | Trinitite Alloy |
| **15** | Induction Coil | Melee weapons that don't use Power Cores |
| **20** | Precision Lathe | Guns, bows and crossbows that don't use Power Cores, plus Trinitite Slugs, Hailstorm Rockets, Tankbuster Rockets, grenades, mines and charges |
| **25** | Core Calibrator | Power Cores. With the Induction Coil or Precision Lathe, players can now make the rest of the weapons, including launchers. |
| **35** | Relic building (Wasteland Relics add-on only) | Wasteland Relics, using the Core Calibrator |

Except for the Wasteland Relics themselves, weapons, grenades, mines and charges also need their High Tech skill unlock. Alloy, special ammo and Power Core recipes unlock at the levels in the table.

- **Special ammo:** its recipes unlock at level 20 and need the Precision Lathe, but not Power Cores. From level 10, players can also find it through the [loot rules](#loot-rules). If they find Judgement or a launcher before level 20, they can use any matching ammo they find. Crafting gives them a steady supply from level 20.
- **Add-ons:** craft them at the Prototype Bench. They don't need each other or Power Cores, so players can't get stuck.
- **Relic building:** the 10-level gap makes it the long-term goal. Vanilla does something similar with the Crucible: the second-to-last Forge Ahead unlock is at 56, and the Crucible is at 75.
- **Levels 0–9:** the skill starts at 0, so it also needs `min_level="0"`. Otherwise, the bench would only take nine magazines. These levels don't unlock anything, so the first 10 magazines must be reasonably easy to find. If this feels too slow, make early magazines more common or lower the bench level. Keep the loot skill check at the same level as the bench.
- **Magazine supply:** it's up to us whether the Nerd outfit and Intellect Mastery can give an extra level. Players should be able to reach the maximum at a reasonable pace without them.
- **Keep unlocks working past 25:** make every Prototype Engineering unlock effect last to level 100, e.g. `level="10,100"`. If they stopped at the main mod's maximum, they'd lock again when the add-on raised it.

## Loot rules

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

**Use `force_prob="true"` on every entry with a chance.** The groups we're adding to use `count="all"`. Without this setting, they ignore the chance and drop the item every time once its requirements pass. Nothing's been tested in game yet. The [Phase 2 spec](../roadmap/high-tech-weapons-roadmap.md#loot) explains how the rest of the loot code works.

| Item | Can it be found? |
| --- | --- |
| **Weapons** | Yes: rare, random and Q1–Q3. Players may find one before they can craft that type, because loot doesn't check High Tech weapon skills. |
| **Grenades and mines** | Yes: more common than weapons, in small stacks. Loot doesn't check High Tech Explosives, so players may find them before they can craft them. |
| **Special ammo** (Trinitite Slugs, Hailstorm Rockets and Tankbuster Rockets) | Yes: more common than weapons, in small stacks. Players can find it from Prototype Engineering 10 if the other checks pass, but can't craft it until 20. |
| **Charges** | No, craft-only, at least until the Breaching Charge is balanced. |
| **Prototype Engineering magazines and Prototype Components** | Yes, wasteland only. They don't use the skill check, because players need them to unlock and build the bench. |

- **Ammo is separate:** Judgement and the launchers are always found empty and never come bundled with ammo. Special ammo has its own loot rolls, so players have to find or craft it. Both can still appear in the same container by chance. Vanilla's loot code sets a gun's loaded rounds (`Meta`) to 0, so this shouldn't need extra code. Check that found weapons are empty in game.
- **Where they drop:** put weapons, special ammo, grenades and mines only in a few places, such as the main loot in tough wasteland POIs and some military containers. Keep them out of general loot groups.
- **Traders and quests:** High Tech weapons, ammo, explosives and Prototype Engineering magazines aren't in trader stock or quest rewards. Vanilla weapon books keep their normal loot, trader and quest sources. Traders use a separate stage system, so the loot checks don't cover them. Raw materials follow the [same rule](#materials).
- **Skill check:** it checks that the player has unlocked the bench, not that they've built or used it. The vanilla workbench unlocks at Workstations level 10 out of 75, which is too early to use for this tier.
- **Don't use a `CVar` requirement** to track whether a player has built the bench. A vanilla comment says it doesn't work on servers.
- **Already opened containers:** loot is created when a container is first opened. Unlocking the bench later doesn't add anything to it. If it respawns, the new loot should use the player's current skill level.
- **Trading:** these rules only control drops. Players can still give items to someone who hasn't unlocked the bench.

## Ammo

- High Tech weapons use vanilla ammo of the matching type, except Judgement and the launchers. Recipes for their ammo unlock at Prototype Engineering 20. It's crafted at the Prototype Bench with the Precision Lathe, and doesn't use Power Cores. Players can also find it by following the [loot rules](#loot-rules).
- **Trinitite Slug:** Judgement's only ammo.
- **Hailstorm Rocket and Tankbuster Rocket:** each launcher only uses its own rocket. Base damage and blast size are set on the rocket, so sharing rockets would blur the launchers' roles.
- There's no energy ammo system.

## Weapons

⚠ = needs a prototype before we commit to it. Other effects use mechanics similar to vanilla ones, but still need testing. Names are working names.

### Melee

| Type (attribute) | Weapon | Best at | Trade-off |
| --- | --- | --- | --- |
| **Club** (Strength) | **Skullbreaker** | Very high headshot damage | Weak body hits |
| | **Gyro Bat** | Long fights: hits in a row build attack speed and restore stamina | Low base damage; a miss resets the bonus |
| **Sledgehammer** (Strength) | **Seismic Hammer** | Crowds: power attack sends out a knockdown shockwave and **Cracks** shells | Low single-target damage, high stamina cost |
| | **Rocket Hammer** | Tough enemies: huge power attack that **Cracks** shells, with some armour piercing as a bonus | Slows you after each power attack; poor against groups |
| **Spear** (Perception) | **Rail Lance** | Doorways and corridors: power attack pierces a line of enemies | Narrow attack, high stamina cost, weak when surrounded |
| | **Stasis Pike** | Kiting: longer normal-attack reach, and hits slow and **Anchor** the target | Low damage; only controls one enemy at a time |
| **Knuckles** (Fortitude) | **Hydraulic Gauntlets** | One-on-one: power attack stuns, and normal hits do more damage to stunned enemies | Weak before the stun; other enemies can still attack you |
| | **Reactive Gauntlets** | Being surrounded: hits you take build charge, and a power attack releases it as a shockwave. **Grounded** against shocks | Weak without charge; you have to take damage to build it |
| **Baton** (Intellect) | **Arc Baton** | Crowd control: charged hits shock and **Disrupt** nearby enemies | Low damage, needs charging |
| | **Overload Rod** | Elites: five hits on one target trigger a burst of damage | Charge fades quickly; poor against groups |
| **Blade** (Agility) | **Power Scythe** | Groups: wide sweep hits several enemies | Slow, high stamina cost, weak against one target |
| | **Laser Sword** | Radiated enemies: burns and **Cauterises** the target, which stops it regenerating; some armour piercing as a bonus | Seals wounds, so it can't cause bleeding. Glows, which hurts stealth, and wears out fast |

### Ranged

| Type (attribute) | Weapon | Best at | Trade-off |
| --- | --- | --- | --- |
| **Bow** (Agility) | **Torsion Bow** | Planned shots: a full draw hits very hard and pierces armour | Long draw; partly drawn shots are worse than T3 |
| **Crossbow** (Agility) | **Volley Crossbow** | Close ambushes: fires three bolts in a spread | Uses three bolts per shot, poor at range, long reload. With only one or two loaded, it fires one at a time |
| **Pistol** (Agility) | **Coil Pistol** | Stealth: quiet, with strong headshots | Slow, small magazine, weak body shots |
| | **Flechette SMG** | Wearing down tough targets: rapid fire builds up bleeding | Low damage upfront, so targets keep coming; uses lots of ammo |
| **Machine gun** (Fortitude) | **Spool Gun** | Horde defence: damage builds during sustained fire | Weak start, slows you, long reload |
| | **Burst Carbine** | POIs: accurate on the move, and the third shot of each burst hits harder | Small magazine, lower sustained damage |
| **Rifle** (Perception) | **Judgement** | Tough targets at medium range: one massive shot | One round, about a 4-second reload, special ammo |
| | **Farsight** | Open ground and towers: damage rises with distance | Worse than T3 up close |
| **Shotgun** (Strength) | **Scorcher** | Groups: sets enemies on fire and **Cauterises** them | Low impact damage, so burning enemies can still reach you |
| | **Concussion Cannon** | Emergencies: two blasts that knock down enemies in front of you | Damage drops off after about 8 m; slow reload |
| **Launcher** (Perception) | **Hailstorm** ⚠ | Groups: holds four small rockets | Weak single hits, uses lots of ammo, long reload |
| | **Tankbuster** | Elites: one rocket with huge damage in a tiny area | A miss wastes the shot; poor against groups |

Bows and crossbows count as one weapon type because they share a perk and crafting skill. The choice is between one bow and one crossbow.

### Grenades, mines and charges

These are used up, so players can carry several kinds and choose the right one for the fight.

| Type | Explosive | Best at | Trade-off |
| --- | --- | --- | --- |
| **Grenade** | **Siren Grenade** | Ambushes: draws in awake enemies that haven't noticed you, then explodes | Can't lure enemies that are asleep or already chasing you, and probably not on blood moons. The delay makes it poor in an emergency |
| | **Stasis Grenade** | Escapes: heavily slows everything nearby on impact, and **Anchors** enemies | Almost no damage, and it can slow you too |
| | **Nova Grenade** | Simple high damage: a large blast on impact | No extra effect, costs the most Trinitite of the three, and the large blast can hurt you |
| **Mine** | **Arc Mine** | Choke points: shocks and **Disrupts** a group so you can finish them off | Low damage; needs you or traps nearby |
| | **Punch Mine** | Tough enemies: huge damage in a tiny area | A weak enemy can waste it; poor against groups |
| **Charge** | **Breaching Charge** | Walls, doors and safes: very high block damage in a small area | Poor weapon, dangerous near your base |
| | **Caustic Charge** ⚠ | Doorways: sticks in place, then leaves a damaging cloud that **Cauterises** enemies | Slow damage; hurts you too, and enemies can run through it |

### Weapon notes

**Judgement and Farsight:** these need different jobs, so they don't both become "the long-range rifle".

- **Judgement:** full damage only to about 40 m. It pierces armour, but doesn't shoot through several enemies; that's [The Penetrator](wasteland-relics.md)'s ability. Start at 450 base damage. The T3 sniper does 100 base damage with regular 7.62 ammo. Counting reloads, that's about **112 damage per second for Judgement and 157 for the sniper**. This is before perks and mods, and uses the listed reload time, so check it in game.
- **Farsight:** start with the damage below. The T3 sniper's damage starts dropping at 80 m, so Farsight's needs to start much further out or it will cancel the bonus.

| Distance | Damage |
| --- | --- |
| Under 10 m | 0.6× |
| 10–30 m | 1× |
| 30–60 m | 1.5× |
| Over 60 m | 2× |

**Laser Sword:** make it look like a converted industrial cutter with a short, flat beam, not a lightsaber. Use existing item wear for its power cost, so it doesn't need a battery system. **Bleeding comes from the Deep Cuts perk, not the weapon.** It works with any weapon that has the `perkDeepCuts` tag, even at rank 0, so leaving bleeding off the sword isn't enough. Agility Mastery and Perception Mastery can also keep an enemy bleeding when any weapon hits it. Stage 1 gives the sword a `bnNoBleed` tag and makes the bleeding effects in all three perks skip it. This passes the offline checks, but hasn't been tested in game. That keeps its other Blades perk bonuses. See the [Phase 2 spec](../roadmap/high-tech-weapons-roadmap.md#laser-sword).

**Spears:** both use normal melee attacks. Throwing belongs to [Return of the Throwing Spears](throwing-spears.md). Vanilla spear power attacks already pierce one enemy with the Penetrating Shaft book. The Rail Lance pierces more and doesn't need the book. Decide whether the book adds to this.

**Gyro Bat and Overload Rod:** the Gyro Bat's bonus carries over between enemies. The Overload Rod's charge stays on one target.

**Starting explosive values:** these are base values to test and adjust.

| Explosive | Enemy damage | Enemy blast radius |
| --- | --- | --- |
| **Hailstorm Rocket** | About 250 each | 3 m |
| **Tankbuster Rocket** | About 2,000 | 1.5 m |
| **Punch Mine** | About 2,000 | 1.5 m |
| **Nova Grenade** | About 700 | 6 m |

**Nova Grenade:** this is a direct upgrade to the Contact Grenade, with about twice the damage and a slightly larger blast. It does more enemy damage than Dynamite, but keeps the Contact Grenade's low block damage, so it doesn't replace Dynamite for breaking blocks. The Siren Grenade's explosion should do clearly less damage, so it doesn't replace the Nova Grenade.

**Using explosives with other weapons:** the Siren Grenade and Arc Mine should set up other attacks. For example, lure a group that hasn't noticed you for the Seismic Hammer, or shock enemies and finish them with the Power Scythe.

**Siren Grenade:** the first version is for ambushes and uses only XML. It lures awake zombies that haven't noticed the player. It can help in POIs, but it doesn't lure sleeping zombies, so they need to be awake first. Luring zombies that are already chasing the player is planned for [a later version](#later-versions).

**Breaching Charge:** it mustn't make PvP raids too easy or let players skip straight to POI loot. Limit its damage and test it against land claims. Leave it out if that isn't enough.

### Effects on special zombies

These effects help against the special zombies in [New Zombie Types](new-zombies.md), and give players in a group different roles. They work as extras, so every weapon must still be worth using without that mod.

| Effect | Used by | What it does | Best against |
| --- | --- | --- | --- |
| **Crack** | Rocket Hammer and Seismic Hammer power attacks | Breaks a shell for about 10 seconds, so everyone can do full damage. Rocket Hammer's lasts longer, while Seismic Hammer's affects a group. | Glassback, the Monolith |
| **Cauterise** | Laser Sword, Scorcher and Caustic Charge | Stops regeneration. Use one of the vanilla `buffRadiatedRegenBlock` buffs, so it also works on vanilla radiated zombies. | Knitter, radiated zombies |
| **Disrupt** | Arc Baton's charged hits and the Arc Mine | Turns off auras and hit-back shocks for about 5 seconds. Uncharged Arc Baton hits still get shocked. | Shepherd, Livewire, the Warden |
| **Anchor** ⚠ | Stasis Pike and Stasis Grenade | Stops leaps while the target is slowed | Lunger |
| **Grounded** | Reactive Gauntlets | Reduces shock damage to the player and turns it into extra charge | Livewire, the Warden |

- **Separate mods:** this mod adds the Crack, Disrupt and Anchor buffs, and New Zombie Types checks for them by name. Grounded reacts to New Zombie Types' shock buff. It must not cause errors if that mod isn't installed. Test High Tech Weapons with and without New Zombie Types.
- **`blunt` tag:** all High Tech clubs, sledgehammers and knuckles need this tag, like the vanilla steel versions, so they work against shells.
- **Knockdown:** the 23 vanilla entity classes with 75% knockdown resistance are all Infernals. Test the `Ragdoll` action on the Seismic Hammer and Concussion Cannon. The Stun Baton already uses it with the Repulsor mod. Use a shorter effect on Infernal and Fused zombies, and a separate limit on Bulwarks. Players mustn't be able to keep zombies down forever.
- **Stun:** test the Hydraulic Gauntlets separately, because they use stun instead of knockdown.

## Balance rules

The first three rules are for weapons. Grenades, mines and charges are balanced by what they do and cost.

- **Overall:** about 15–25% better than T3.
- **In its niche:** at least 50% better than T3.
- **Outside its niche:** equal to T3 or worse. The drawback has to be noticeable.
- **Random stats:** T3 weapons get random stat bonuses. Give T4 comparable ones, or a lucky T3 could beat it.
- **Weapon mods:** choose the allowed mods for each weapon, so they can't cancel its drawback. For example, Judgement can't use magazine mods.
- **Ammo types:** test special ammo too, such as AP and HP rounds, because it can also cancel a drawback.
- **Block damage:** apart from the Breaching Charge, High Tech explosives and rockets should do very little, so they don't wreck the player's own base on horde night.
- **Explosive perks:** test the Demolitions Expert bonus before setting final damage. A vanilla Frag Rocket comment suggests it was broken at some point, and vanilla mines don't have its tag.
- **Armour piercing:** test Judgement, the Torsion Bow, the Rocket Hammer, the Laser Sword, AP ammo and perks against Glassbacks. Armour piercing should help without removing the whole shell.
- **Special zombies:** a weapon can be a strong or weak choice, but players must never need one particular weapon. Balance each weapon against vanilla zombies first.

## Prototypes and technical checks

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

## Out of scope for now

- **Robotics:** they're more complex than normal weapons, so they can be looked at later. Until then, the batons are Intellect's only High Tech weapons.
- **Remote detonators:** none were found in the vanilla item or block files, so they would probably need C#.
- **A T3 baton** to fill the vanilla gap.
- **Throwable High Tech spears.**
- **Energy ammo and weapon batteries.**

## Inspiration

- **Darkness Falls:** late-game weapon progression that continues past vanilla. We're using the idea of that progression, not its materials, weapons or names. That means no titanium and no full set of laser weapons.
- Prototype and salvaged technology in post-apocalyptic games.

## Game systems involved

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
- **Assets:** tinted vanilla models at first, then custom models, animations, effects and sounds. Icons and models follow the [art guide](../guides/art-guide.md). Draft models of every High Tech weapon, explosive and ammo item, with previews, are in [art/drafts/high-tech-models](../../art/drafts/high-tech-models/).
- **Effects:** use vanilla particle effects in every phase before Phase 9, and make only a few of our own.
  - **Vanilla:** guns keep their base weapon's muzzle flash, and the Coil Pistol uses the silencer's. Explosives and rockets choose from about 50 vanilla explosions with `Explosion.ParticleIndex`. Buffs attach `p_onFire` (Scorcher, Laser Sword), `p_electric_shock` (Arc Baton, Arc Mine) and `p_bleeding` (Flechette SMG). The Caustic Charge uses the lingering cloud at index 7.
  - **Custom:** a stasis burst for the Stasis Grenade and Stasis Pike, and a ground shockwave for the Seismic Hammer, the Reactive Gauntlets and possibly the Concussion Cannon. Until those exist, use a small vanilla dust explosion for the shockwave. The Laser Sword blade needs an animated glowing material rather than particles.
  - **Optional:** markers on zombies hit by Crack, Disrupt or Anchor, so other players can see them. They only matter with New Zombie Types.
  - **Test first:** whether a buff can attach a particle from our bundle with `particle="#@modfolder:Resources/<bundle>.unity3d?<prefab>"`, which vanilla has no example of. Also test whether an explosion can use a custom particle without C#. If it can't, attach the stasis burst to the zombies it hits.
- **Code:** XML first. All the Phase 1 prototypes work in XML. Siren Grenades can't lure zombies that are already chasing a player without C#. If we use C#, follow the [C# modding guide](../guides/csharp-modding.md).

## Mod structure

- **`BinaryNest_Weapons`:** this mod.
- **`BinaryNest_Weapons_Relics`:** the [Wasteland Relics](wasteland-relics.md) add-on. It requires this mod, and its name makes it load afterwards. This is the same setup as Farming and Cooking.
- **`BinaryNest_Zombies`:** [New Zombie Types](new-zombies.md), a separate mod. It works with this mod, but neither needs the other.

## Plan

There are 12 weapon types and 24 High Tech weapons, plus 7 grenades, mines and charges. That makes 31 High Tech items, not counting ammo. The 13 Wasteland Relics, including both a bow and a crossbow, bring the total to 44. Models, animations and sounds will probably take more work than the XML, so start with placeholders.

1. **Phase 1, prototypes** (built in [`BinaryNest_Weapons`](../../Mods/BinaryNest_Weapons/README.md), main ideas confirmed in game, some detailed checks left)**:** test Farsight, the Power Scythe, the Volley Crossbow, the Siren Grenade and the Arc Mine using debug-spawned items. Change any design that doesn't work. Also make a basic High Tech Rifles skill to test reading Rifles books at the vanilla limit. **This works in game**, so we can keep the skill plan. The book icon fix, the Q2 unlock at level 8, and saving and reloading work too.
2. **Phase 2, first complete path** ([spec](../roadmap/high-tech-weapons-roadmap.md), Stages 1–5 built, Stage 1 tested in single-player)**:** the materials, Prototype Bench, Prototype Engineering, both rifles and both blades, along with their loot rules. Finish High Tech Rifles and High Tech Blades, which cover the 100 and 75 start levels, and run all the skill tests on them. In phases 3 and 4, add the High Tech skills for those weapons. Test the level 50 start with batons in Phase 3. High Tech Explosives is added in Phase 5. Test each Prototype Engineering unlock in order. Check that special ammo recipes stay locked until level 20 and need the Precision Lathe, that Trinitite Slugs can drop from level 10 when the other loot checks pass, and that players can craft every add-on. Include the Precision Lathe, Induction Coil, Core Calibrator and Trinitite Slugs. Test it from finding Trinitite to crafting a weapon, and from unlocking the bench to finding a weapon. Test the skill check on a dedicated server before adding more loot. Add later weapons, special ammo, grenades and mines to loot in the phase that adds them.
3. **Phase 3, other melee weapons** (built, not tested)**:** clubs, sledgehammers, spears, knuckles and batons.
4. **Phase 4, other ranged weapons** (built, not tested)**:** the bow, crossbow, pistols, machine guns and shotguns.
5. **Phase 5, grenades and mines** (built, not tested)**:** add the High Tech Explosives skill and its grenade and mine unlocks. Finish the Siren Grenade and Arc Mine, then add the Stasis Grenade, Nova Grenade and Punch Mine.
6. **Phase 6, charges** (built, not tested. The Caustic Charge poisons what's in its blast instead of leaving a cloud, and the Breaching Charge is included until it's tested against land claims)**:** prototype the Caustic Charge's cloud. Test the Breaching Charge, then decide whether to include it. Add the charge unlocks to High Tech Explosives.
7. **Phase 7, launchers** (built, not tested)**:** prototype Hailstorm's reload, then finish both launchers and their rockets. Add the launcher unlocks and quality levels to High Tech Explosives, and unlock the rockets at Prototype Engineering 20.
8. **Phase 8, balance:** compare every weapon with T3 in and out of its niche, including perks, mods, ammo types and multiplayer. Test explosives for damage to bases, crafting cost, perks and multiplayer. Check loot stages and drop rates, and make sure crafting is still worthwhile. Add each special zombie effect when its weapon or explosive is built, but test it on vanilla zombies or a simple test zombie so this mod doesn't have to wait for New Zombie Types. Once that mod is ready, test them together.
9. **Phase 9, custom assets:** replace the placeholder models, effects and sounds.

Wasteland Relics have [their own plan](wasteland-relics.md#plan).

### Later versions

- **Siren Grenade upgrade:** lure zombies that are already chasing the player, and decide whether it should lure sleeping zombies too. The game's lure AI won't start if a zombie already has a target, so this needs C#, and EAC turned off. Put it in a small optional modlet, so the main mod stays XML-only and the ambush version still works without it. Follow the [C# modding guide](../guides/csharp-modding.md).
  - **Balance:** limit how many zombies it lures, for how long and how often. Decide whether it works on blood moons, bosses and special zombies. Players mustn't be able to keep pulling a horde away from their base.
  - **Testing:** check that zombies go back to chasing the player afterwards. Test performance with large groups, multiplayer and dedicated servers.

## Open questions

The [Phase 2 spec](../roadmap/high-tech-weapons-roadmap.md#recommendations) recommends answers for this phase's costs, Power Cores, magazines, loot, bench fuel and repairs. These are agreed as starting points, but still need playtesting.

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
- Are the working names final?
