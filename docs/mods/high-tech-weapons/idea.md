# High Tech Weapons: Idea

**Status:** v0.1 implementing. See the [roadmap](roadmap.md) for what each version adds.

**Add-on:** [Wasteland Relics](../wasteland-relics/idea.md)

This page describes what the mod is for and what it adds. It changes as the mod grows. Exact values, recipes and unlock levels are in each version's spec, such as the [v0.1 spec](v0.1/spec.md).

## Summary

A new weapon tier above steel, built from materials found only in the wasteland and crafted at a new station. Each weapon type gets **two** High Tech weapons. Each is very good in some situations and worse in others, so players choose between them instead of just taking the next upgrade. There are also three grenades, two mines and two charges. Most do a specific job, and the Nova Grenade is the simple, high-damage option. [Wasteland Relics](../wasteland-relics/idea.md) come after this tier.

There are 12 weapon types and 24 High Tech weapons, plus 7 grenades, mines and charges. That makes 31 High Tech items, not counting ammo. The 13 Wasteland Relics, including both a bow and a crossbow, bring the total to 44.

## Goals

- Add a fourth step to weapon progression: stone/pipe → iron → steel → **High Tech**. Wasteland Relics come last.
- Give players a real choice between the two weapons of each type.
- Give endgame players a reason to go to the wasteland, and to keep going back.
- Make the weapons look like salvaged, improvised prototypes that fit the 7 Days to Die world.

## How it fits with vanilla

- **Tier name:** High Tech is the tier above steel. Items use T4 in their internal names.
- **Vanilla tiers are uneven:** most melee weapons have T0, T1 and T3, so High Tech is their fourth tier. Most guns have T0 to T3, so it's their fifth.
- **Batons stop at T2:** vanilla has no T3 baton. Balance the High Tech batons against the steel melee weapons, not against the Stun Baton.
- **Armour is uncommon:** only a few zombies have their own armour. Ignoring armour can be a bonus, but not a weapon's main strength. Being poor against armour isn't enough of a drawback. This will still be true with [New Zombie Types](../new-zombies/idea.md), because Glassbacks will be uncommon.
- **Explosives mostly focus on blast damage:** that's why most of ours do something different.
- **Vanilla stays the same:** vanilla skill limits, recipes, unlocks and weapon books keep working as before.

## Materials

Names are working names.

| Material | Type | Source | Used for |
| --- | --- | --- | --- |
| **Trinitite** | Raw | Wasteland surface rocks and underground veins | All High Tech weapons and explosives, repairs and special ammo |
| **Prototype Components** | Raw | Military and tech loot in the wasteland | Mostly guns and powered weapons |
| **Trinitite Alloy** | Crafted | Trinitite + forged steel | Frames, blades and heads |
| **Power Core** | Crafted | Trinitite + Prototype Components | Powered weapons and launchers, but not grenades, mines or charges |

Trinitite is real glass formed by the first nuclear test. Having two raw materials means players need to both mine and loot. The raw materials stay **wasteland-only**: they aren't sold by traders, given as quest rewards or dropped by zombies.

## Prototype Bench

The new crafting station. It's crafted at the workbench using a small amount of both raw materials, so players need to visit the wasteland first. It's upgraded with tool add-ons, like the [Expanded Cooking](../expanded-cooking/idea.md) stations. The bench and add-ons unlock one at a time through Prototype Engineering:

| Bench or add-on | Used for |
| --- | --- |
| **Prototype Bench** (no add-on needed) | Trinitite Alloy and the add-ons |
| **Induction Coil** | Melee weapons |
| **Precision Lathe** | Guns, launchers, bows, crossbows, special ammo, grenades, mines and charges |
| **Core Calibrator** | Power Cores, and later relic building for Wasteland Relics |

A recipe can only need one add-on. Weapons that use Power Cores need the Induction Coil or Precision Lathe, and the Core Calibrator is needed to craft the Power Core.

## Unlocks and crafting

- **High Tech weapon skills:** each of the 12 weapon types has its own High Tech skill, such as **High Tech Rifles**. It uses the same books as the vanilla skill, and starts once the vanilla skill is full. It unlocks both weapons of its type together and sets their quality, up to Q6. **High Tech Explosives** also unlocks grenades, mines and charges.
- **Prototype Engineering:** works like an advanced Forge Ahead. It unlocks the bench, then its add-ons, then relic building for [Wasteland Relics](../wasteland-relics/idea.md). Its magazines are only found in the wasteland. It doesn't unlock weapons or set their quality.
- **Perks:** each weapon keeps its type's vanilla perk tags, so existing builds still work.
- **Weapon recipes:** High Tech materials plus the matching vanilla weapon parts. Higher qualities cost more materials, so lower ones are still worth making. Q6 also needs Legendary Parts, like vanilla T3.
- **Grenade, mine and charge recipes:** craft these in batches, mostly from Trinitite and gunpowder. They don't use Power Cores, so players are less likely to hoard them.
- **Crafting or finding:** crafting lets players choose a weapon and reach Q6. They can also find some High Tech items in tough wasteland loot.
- **Repairs:** use Trinitite, so there's always a use for it.

