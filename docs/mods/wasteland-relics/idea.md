# Wasteland Relics

**Status:** Designing

**Requires:** [High Tech Weapons](../high-tech-weapons/idea.md)

## Summary

The final weapon tier, above [High Tech](../high-tech-weapons/idea.md). There's one Wasteland Relic for each weapon type, except bows and crossbows, which share a type but get one each. Each has its own special ability. Players collect relic fragments from tough wasteland POIs, and later from bosses, then craft the weapon at the Prototype Bench.

## Goals

- Give players something exciting to chase: a "legendary" moment when a relic drops.
- Make each weapon feel different, instead of just having bigger numbers.
- Keep them rare enough to stay special, without relying on luck alone.
- Tie exploration to crafting at the end of the weapon progression.

## How players get them

1. **Find Relic Fragments** in tough wasteland POIs, and later from bosses. Each fragment is for a specific Wasteland Relic.
2. **Craft the weapon** at the Prototype Bench with the Core Calibrator. It needs about five matching fragments, plus Power Cores, Trinitite Alloy and Legendary Parts.
3. **Or find a Complete Relic**, a very rare drop that replaces all five fragments. The other materials are still needed.

**Relic building** is the last [Prototype Engineering](../high-tech-weapons/v0.1/spec.md#prototype-engineering) unlock. It comes after the bench and its add-ons, at level 35, and unlocks every Wasteland Relic recipe. This mod raises the skill's maximum from 25 to 35. Players can collect fragments before then.

Unlike High Tech weapons, finished Wasteland Relics don't drop as loot, and traders don't sell them, their fragments or their relics. [Boss POIs](../../ideas/boss-pois.md) can become a source later, but this mod doesn't have to wait for them.

## Balance rules

- **Power:** about 10–15% better than High Tech.
- **Ability:** each weapon breaks one normal rule of its weapon type.
- **Drawback:** most weapons should have one. In the table below, some are part of the ability and others still need deciding.
- **Keep abilities unique:** High Tech weapons shouldn't use a Wasteland Relic's main ability. For example, no High Tech shotgun uses kill streaks, and Judgement doesn't shoot through several enemies.

## Weapons

Names are working names, except One Man Army and The Penetrator, which are from the original idea, and The Redeemer.

| Type | Name | Ability |
| --- | --- | --- |
| **Club** | **Lights Out** | Headshot kills stun nearby enemies |
| **Sledgehammer** | **Aftershock** | The shockwave hits again a second later |
| **Spear** | **Opening Statement** | The first hit on each enemy does massive damage; later hits on that enemy do less |
| **Knuckles** | **Glass Jaw** | Damage rises as your health drops, but healing is weaker while they're equipped |
| **Baton** | **Dead Circuit** | Killing a shocked enemy spreads the shock to others nearby |
| **Blade** | **Grave Tithe** | Kills heal you, but your max stamina is lower while it's held |
| **Bow/crossbow** | **Hush** (bow) | A kill while crouched makes your next shot do double damage; standing up loses the bonus |
| | **The Redeemer** (crossbow) | Dropping below 25% health makes your next shot do massive damage, and you recover some health if it kills. Long cooldown, and normal shots are weaker than other High Tech crossbow shots |
| **Pistol** | **Dead Man's Hand** | Five headshots in a row make the next shot devastating; a miss resets the count |
| **Machine gun** | **Last Stand** | Firing while still builds damage resistance; moving removes it |
| **Rifle** | **The Penetrator** | Shots go through several enemies and some blocks, with extra headshot damage |
| **Shotgun** | **One Man Army** | Bigger magazine, faster reload, and a kill streak that builds a damage or speed buff |
| **Launcher** | **Final Notice** ⚠ | Enemies killed by its rockets explode too, but you take more blast damage while holding it |

⚠ = needs a prototype before we commit to it.

Notes:

- **Opening Statement:** "first hit" means your first hit on that enemy, even if it's already hurt. Use a marker buff on each enemy to track this instead of checking its health. Vanilla already checks for buffs on a target, but test it with weapon damage. Decide when the marker wears off, and whether it's separate for each player.
- **Hush:** vanilla has triggers for crouching and standing. Test kills where the arrow lands after the player stands up.
- **The Redeemer:** a last-chance weapon that gives the player one shot to turn a fight around, then has to recharge. This sets it apart from Glass Jaw, whose damage keeps rising as health drops, and Grave Tithe, which heals on every kill.
  - **Design:** keep it original. It's a heavy, salvaged crossbow with glowing Trinitite parts. It must not copy the Unreal Tournament weapon with the same name: no launcher, guided missile, nuke-like blast, or copied or lookalike art, sounds or text. Don't mention Unreal in the item description or promotion. Before selling the mod or using the name in its branding, do a trademark search and get legal advice.
  - **How it should work:** it fires one bolt at a time. Firing the powered-up shot uses the bonus and starts the cooldown, even if it misses. Switching weapons or reconnecting mustn't reset the cooldown. Only a kill from that bolt heals the player.
  - **What to test:** vanilla has health checks, kill triggers and healing effects. Test whether the bonus stays with the bolt in flight, whether misses use it, and whether other kills can wrongly trigger the heal. Test it in multiplayer too.
- **Dead Man's Hand:** decide whether body shots reset the count as well as misses.
- **Final Notice:** the extra explosions can't set off more, so one kill can't clear a whole horde or cause lag. Like the other launchers, its rockets and extra explosions should do very little block damage. Two things need testing:
  - **Extra explosions:** vanilla only uses the `Explode` action in a Twitch effect. Test where the blast happens, how the chain limit works, who gets XP and how it works in multiplayer.
  - **Drawback:** vanilla only uses `ExplosionIncomingDamage` to reduce blast damage, so test whether it can increase it.
- **Spear that returns when thrown:** this idea stays with [Return of the Throwing Spears](../../ideas/throwing-spears.md), because it depends on throwing working first.

More ability ideas for later weapons or changes:

- On-kill effects (heal, stamina back, explosions, a temporary buff)
- On-hit effects (bleed, fire, shock, knockdown, slow)
- Passive effects while held (move speed, damage resistance)
- Ammo effects (penetration, ricochet, splash damage)
- Cursed weapons with a bigger drawback

Robotics are out of scope for now, the same as in High Tech Weapons. Grenades, mines and charges don't have Wasteland Relic versions because they're used up.

## Inspiration

- Legendary or unique items in looter shooters (Borderlands, Diablo)
- Rare loot and late-game weapon progression in other 7 Days to Die overhauls, such as Darkness Falls. Our names, weapons and abilities should be our own.

## Game systems involved

- `items.xml`: Relic Fragments, Complete Relics and the Wasteland Relics. Weapons can use `Extends` to inherit from a suitable vanilla or High Tech weapon, then override its stats, name and look. Probably fixed at quality 6.
- `recipes.xml`: Prototype Bench recipes, with one version using fragments and another using a Complete Relic.
- `progression.xml`: raise Prototype Engineering's maximum from 25 to 35 and add the relic building unlock. Check that the main mod's unlocks still work at the new levels.
- `item_modifiers.xml`: built-in mods that can't be removed, if an ability needs them.
- `buffs.xml`: triggered effects (on kill, on hit, while held).
- `loot.xml`: fragments and very rare Complete Relics in tough wasteland POIs. Use the same biome requirement as High Tech materials for these POI drops.
- **Boss drops:** later, bosses from [New Zombie Types](../../ideas/new-zombies.md#working-with-the-weapon-mods) can drop fragments. That mod loads after this one and adds the drops to its own loot only when this mod is installed, so this mod doesn't need to change its bosses.
- `quests.xml`: possibly guaranteed fragments from [Boss POIs](../../ideas/boss-pois.md) later.
- `Localization.csv`: names, descriptions and flavour text.
- **Assets:** a unique tint, effect and icon, so each weapon can be recognised at a glance. Custom models can come later.

This is a separate modlet, `BinaryNest_Weapons_Relics`, so it loads after `BinaryNest_Weapons`. Its README and `ModInfo.xml` should say it needs High Tech Weapons.

## Plan

Start after the [first complete High Tech path](../high-tech-weapons/roadmap.md) works.

1. **Phase 1:** make One Man Army as a test, with stats, one special buff, and a debug way to spawn it.
2. **Phase 2:** add The Penetrator and work out a reusable pattern for abilities.
3. **Phase 3:** add fragments, Complete Relics, the relic building unlock, recipes and loot for those two weapons. Update `adminSkillMagazine` to use the new maximum. Test the full path and balance the drop rates.
4. **Phase 4:** add the other 11 Wasteland Relics as their weapon types are added to High Tech. Prototype Final Notice's extra explosions once the High Tech launchers work.
5. **Phase 5:** give each weapon its own look (colour, effects, icon and possibly a model).
6. **Phase 6:** test the boss drops from New Zombie Types and add Boss POI drops when those mods are ready.

## Open questions

- Can players repair, scrap or add mods to these weapons?
- Should the stats be fixed, or vary a little between crafted weapons?
- Can players craft more than one of the same Wasteland Relic?
- Should fragment drops depend on loot stage, POI tier or both? Should they also use the [High Tech skill check](../high-tech-weapons/v0.1/spec.md#loot-rules)? If so, should Complete Relics use it too?
- Which POIs drop fragments for each weapon, and can players trade duplicates with each other?
- Should locked Wasteland Relic recipes be visible from the start, or stay hidden until Prototype Engineering unlocks them?
- Should Final Notice use Hailstorm Rockets, Tankbuster Rockets or its own ammo?
- For The Redeemer, how much damage should its powered-up shot do, how much should it heal, and how long should the cooldown be? Does the bonus expire if it isn't used, or if the player heals above 25% first?
- What drawbacks should Lights Out, Aftershock, Dead Circuit, The Penetrator and One Man Army have?
- The weapons are now called Wasteland Relics, so should Complete Relics get a different name, so players don't mistake one for a finished weapon? Relic Fragments are probably clear enough.
- Bosses can drop fragments, and bosses may appear outside the wasteland. Is "Wasteland Relics" still the right name if some come from elsewhere?
