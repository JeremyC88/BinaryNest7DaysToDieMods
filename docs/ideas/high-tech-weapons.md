# High Tech Weapons

**Status:** Designing

**Add-on:** [Named Weapons](named-weapons.md)

## Summary

A new weapon tier above steel, built from materials found only in the wasteland and crafted at a new station. Each weapon type gets **two** High Tech weapons. Each is very good in some situations and worse in others, so players choose between them instead of just taking the next upgrade. There are also three grenades, two mines and two charges. Most do a specific job, and the Nova Grenade is the simple, high-damage option. [Named Weapons](named-weapons.md) come after this tier.

## Goals

- Add a fourth step to weapon progression: stone/pipe → iron → steel → **High Tech**. Named weapons come last.
- Give players a real choice between the two weapons of each type.
- Give endgame players a reason to go to the wasteland, and to keep going back.
- Make the weapons look like salvaged, improvised prototypes that fit the 7 Days to Die world.

## How it fits with vanilla

Checked against the V3.4.0 (b10) game files.

- **Tier name:** use T4 in item names (e.g. `gunRifleT4...`) and "High Tech" in game.
- **Vanilla tiers are uneven:** most melee weapons have T0, T1 and T3, so High Tech is their fourth tier. Most guns have T0 to T3, so it's their fifth.
- **Batons stop at T2:** `meleeWpnBatonT3PlasmaBaton` is only an empty, commented-out entry. Balance the High Tech batons against the steel melee weapons, not against the Stun Baton.
- **Armour is uncommon:** only four base zombies set their own armour: Utility Worker and Biker (20), Soldier (50) and Demolisher (60). Variants can inherit it. Insect and bee swarms have their own high resistance. Ignoring armour can be a bonus, but not a weapon's main strength. Being poor against armour isn't enough of a drawback.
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

The new crafting station. It's crafted at the workbench using a small amount of both raw materials, so players need to visit the wasteland first. It's upgraded with tool add-ons, like the [Expanded Cooking](cooking.md) stations:

| Add-on | Used for |
| --- | --- |
| **Induction Coil** | Melee weapons |
| **Precision Lathe** | Guns, launchers, bows, crossbows, special ammo, grenades, mines and charges |
| **Core Calibrator** | Power Cores, and later named weapons |

## Unlocks and crafting

- **Prototype Engineering:** a new crafting skill that unlocks every High Tech weapon and explosive. Its magazines are found only in the wasteland. Many vanilla weapon skills already use their last levels for T3, so this avoids reworking them.
- **Perks:** each weapon keeps its type's vanilla perk tags, so existing builds still work. Launchers, their rockets, grenades and charges use the `perkDemolitionsExpert` tag.
- **Weapon recipes:** High Tech materials plus the matching vanilla weapon parts. Q6 also needs Legendary Parts, like vanilla T3. Batons use Stun Baton parts, and launchers use Rocket Launcher parts.
- **Grenade, mine and charge recipes:** craft these in batches, mostly from Trinitite and gunpowder. They don't use Power Cores, so players are less likely to hoard them.
- **Picking up mines:** use the `Mine4` tag, so players need rank 4 of the Infiltrator perk, like the Air Filter Mine.
- **Craft-only:** finished weapons, High Tech ammo and explosives aren't in loot, trader stock or quest rewards.
- **Repairs:** use Trinitite, so there's always a use for it.

## Ammo

- High Tech weapons use vanilla ammo of the matching type, except Judgement and the launchers. Their ammo is crafted at the Prototype Bench.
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
| **Sledgehammer** (Strength) | **Seismic Hammer** | Crowds: power attack sends out a knockdown shockwave | Low single-target damage, high stamina cost |
| | **Rocket Hammer** | Tough enemies: huge power attack, with some armour piercing as a bonus | Slows you after each power attack; poor against groups |
| **Spear** (Perception) | **Rail Lance** | Doorways and corridors: power attack pierces a line of enemies | Narrow attack, high stamina cost, weak when surrounded |
| | **Stasis Pike** | Kiting: longer normal-attack reach, and hits slow the target | Low damage; only controls one enemy at a time |
| **Knuckles** (Fortitude) | **Hydraulic Gauntlets** | One-on-one: power attack stuns, and normal hits do more damage to stunned enemies | Weak before the stun; other enemies can still attack you |
| | **Reactive Gauntlets** | Being surrounded: hits you take build charge, and a power attack releases it as a shockwave | Weak without charge; you have to take damage to build it |
| **Baton** (Intellect) | **Arc Baton** | Crowd control: charged hits shock nearby enemies | Low damage, needs charging |
| | **Overload Rod** | Elites: five hits on one target trigger a burst of damage | Charge fades quickly; poor against groups |
| **Blade** (Agility) | **Power Scythe** ⚠ | Groups: wide sweep hits several enemies | Slow, high stamina cost, weak against one target |
| | **Laser Sword** | Radiated enemies: burns the target and stops it regenerating; some armour piercing as a bonus | Seals wounds, so it can't cause bleeding. Glows, which hurts stealth, and wears out fast |

