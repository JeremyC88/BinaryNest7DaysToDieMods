# Named Weapons

**Status:** Designing

**Requires:** [High Tech Weapons](high-tech-weapons.md)

## Summary

The final weapon tier, above [High Tech](high-tech-weapons.md). There's one named weapon for each weapon type, each with its own special ability. Players collect relic fragments from tough wasteland POIs, and later from bosses, then craft the weapon at the Prototype Bench.

## Goals

- Give players something exciting to chase: a "legendary" moment when a relic drops.
- Make each weapon feel different, instead of just having bigger numbers.
- Keep them rare enough to stay special, without relying on luck alone.
- Tie exploration to crafting at the end of the weapon progression.

## How players get them

1. **Find Relic Fragments** in tough wasteland POIs, and later from bosses. Each fragment is for a specific named weapon.
2. **Craft the weapon** at the Prototype Bench with the Core Calibrator. It needs about five matching fragments, plus Power Cores, Trinitite Alloy and Legendary Parts.
3. **Or find a Complete Relic**, a very rare drop that replaces all five fragments. The other materials are still needed.

Finished named weapons don't drop as loot, and traders don't sell them, their fragments or their relics. [Boss POIs](boss-pois.md) can become a source later, but this mod doesn't have to wait for them.

## Balance rules

- **Power:** about 10–15% better than High Tech.
- **Ability:** each weapon breaks one normal rule of its weapon type.
- **Drawback:** most weapons should have one. In the table below, some are part of the ability and others still need deciding.
- **Keep abilities unique:** High Tech weapons shouldn't use a named weapon's main ability. For example, no High Tech shotgun uses kill streaks, and Judgement doesn't shoot through several enemies.

## Weapons

Names are working names, except One Man Army and The Penetrator, which are from the original idea.

| Type | Name | Ability |
| --- | --- | --- |
| **Club** | **Lights Out** | Headshot kills stun nearby enemies |
| **Sledgehammer** | **Aftershock** | The shockwave hits again a second later |
| **Spear** | **Opening Statement** | The first hit on each enemy does massive damage; later hits on that enemy do less |
| **Knuckles** | **Glass Jaw** | Damage rises as your health drops, but healing is weaker while they're equipped |
| **Baton** | **Dead Circuit** | Killing a shocked enemy spreads the shock to others nearby |
| **Blade** | **Grave Tithe** | Kills heal you, but your max stamina is lower while it's held |
| **Bow/crossbow** | **Hush** (bow) | A kill while crouched makes your next shot do double damage; standing up loses the bonus |
| **Pistol** | **Dead Man's Hand** | Five headshots in a row make the next shot devastating; a miss resets the count |
| **Machine gun** | **Last Stand** | Firing while still builds damage resistance; moving removes it |
| **Rifle** | **The Penetrator** | Shots go through several enemies and some blocks, with extra headshot damage |
| **Shotgun** | **One Man Army** | Bigger magazine, faster reload, and a kill streak that builds a damage or speed buff |

Notes:

- **Opening Statement:** "first hit" means your first hit on that enemy, even if it's already hurt. Use a marker buff on each enemy to track this instead of checking its health. Vanilla already checks for buffs on a target, but test it with weapon damage. Decide when the marker wears off, and whether it's separate for each player.
- **Hush:** vanilla has triggers for crouching and standing. Test kills where the arrow lands after the player stands up.
- **Dead Man's Hand:** decide whether body shots reset the count as well as misses.
- **Spear that returns when thrown:** this idea stays with [Return of the Throwing Spears](throwing-spears.md), because it depends on throwing working first.

More ability ideas for later weapons or changes:

- On-kill effects (heal, stamina back, explosions, a temporary buff)
- On-hit effects (bleed, fire, shock, knockdown, slow)
- Passive effects while held (move speed, damage resistance)
- Ammo effects (penetration, ricochet, splash damage)
- Cursed weapons with a bigger drawback

Explosives and robotics are out of scope for now, the same as in High Tech Weapons.

## Inspiration

- Legendary or unique items in looter shooters (Borderlands, Diablo)
- Rare loot and late-game weapon progression in other 7 Days to Die overhauls, such as Darkness Falls. Our names, weapons and abilities should be our own.

## Game systems involved

- `items.xml`: Relic Fragments, Complete Relics and the named weapons. Weapons can use `Extends` to inherit from a suitable vanilla or High Tech weapon, then override its stats, name and look. Probably fixed at quality 6.
- `recipes.xml`: Prototype Bench recipes, with one version using fragments and another using a Complete Relic.
- `item_modifiers.xml`: built-in mods that can't be removed, if an ability needs them.
- `buffs.xml`: triggered effects (on kill, on hit, while held).
- `loot.xml`: fragments and very rare Complete Relics in tough wasteland POIs. Use the same biome requirement as High Tech materials for these POI drops.
- `entityclasses.xml`: later, bosses from [New Zombie Types](new-zombies.md) that drop fragments or relics.
- `quests.xml`: possibly guaranteed fragments from [Boss POIs](boss-pois.md) later.
- `Localization.csv`: names, descriptions and flavour text.
- **Assets:** a unique tint, effect and icon, so each weapon can be recognised at a glance. Custom models can come later.

This is a separate modlet, `BinaryNest_Weapons_Named`, so it loads after `BinaryNest_Weapons`. Its README and `ModInfo.xml` should say it needs High Tech Weapons.

## Plan

Start after the [first complete High Tech path](high-tech-weapons.md#plan) works.

1. **Phase 1:** make One Man Army as a test, with stats, one special buff, and a debug way to spawn it.
2. **Phase 2:** add The Penetrator and work out a reusable pattern for abilities.
3. **Phase 3:** add fragments, Complete Relics, recipes and loot for those two weapons. Test the full path and balance the drop rates.
4. **Phase 4:** add the other nine named weapons as their weapon types are added to High Tech.
5. **Phase 5:** give each weapon its own look (colour, effects, icon and possibly a model).
6. **Phase 6:** add boss and Boss POI drops when those mods are ready.

## Open questions

- Can players repair, scrap or add mods to these weapons?
- Should the stats be fixed, or vary a little between crafted weapons?
- Can players craft more than one of the same named weapon?
- Should fragment drops depend on loot stage, POI tier or both?
- Which POIs drop fragments for each weapon, and can players trade duplicates with each other?
- Should named weapon recipes always be visible, or unlock when the player finds a fragment?
- What drawbacks should Lights Out, Aftershock, Dead Circuit, The Penetrator and One Man Army have?
