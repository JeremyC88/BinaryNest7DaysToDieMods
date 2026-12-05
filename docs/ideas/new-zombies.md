# New Zombie Types

**Status:** Designing

**Works with:** [High Tech Weapons](../mods/high-tech-weapons/idea.md) and [Wasteland Relics](../mods/wasteland-relics/idea.md), but doesn't need either

## Summary

Adds **Fused**, a new zombie tier above Infernal, then special zombies and bosses with their own abilities. Different weapons work better against different zombies, especially [High Tech Weapons](../mods/high-tech-weapons/idea.md). The first zombies use XML and vanilla models. Entirely new enemy types come later.

## Goals

- Keep late game threatening once players have strong gear.
- Add more variety to hordes and POIs.
- Reward players for choosing the right weapon, without making them need one particular weapon.
- Give each High Tech weapon at least one zombie it's a strong choice against.
- Give groups a reason to use different weapons together.
- Add bosses that are worth fighting. When Wasteland Relics is installed, they can drop relic fragments for [Wasteland Relics](../mods/wasteland-relics/idea.md).

## How it fits with vanilla

Checked against the V3.4.0 (b10) game files and code.

- **Tiers:** vanilla goes from normal to Feral, Radiated, Charged and Infernal, but not every zombie has every tier.
- **Weapon resistance:** `PhysicalDamageResist` can use the tags of the weapon that hit the zombie. Insect swarms already have different resistance to `ranged` and other attacks. We can use vanilla tags such as `blunt` and `ranged`, or add our own. This only covers physical damage, not effects such as burning.
- **Blast damage:** entities can change the explosion damage each body part takes. Cops take double.
- **Effect resistance:** `BuffResistance` can resist effects by name. The 23 entity classes with 75% knockdown resistance are all Infernals.
- **Regeneration:** radiated zombies start healing when they're damaged. Some buffs can block this, and it stops at 80% health.
- **Leaping:** spider zombies use the `Leap` AI task.
- **Ranged attacks:** `RangedAttackTarget` sets minimum and maximum distances. Chuck's attack reaches 43 m.
- **Explosions:** Cops and Demolishers use `EntityZombieCop`. Cops do 500 block damage, and Demolishers do 5,000.
- **Auras:** a vanilla buff uses `selfAOE` to affect nearby targets. This hasn't been tested on zombies.

## Fair play rules

1. **No hard counters:** no zombie is completely immune to a weapon type. A poor choice of weapon must still be able to kill it.
2. **Several answers:** each zombie has more than one strong High Tech option and at least one vanilla option. Players without High Tech Weapons must have a fair chance.
3. **Easy to recognise:** each zombie needs its own colour, sound or effect, so players know what they're facing before they choose a weapon.
4. **Limited numbers:** start with one or two kinds of special in a group. Limit auras, area effects and the number of Skitters.
5. **Protect bases:** Powderkegs and Lobbers do very little block damage. Don't reuse the Cop or Demolisher block damage.
6. **Keep materials wasteland-only:** none of these zombies drop Trinitite or Prototype Components, because some appear outside the wasteland.

## Fused tier

Fused are wasteland zombies with Trinitite fused into their bodies. They come after Infernal and have about 35% more health. These are starting values:

| Build | Infernal health | Fused health |
| --- | --- | --- |
| **Slim** | 1,600 | About 2,200 |
| **Normal** | 1,700 | About 2,300 |
| **Strong** | 2,500 | About 3,400 |
| **Tough** | 3,000 | About 4,000 |

They start in the wasteland, then join late-game blood moons.

## Phase 1: special zombies (vanilla models)

These use changed vanilla zombies and XML, with no C#. Names are working names. All of them need testing.