To craft a High Tech rifle, for example, a player needs:

1. **High Tech Rifles** to unlock the recipe and set its quality.
2. **A Prototype Bench with the Precision Lathe.** Someone in the group needs enough Prototype Engineering to craft them.
3. **High Tech parts and wasteland materials.** If the rifle uses Power Cores, someone also needs the Core Calibrator to craft the cores.

In co-op, one player can build the bench for everyone, while each player specialises in different weapons.

**Why not raise the vanilla limits?** Vanilla unlock and quality effects stop at the end of their level range. Going past the old limits would lock vanilla recipes unless we extended those effects. Recipes from other mods could also lock. Separate skills avoid this, but there are still some compatibility risks:

- Mods that replace or change the same books could stop our changes from working.
- Mods that raise a vanilla limit should be fine, because ours still start at 50, 75 or 100.
- If a mod lowers a vanilla limit below our start level, that High Tech skill can never start.

## Loot

High Tech items only appear in tough wasteland loot, and only once the player has unlocked the Prototype Bench and reached a high loot stage. They aren't in trader stock or quest rewards.

| Item | Can it be found? |
| --- | --- |
| **Weapons** | Yes: rare, random and Q1–Q3. Players may find one before they can craft that type, because loot doesn't check High Tech weapon skills. |
| **Grenades and mines** | Yes: more common than weapons, in small stacks. Loot doesn't check High Tech Explosives, so players may find them before they can craft them. |
| **Special ammo** (Trinitite Slugs, Trinitite Grenade Shells, Hailstorm Rockets and Tankbuster Rockets) | Yes: more common than weapons, in small stacks. Players can find it before they can craft it. |
| **Charges** | No, craft-only, at least until the Breaching Charge is balanced. |
| **Prototype Engineering magazines and Prototype Components** | Yes, wasteland only. They don't need the bench unlocked, because players need them to unlock and build it. |

Judgement and the launchers are always found empty, and special ammo has its own loot rolls, so players have to find or craft it.

## Ammo

- High Tech weapons use vanilla ammo of the matching type, except Judgement and the launchers.
- **Trinitite Slug:** Judgement's only ammo.
- **Trinitite Grenade Shell:** the FBI Tactical Shotgun's special round. It's fired in an arc and explodes on whatever it hits, but only one fits at a time, and it wears the gun out twice as fast.
- **Hailstorm Rocket and Tankbuster Rocket:** each launcher only uses its own rocket, so the launchers keep their separate roles.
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
| **Machine gun** (Fortitude) | **Spool Gun** | Horde defence: damage builds during sustained fire | Takes 1.5 seconds to spin up, inaccurate from the hip, slows you, long reload |
| | **Burst Carbine** | POIs: accurate on the move, and the third shot of each burst hits harder | Small magazine, lower sustained damage |
| **Rifle** (Perception) | **Judgement** | Tough targets at medium range: one massive shot | One round, about a 4-second reload, special ammo |
| | **Farsight** | Open ground and towers: damage rises with distance | Worse than T3 up close |
| **Shotgun** (Strength) | **Scorcher** | Groups: sets enemies on fire and **Cauterises** them | Low impact damage, so burning enemies can still reach you |
| | **FBI Tactical Shotgun** | Emergencies: a pump-action shotgun whose shells knock down enemies in front of you, with a grenade barrel for a Trinitite Grenade Shell | Damage drops off after about 8 m; slow reload; grenade shells load one at a time and wear it out twice as fast |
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

**Judgement and Farsight:** these need different jobs, so they don't both become "the long-range rifle". Judgement is for tough targets at medium range. It pierces armour, but doesn't shoot through several enemies; that's [The Penetrator](../wasteland-relics/idea.md)'s ability. Farsight's damage rises with distance, so it only beats the T3 sniper far away.

**Laser Sword:** make it look like a converted industrial cutter with a short, flat beam, not a lightsaber. Use existing item wear for its power cost, so it doesn't need a battery system. It can't cause bleeding, but keeps its other Blades perk bonuses.