### Ranged

| Type (attribute) | Weapon | Best at | Trade-off |
| --- | --- | --- | --- |
| **Bow** (Agility) | **Torsion Bow** | Planned shots: a full draw hits very hard and pierces armour | Long draw; partly drawn shots are worse than T3 |
| **Crossbow** (Agility) | **Volley Crossbow** ⚠ | Close ambushes: fires three bolts in a spread | Uses more bolts, poor at range, long reload |
| **Pistol** (Agility) | **Coil Pistol** | Stealth: quiet, with strong headshots | Slow, small magazine, weak body shots |
| | **Flechette SMG** | Wearing down tough targets: rapid fire builds up bleeding | Low damage upfront, so targets keep coming; uses lots of ammo |
| **Machine gun** (Fortitude) | **Spool Gun** | Horde defence: damage builds during sustained fire | Weak start, slows you, long reload |
| | **Burst Carbine** | POIs: accurate on the move, and the third shot of each burst hits harder | Small magazine, lower sustained damage |
| **Rifle** (Perception) | **Judgement** | Tough targets at medium range: one massive shot | One round, about a 4-second reload, special ammo |
| | **Farsight** ⚠ | Open ground and towers: damage rises with distance | Worse than T3 up close |
| **Shotgun** (Strength) | **Scorcher** | Groups: sets enemies on fire | Low impact damage, so burning enemies can still reach you |
| | **Concussion Cannon** | Emergencies: two blasts that knock down enemies in front of you | Damage drops off after about 8 m; slow reload |
| **Launcher** (Perception) | **Hailstorm** ⚠ | Groups: holds four small rockets | Weak single hits, uses lots of ammo, long reload |
| | **Tankbuster** | Elites: one rocket with huge damage in a tiny area | A miss wastes the shot; poor against groups |

Bows and crossbows count as one weapon type because they share a perk and crafting skill. The choice is between one bow and one crossbow.

### Grenades, mines and charges

These are used up, so players can carry several kinds and choose the right one for the fight.

| Type | Explosive | Best at | Trade-off |
| --- | --- | --- | --- |
| **Grenade** | **Siren Grenade** ⚠ | Ambushes: draws enemies in, then explodes | The delay makes it poor in an emergency |
| | **Stasis Grenade** | Escapes: heavily slows everything nearby on impact | Almost no damage, and it can slow you too |
| | **Nova Grenade** | Simple high damage: a large blast on impact | No extra effect, costs the most Trinitite of the three, and the large blast can hurt you |
| **Mine** | **Arc Mine** ⚠ | Choke points: shocks a group so you can finish them off | Low damage; needs you or traps nearby |
| | **Punch Mine** | Tough enemies: huge damage in a tiny area | A weak enemy can waste it; poor against groups |
| **Charge** | **Breaching Charge** | Walls, doors and safes: very high block damage in a small area | Poor weapon, dangerous near your base |
| | **Caustic Charge** ⚠ | Doorways: sticks in place, then leaves a damaging cloud | Slow damage; hurts you too, and enemies can run through it |

### Weapon notes

**Judgement and Farsight:** these need different jobs, so they don't both become "the long-range rifle".

- **Judgement:** full damage only to about 40 m. It pierces armour, but doesn't shoot through several enemies; that's [The Penetrator](named-weapons.md)'s ability. Start at 450 base damage. The T3 sniper does 100 base damage with regular 7.62 ammo. Counting reloads, that's about **112 damage per second for Judgement and 157 for the sniper**. This is before perks and mods, and uses the listed reload time, so check it in game.
- **Farsight:** start with the damage below. The T3 sniper's damage starts dropping at 80 m, so Farsight's needs to start much further out or it will cancel the bonus.

| Distance | Damage |
| --- | --- |
| Under 10 m | 0.6× |
| 10–30 m | 1× |
| 30–60 m | 1.5× |
| Over 60 m | 2× |

**Laser Sword:** make it look like a converted industrial cutter with a short, flat beam, not a lightsaber. Use existing item wear for its power cost, so it doesn't need a battery system.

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

**Using explosives with other weapons:** the Siren Grenade and Arc Mine should set up other attacks. For example, lure a group in for the Seismic Hammer, or shock enemies and finish them with the Power Scythe.

**Breaching Charge:** it mustn't make PvP raids too easy or let players skip straight to POI loot. Limit its damage and test it against land claims. Leave it out if that isn't enough.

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

## Prototypes and technical checks