- **⚠** = needs a prototype before we commit to it.
- **★** = uses a [High Tech weapon effect](../mods/high-tech-weapons/idea.md#effects-on-special-zombies).

| Zombie | Ability | Strong High Tech choices | Weak High Tech choices | Vanilla options |
| --- | --- | --- | --- | --- |
| **Glassback** | A Trinitite shell resists everything except `blunt` weapons until it's cracked | Rocket Hammer★, Seismic Hammer★, Skullbreaker, Judgement | Flechette SMG, Power Scythe | Clubs, sledgehammers, steel knuckles, AP ammo |
| **Knitter** | Heals quickly unless its regeneration is blocked | Laser Sword★, Scorcher★, Caustic Charge★ | Arc Baton, slow damage | The vanilla `modGunMeleeRadRemover` mod, or burst damage |
| **Skitters** | A small, fast pack with low health | Power Scythe, Gyro Bat, Volley Crossbow, Spool Gun, Hailstorm, Nova Grenade | Judgement, Overload Rod | Shotguns, machine guns |
| **Bulwark** | About 5,000 health; resists knockdown, stun and slows | Judgement, Overload Rod, Rocket Hammer, Tankbuster, Punch Mine | Seismic Hammer, Stasis Pike, Concussion Cannon | Sniper rifles, rockets |
| **Lunger** | Leaps at the player from a distance | Stasis Pike★, Stasis Grenade★, Burst Carbine, Concussion Cannon; Rail Lance in doorways | Judgement, Torsion Bow | Shotguns, or guns with `modGunCrippleEm` |
| **Lobber** | Slow, but launches radiation pools from up to about 40 m | Farsight, Torsion Bow | Short-range weapons | Sniper rifles, bows |
| **Shepherd** ⚠ | Frail, but strengthens nearby zombies | Farsight, Coil Pistol, Rail Lance, Arc Baton★, Arc Mine★; Siren Grenade to lure the others away, if they haven't noticed you yet | Spool Gun fired into the crowd | Scoped headshots |
| **Livewire** ⚠ | Shocks players who hit it with melee weapons | Reactive Gauntlets★, Arc Baton★, any gun | Gyro Bat, Power Scythe | Guns, bows |
| **Powderkeg** | Explodes when badly hurt; takes double blast damage | Burst Carbine, Hailstorm, Nova Grenade; Stasis Grenade to escape | Overload Rod, Hydraulic Gauntlets | Guns, or grenades from a distance |
| **Hollow** ⚠ | Takes less headshot damage | Hydraulic Gauntlets, Overload Rod, Flechette SMG, Spool Gun | Skullbreaker, Coil Pistol | Body shots, shotguns |
| **Listener** ⚠ | Sees poorly, but hears very well | Coil Pistol, Torsion Bow, Siren Grenade | Spool Gun, rockets | Bows, silenced guns |

Every High Tech weapon is a strong choice against at least one of these zombies. So is every grenade, mine and charge except the Breaching Charge, which is for walls, doors and safes. Check this again if a zombie or weapon changes.

### Zombie notes

- **Glassback:** start its shell at 60 armour, the same as a Demolisher, against weapons without the `blunt` tag. `TargetArmor` effects, including AP ammo, should help against the shell without removing all of it. Keep Glassbacks uncommon, so armour piercing is a bonus and not a must-have. Crack removes the shell for everyone for a short time.
- **Knitter:** base its healing on `buffRadiatedRegen`, including the vanilla buffs that block it. Use a separate buff if it needs to heal faster or above 80% health.
- **Skitters:** set a pack size that doesn't slow blood moons down. They should be easy to kill one at a time, but dangerous together.
- **Bulwark:** knockdown resistance might not stop the `Ragdoll` action. Give Bulwarks a separate limit if our weapons use it.
- **Lobber:** it doesn't run away or try to keep its distance, so the first version doesn't need new AI. Its pools only hurt players.
- **Shepherd:** its bonus shouldn't stack with other Shepherds. It must end soon after the Shepherd dies, is disrupted or moves away.
- **Livewire:** only melee hits should trigger the shock, not guns, bows, explosives or damage over time. Add a short cooldown so fast weapons don't trigger it on every hit. Uncharged Arc Baton hits still get shocked.
- **Powderkeg:** give players a warning and time to get away before it explodes. Test whether its blast hurts other zombies. If it does, players can use it against groups.
- **Hollow:** it takes less headshot damage, not none.
- **Listener:** test its sight and hearing for both sleeping and awake zombies, including on blood moons.

### Mixed groups

| Group | What it makes players decide |
| --- | --- |
| **Shepherd + Skitters** | Clear the pack, or go straight for the Shepherd? |
| **Glassback + Lobber** | Can you crack the shell up close while under fire from range? |
| **Bulwark + Lungers** | Can you save big shots for the Bulwark without ignoring the Lungers? |
| **Powderkeg + Skitters** | Can you set off the Powderkeg near the pack? This depends on whether its blast hurts other zombies. |

Don't put Livewires and Glassbacks together early on. Cracking the shell in melee would also mean getting shocked, which could feel unfair.

## Bosses

Start with changed vanilla models in Phase 1d. Bosses are rare and guarantee good loot, but still follow the fair play rules.

| Boss | Fight |
| --- | --- |
| **The Monolith** | A huge Glassback whose shell grows back at set health levels. Crack it again each time, or use armour piercing. |
| **The Matriarch** ⚠ | Calls waves of Skitters. Clear the groups while still damaging her. Spawning Skitters may need more than XML. |
| **The Warden** ⚠ | Strengthens nearby zombies and shocks melee attackers. Disrupt it, or fight from range. |

Each can drop relic fragments when Wasteland Relics is installed. Build the Monolith first, because it uses the shell from Phase 1. The bosses can also be used in [Boss POIs](boss-pois.md).

## Phase 2: new enemy types

These may need new models, animations or C#:

- **Splitter:** breaks into Skitters when killed. Test whether a game event can do this before using C#. Limit the number of Skitters, and don't let them split again.
- **Shieldbearer:** blocks attacks from the front, so players need to flank it or knock it off balance. This probably needs C#.
- **Burrower:** digs under defences and comes up nearby. This needs C#, animations and strict limits so it doesn't ruin players' bases.

More ideas to think about later include enemies that can climb.

## Working with the weapon mods

This mod must work on its own, with High Tech Weapons, and with both weapon mods.

- **Weapon effects:** High Tech Weapons adds buffs such as Crack and Disrupt. Zombies check for those buffs by name. If the weapons mod isn't installed, zombies keep their abilities and players can use the vanilla options. Test that missing buff names don't cause errors.
- **Weapon tags:** resistances use vanilla tags first, so they work on weapons from vanilla and other mods. Use our own tags only when vanilla doesn't have a suitable one.
- **Relic drops:** name this mod `BinaryNest_Zombies`, so it loads after `BinaryNest_Weapons_Relics`. Put the relic loot changes inside a conditional XML patch that uses `mod_loaded('BinaryNest_Weapons_Relics')`. Without Wasteland Relics, bosses drop their normal loot. Test that the loot loads without errors both ways.

## Technical checks

| Feature | What to check |
| --- | --- |
| **Weapon resistance** | Do tagged resistances work on zombies for melee, guns, bows and explosives? How do `TargetArmor`, AP ammo and perks affect them? |
| **Glassback shell** | Can a buff turn the resistance on and off reliably, including in multiplayer? Do all clubs, sledgehammers and knuckles, including High Tech ones, have the `blunt` tag? |
| **Knitter healing** | Does its healing work with the vanilla blocking buffs, Cauterise and damage over time? |
| **Fused and Bulwark control** | How do knockdown, stun, slow and `Ragdoll` each affect them? Can players keep them down forever? |
| **Lunger** | Does Anchor stop the `Leap` task without breaking movement, and does leaping work again afterwards? |
| **Lobber** | Can its attack reach 40 m reliably? Do its pools only hurt players, without much block damage? |
| **Shepherd** | Does `selfAOE` affect nearby zombies but not players? Does the bonus end properly, and how do several Shepherds affect performance? |
| **Livewire** | `onOtherAttackedSelf` triggers when something attacks an entity, with the attacker as `other`. Vanilla doesn't use it to give a zombie's attacker a buff, so test this. Can it tell melee from ranged, explosive and damage-over-time hits? Check that the cooldown works. |
| **Powderkeg** | Test its health trigger, warning time, double blast damage and low block damage. Does its blast hurt other zombies? |
| **Hollow** | The Demolisher has a `DamageModifier` for `head`. Does changing it reduce headshot damage for melee, guns and bows? |
| **Listener** | Do `SightRange`, `AINoiseSeekDist` and the sleeper settings work as expected? Does the Siren Grenade attract it? |
| **Boss summons** | Can a game event spawn Skitters for the Matriarch and Splitter, with a strict limit? |
| **Separate mods** | Test this mod alone, with High Tech Weapons, and with both weapon mods. Check for missing buffs, items or loot errors. |
| **Performance and multiplayer** | Test large groups and blood moons in single-player and on a dedicated server. |

## Inspiration

- **Vanilla:** its zombie tiers, and zombies that leap, spit, regenerate or explode.
- **Darkness Falls:** its new enemy types and harder tiers. We're using the idea of stronger late-game enemies. Our enemies, names and abilities should be our own.

## Game systems involved

- `entityclasses.xml`: new entity classes using `extends` from existing zombies, with changes to health, resistances, blast damage, AI, senses, size, look and loot.
- `entitygroups.xml`: where and how often new zombies spawn (biomes, hordes, POI sleepers).
- `gamestages.xml`: when Fused and special zombies join blood moons and wandering hordes.
- `buffs.xml`: shells, regeneration, auras, hit-back shocks and other abilities.
- `items.xml`: zombie attacks and projectiles, such as the Lobber's radiation pool.
- `loot.xml`: boss loot, with relic drops only when Wasteland Relics is installed.
- `gameevents.xml`: possible Skitter spawning for the Matriarch and Splitter.
- `Localization.csv`: names.
- **Assets:** tints, sounds and effects at first, so each type is easy to recognise.
- **Phase 2:** Unity assets, animation controllers, and maybe C# for AI tasks. C# needs EAC off, so keep it in its own small modlet if possible.

## Plan

1. **Phase 1a, first prototypes:** make Glassback, Knitter and Skitters, and spawn them with the debug menu. Test resistances, blocked healing and group fights. Test vanilla weapons first, then each matching High Tech weapon once it's built. Prototype Livewire, Shepherd, Hollow and Listener early too, and change any that don't work.
2. **Phase 1b, spawns:** make one Fused zombie. Add it and the first working specials to wasteland and late-game spawn groups. Test difficulty, performance and base damage in normal play and on blood moons.
3. **Phase 1c, full set:** add the rest of the Fused tier and the remaining Phase 1 specials, then test the mixed groups.
4. **Phase 1d, bosses:** make the Monolith, then the Warden and the Matriarch if their prototypes work. Use them in [Boss POIs](boss-pois.md) and add the optional relic drops once Wasteland Relics has fragments.
5. **Phase 2, new enemy types:** test the Splitter's game event first, then choose between the Shieldbearer and the Burrower.

## Open questions

- Which vanilla zombies should each special and boss be based on?
- What colour, sound or effect should each type have, so players can tell them apart?
- Apart from the Bulwark, how much health should each special have? How much should the bosses have?
- At what game stage should each type start? How often should they spawn in the wasteland, POIs, wandering hordes and blood moons?
- Should Fused zombies replace some vanilla spawns at high game stages, or be added on top?
- How many specials and Skitters can a group have?
- How strong should each ability be, and how long should its warning or cooldown last?
- How many relic fragments should each boss drop, and for which weapons? Should Complete Relics be possible?
- How hard should it get, and should there be a config option for difficulty?
- Are the working names final?