**Spears:** both use normal melee attacks. Throwing belongs to [Return of the Throwing Spears](../throwing-spears/idea.md). Vanilla spear power attacks already pierce one enemy with the Penetrating Shaft book. The Rail Lance pierces more and doesn't need the book. Decide whether the book adds to this.

**Gyro Bat and Overload Rod:** the Gyro Bat's bonus carries over between enemies. The Overload Rod's charge stays on one target.

**Nova Grenade:** this is a direct upgrade to the Contact Grenade, with about twice the damage and a slightly larger blast. It does more enemy damage than Dynamite, but keeps the Contact Grenade's low block damage, so it doesn't replace Dynamite for breaking blocks. The Siren Grenade's explosion should do clearly less damage, so it doesn't replace the Nova Grenade.

**Using explosives with other weapons:** the Siren Grenade and Arc Mine should set up other attacks. For example, lure a group that hasn't noticed you for the Seismic Hammer, or shock enemies and finish them with the Power Scythe.

**Siren Grenade:** the first version is for ambushes. It lures awake zombies that haven't noticed the player. It can help in POIs, but it doesn't lure sleeping zombies, so they need to be awake first. Luring zombies that are already chasing the player is in the [roadmap's backlog](roadmap.md#later-versions).

**Breaching Charge:** it mustn't make PvP raids too easy or let players skip straight to POI loot. Limit its damage and test it against land claims. Leave it out if that isn't enough.

### Effects on special zombies

These effects help against the special zombies in [New Zombie Types](../new-zombies/idea.md), and give players in a group different roles. They work as extras, so every weapon must still be worth using without that mod.

| Effect | Used by | What it does | Best against |
| --- | --- | --- | --- |
| **Crack** | Rocket Hammer and Seismic Hammer power attacks | Breaks a shell for about 10 seconds, so everyone can do full damage. Rocket Hammer's lasts longer, while Seismic Hammer's affects a group. | Glassback, the Monolith |
| **Cauterise** | Laser Sword, Scorcher and Caustic Charge | Stops regeneration, including on vanilla radiated zombies. | Knitter, radiated zombies |
| **Disrupt** | Arc Baton's charged hits and the Arc Mine | Turns off auras and hit-back shocks for about 5 seconds. Uncharged Arc Baton hits still get shocked. | Shepherd, Livewire, the Warden |
| **Anchor** ⚠ | Stasis Pike and Stasis Grenade | Stops leaps while the target is slowed | Lunger |
| **Grounded** | Reactive Gauntlets | Reduces shock damage to the player and turns it into extra charge | Livewire, the Warden |

- **Separate mods:** this mod adds the Crack, Disrupt and Anchor buffs, and New Zombie Types checks for them by name. Grounded reacts to New Zombie Types' shock buff. It must not cause errors if that mod isn't installed.
- **Knockdowns:** players mustn't be able to keep zombies down forever, including Infernals, which resist knockdowns.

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

## How it's built

- **XML first.** Only use C# where XML can't do something, and keep it small. High Tech Weapons now has its own DLL, because the combined mod already needs EAC turned off for other parts. Follow the [C# modding guide](../../guides/csharp-modding.md).
- **Placeholders first.** Models, animations and sounds will probably take more work than the XML, so start with tinted vanilla models, icons and effects. Custom art follows the [art guide](../../guides/art-guide.md).

## Out of scope for now

- **Robotics:** they're more complex than normal weapons, so they can be looked at later. Until then, the batons are Intellect's only High Tech weapons.
- **Remote detonators:** none were found in the vanilla item or block files, so they would probably need C#.
- **A T3 baton** to fill the vanilla gap.
- **Throwable High Tech spears.**
- **Energy ammo and weapon batteries.**

## Inspiration

- **Darkness Falls:** late-game weapon progression that continues past vanilla. We're using the idea of that progression, not its materials, weapons or names. That means no titanium and no full set of laser weapons.
- Prototype and salvaged technology in post-apocalyptic games.

## Mod structure

- **`BinaryNest_Weapons`:** this mod.
- **`BinaryNest_Weapons_Relics`:** the [Wasteland Relics](../wasteland-relics/idea.md) add-on. It requires this mod, and its name makes it load afterwards. This is the same setup as Farming and Cooking.
- **`BinaryNest_Zombies`:** [New Zombie Types](../new-zombies/idea.md), a separate mod. It works with this mod, but neither needs the other.

## Open questions

Questions about exact values are in each version's spec, such as the [v0.1 open questions](v0.1/spec.md#open-questions).

- Are the working names final?