| Feature | What vanilla already has | What to check |
| --- | --- | --- |
| **Farsight** | `TargetRange` is used within 3 m for armour and dismemberment. Other checks on the target already change base damage. | Does `TargetRange` change `EntityDamage` at 10–60+ m? If not, this needs C#, which means turning EAC off. In that case, put the code in its own small modlet or redesign the weapon. |
| **Power Scythe** | `SwingDegrees`, `IsHorizontalSwing` and graze settings. The steel club sweeps 120° horizontally. | Does every enemy in the sweep take enough damage, and does the swing feel right? |
| **Volley Crossbow** | Crossbows use the `Launcher` class. A vanilla comment says `BurstRoundCount` fires that many projectiles at once. The Nailgun uses the same class and holds 10 rounds. | Bolts used per shot, the spread, and how loading several bolts looks. |
| **Reactive Gauntlets** | `onOtherAttackedSelf` triggers when you're attacked. | Do blocked or harmless hits build charge? Does charge reset properly when switching weapons? |
| **Laser Sword** | Burn and radiated regeneration-blocking buffs. | Do they work together, and do burn kills give XP? |
| **Overload Rod** | Counters on the target, such as the one used for bleeding. | Does the burst give kill XP, and do counters work in multiplayer? |
| **Siren Grenade** | Rocks and snowballs have 25 m and 15 m distraction radius settings, but aren't timed bombs. Vanilla comments say timed fuses have a 6-second maximum. | Does distraction work on a timed grenade, on enemies already chasing the player, and on blood moons? |
| **Arc Mine** | Some item blasts use the `Buff` setting. No vanilla block blast does, including mines. | Can a mine's blast apply a shock effect to a group? If not, redesign it or use C#. |
| **Caustic Charge** | `ParticleIndex` 7 has a lingering area, used with `buffRadiationPool`. That buff's damage only affects players. | Does the area work with a placed charge, and can our own buff damage zombies and players? Who gets kill XP? |
| **Hailstorm** | The Nailgun uses the `Launcher` class and holds 10 rounds. The Rocket Launcher holds one. | Reloading, firing speed, and how the loaded rockets look. |
| **Mine spacing** | A vanilla comment says mines destroyed by an explosion have only a 33% chance to go off. | How far apart should High Tech mines be? Explain this in their descriptions if needed. |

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

- `items.xml`: materials, bench add-ons, skill magazines, High Tech ammo, weapons, grenades and charges.
- `blocks.xml`: Trinitite rocks and ore, the Prototype Bench and mines.
- `biomes.xml`: Trinitite in the wasteland.
- `recipes.xml`: materials, the bench, add-ons, ammo, weapons and explosives.
- `XUi_InGame/`: the Prototype Bench window.
- `progression.xml`: the Prototype Engineering skill.
- `loot.xml`: wasteland-only Prototype Components and magazines.
- `buffs.xml`: charge, slow, burn, shock, stun, caustic and other effects.
- `item_modifiers.xml`: check which mods fit each weapon.
- `Localization.csv`: names, and descriptions that explain the strength and drawback of each weapon and explosive.
- **Assets:** tinted vanilla models at first, then custom models, animations, effects and sounds. Icons follow the [art guide](../guides/art-guide.md).
- **Code:** XML first. Farsight and the Arc Mine are the most likely to need C#. If either does, follow the [C# modding guide](../guides/csharp-modding.md).

## Mod structure

- **`BinaryNest_Weapons`:** this mod.
- **`BinaryNest_Weapons_Named`:** the [Named Weapons](named-weapons.md) add-on. It requires this mod, and its name makes it load afterwards. This is the same setup as Farming and Cooking.

## Plan

There are 12 weapon types and 24 High Tech weapons, plus 7 grenades, mines and charges. That makes 31 High Tech items, not counting ammo. The 13 named weapons, including both a bow and a crossbow, bring the total to 44. Models, animations and sounds will probably take more work than the XML, so start with placeholders.

1. **Phase 1, prototypes:** test Farsight, the Power Scythe, the Volley Crossbow, the Siren Grenade and the Arc Mine using debug-spawned items. Change any design that doesn't work.
2. **Phase 2, first complete path:** the materials, Prototype Bench, Prototype Engineering, both rifles and both blades. Test it from finding Trinitite to crafting a weapon.
3. **Phase 3, other melee weapons:** clubs, sledgehammers, spears, knuckles and batons.
4. **Phase 4, other ranged weapons:** the bow, crossbow, pistols, machine guns and shotguns.
5. **Phase 5, grenades and mines:** finish the Siren Grenade and Arc Mine, then add the Stasis Grenade, Nova Grenade and Punch Mine.
6. **Phase 6, charges:** prototype the Caustic Charge's cloud. Test the Breaching Charge, then decide whether to include it.
7. **Phase 7, launchers:** prototype Hailstorm's reload, then finish both launchers and their rockets.
8. **Phase 8, balance:** compare every weapon with T3 in and out of its niche, including perks, mods, ammo types and multiplayer. Test explosives for damage to bases, crafting cost, perks and multiplayer.
9. **Phase 9, custom assets:** replace the placeholder models, effects and sounds.

Named weapons have [their own plan](named-weapons.md#plan).

## Open questions

- How much Trinitite and how many Prototype Components should one weapon cost?
- How many grenades, mines or charges should one batch make, and how large should their stacks be?
- How much damage should the Breaching Charge do to blocks, especially inside land claims?
- How many Prototype Engineering levels should there be, and in what order should weapons and explosives unlock?
- Does the Prototype Bench need fuel, or only its tool add-ons?
- Should repairs also need a Repair Kit?
- Are the working names final?
