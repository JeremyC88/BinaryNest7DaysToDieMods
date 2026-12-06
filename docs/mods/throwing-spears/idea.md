# Return of the Throwing Spears

**Status:** v0.1 implementing. See the [roadmap](roadmap.md) for what each version adds.

## Summary

Adds a new Throwing Spear at each spear tier (stone, iron, steel). It works like the old spear did: the primary attack is still a normal melee attack, but the secondary (power) attack throws the spear. Thrown spears can be picked back up from the ground, from blocks, and from zombie bodies, the same way arrows can.

## Goals

- Bring back throwing spears as a playable option, without taking anything away from the current vanilla spears.
- Keep the melee attack, so the spear is still useful up close and doesn't feel like a weaker bow.
- Make a throw feel like a commitment: a big hit from range, but until you get it back you're unarmed (or on your next weapon).
- Make getting the spear back feel natural: walk up to it, or get it from the body.

## How it fits with vanilla

- Each throwing spear is a **separate item** next to the vanilla spear at the same tier, not a replacement. Players choose which one to carry.
- They use the vanilla spear models, the Spears crafting skill, the Spear Hunter perk and magazines, and the same recipes. Vanilla spears don't change.
- The game still has the old thrown-spear code, so the spears reuse it, with a small code fix.

## Weapon tiers

| Weapon | Based on | Notes |
| --- | --- | --- |
| **Stone Throwing Spear** | Stone Spear | Early game, cheap to make, so losing one isn't a big deal |
| **Iron Throwing Spear** | Iron Spear | Mid game, more throw damage and range |
| **Steel Throwing Spear** | Steel Spear | Late game, highest damage |

## How it should work

- **Primary attack:** the same melee attack as the vanilla spear at that tier.
- **Secondary (power) attack:** throws the spear as a projectile. It does more damage than a melee power attack, but the spear leaves your hand. There's no melee power attack.
- **After the throw:** the spear sticks into whatever it hits, like an arrow, and can be picked up again.
- **Retrieval:**
  - Stuck in a block or lying on the ground: walk up and pick it up.
  - Stuck in a zombie or animal: get it back from the body.
- **Durability:** each throw (and each melee hit) uses up some durability, so spears still wear out and need repairing.
- **Quality and mods:** the spear keeps its quality and any mods when thrown and picked back up.

## Out of scope for now

- Changes to the vanilla spears.
- New perks just for throwing (maybe later).
- Other thrown weapons, such as throwing knives or axes.

## Inspiration

- The throwable spears from older 7 Days to Die alphas, before throwing was removed.
- Throwing spears and javelins in other survival games.
- Vanilla arrows and crossbow bolts, for how projectiles stick and get picked up again.

## Mod structure

- **`BinaryNest_ThrowingSpears`:** this mod. The XML and a small DLL are in one modlet, because throwing doesn't work without the code fix. So it needs EAC turned off.

## Open questions

Questions about exact values are in each version's spec, with the [v0.1 decisions](v0.1/spec.md#decisions) and [open questions](v0.1/spec.md#open-questions).

- Should the Steel Throwing Spear get extra armour penetration on a throw?
- Should the spear perk get new throw-related bonuses later?
- Could this fit into [Wasteland Relics](../wasteland-relics/idea.md) later, for example a unique spear that comes back to you?
