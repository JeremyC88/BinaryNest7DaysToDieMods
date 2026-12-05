# Return of the Throwing Spears

**Status:** Idea

## Summary

Adds a new Throwing Spear at each spear tier (stone, iron, steel). It works like the old spear did: the primary attack is still a normal melee attack, but the secondary (power) attack throws the spear. Thrown spears can be picked back up from the ground, from blocks, and from zombie bodies, the same way arrows can.

## Goals

- Bring back throwing spears as a playable option, without taking anything away from the current vanilla spears.
- Keep the melee attack, so the spear is still useful up close and doesn't feel like a weaker bow.
- Make a throw feel like a commitment: a big hit from range, but until you get it back you're unarmed (or on your next weapon).
- Make getting the spear back feel natural: walk up to it, or loot it from the body.

## Weapon tiers

| Weapon | Based on | Notes |
| --- | --- | --- |
| **Stone Throwing Spear** | Stone Spear | Early game, cheap to make, so losing one isn't a big deal |
| **Iron Throwing Spear** | Iron Spear | Mid game, more throw damage and range |
| **Steel Throwing Spear** | Steel Spear | Late game, highest damage, maybe some armour penetration on throw |

Each one is a **separate item** next to the vanilla spear at the same tier, not a replacement. Players can choose which one to carry.

## How it should work

- **Primary attack:** the same melee attack as the vanilla spear at that tier (could be a little weaker to balance the throw).
- **Secondary (power) attack:** throws the spear as a projectile. It does more damage than a melee power attack, but the spear leaves your hand.
- **After the throw:** the spear sticks into whatever it hits, like an arrow, and can be picked up again.
- **Retrieval:**
  - Stuck in a block or lying on the ground: walk up and pick it up.
  - Stuck in a zombie or animal: it ends up in the corpse's loot, like arrows do.
- **Durability:** each throw (and each melee hit) uses up some durability, so spears still wear out and need repairing.
- **Quality and mods:** the spear should keep its quality and any mods when thrown and picked back up. This needs testing, because projectile ammo items don't normally keep quality.

## Inspiration

- The throwable spears from older 7 Days to Die alphas, before throwing was removed.
- Throwing spears and javelins in other survival games.
- Vanilla arrows and crossbow bolts, for how projectiles stick and get picked up again.

## Game systems involved

- `items.xml`: new items that `Extends` the vanilla stone, iron and steel spears. Keep `Action0` as the melee attack and change `Action1` so the power attack fires the spear as a projectile (look at how the old spear and vanilla bows/thrown weapons set this up).
- `item_modifiers.xml`: check that the vanilla spear mods can still be added to the new spears.
- `recipes.xml`: crafting recipes, probably close to the vanilla spear recipes at each tier.
- `progression.xml`: tie the unlocks to the same perk and magazines as the vanilla spears.
- `loot.xml`: maybe add them to loot and trader stock at the right game stages.
- `Localization.txt`: names and descriptions that explain the power attack is a throw.
- **Assets:** probably reuse the vanilla spear models. A new throw animation might be needed if the current spear animations don't have one.
- **Code (possible):** if XML alone can't do "melee on primary, throw on secondary" or can't keep the spear's quality and mods through a throw, this may need a small C# (Harmony) patch.

## Plan

1. **Phase 1:** find out how the old throwable spear was set up (old alpha `items.xml`) and what still works in the current game version.
2. **Phase 2:** make a Stone Throwing Spear with melee on primary and a throw on secondary, using a debug way to spawn it.
3. **Phase 3:** get pickup working: from blocks, the ground and corpses.
4. **Phase 4:** check quality, durability and mods survive a throw and pickup. Add code only if XML can't do it.
5. **Phase 5:** add the iron and steel versions, recipes, unlocks and balance.
6. **Phase 6:** polish: throw animation, sounds, and maybe a trail or effect so thrown spears are easy to find.

## Open questions

- Is the throw a hold-and-release power attack (charge for more range and damage), or a simple tap?
- Should a thrown spear ever break on impact (small chance), or only wear down through durability?
- How long does a thrown spear stay in the world before it disappears? Same as arrows?
- Should the spear perk get new throw-related bonuses, or just affect the throw the same way it affects melee?
- Should melee damage be lowered compared to the vanilla spear, so there's a real choice between the two?
- Can players carry several and throw them one after another, or should it be limited?
- Could this fit into [Wasteland Relics](../mods/wasteland-relics/idea.md) later, for example a unique spear that comes back to you?
