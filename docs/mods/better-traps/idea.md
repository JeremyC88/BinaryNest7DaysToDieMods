# Better Traps

**Status:** Idea.

## Summary

Adds new traps for defending a base and setting ambushes, built from scrap like the rest of the wasteland. Examples are a hunter's trap that clamps a zombie's leg and holds it, saw blades hidden in a floor or wall that spring out when something comes close, and spring-loaded rams that knock zombies back. Each trap does one job well: holding, cutting, pushing or luring. Traps work best in combination, so players can plan a kill corridor instead of only stacking spikes.

## Goals

- Give base defence more choices than spikes, blade traps, dart traps, electric fences and turrets.
- Add traps that **control** zombies (hold, slow, push or lure them), not just damage them, so traps combine with each other and with the player's weapons.
- Fit the setting: handmade, salvaged and a bit grim. Hunting gear, farm machinery, saw blades, car springs and propane, not sci-fi.
- Keep upkeep: traps wear out, break or need re-arming, so they're a cost to manage, not something to build once and forget.
- Keep as much as possible XML-only, and put anything that needs C# in a separate optional modlet.

## How it fits with vanilla

- Vanilla has spikes and barbed wire (damage on touch), the blade trap, dart trap and turrets (powered), the electric fence, landmines, and trap doors that drop when stepped on. It also has pressure plates, tripwires and motion sensors to switch powered blocks on.
- New traps use the same crafting skill, perks and books as vanilla traps (Electrician and the trap magazines), and the same workbench recipes, so they sit beside the vanilla ones.
- **Useful game systems:**
  - Any block can give a buff to anything that walks on it (`BuffsWhenWalkedOn`), zombies included. A buff can stop movement (`DisableMovement`), slow it, make it bleed or knock it down. This is how the holding and slowing traps work in XML.
  - The spikes' block class does damage on touch and takes wear from each hit. That gives traps a built-in lifespan.
  - Powered traps switch on when a pressure plate, tripwire or motion sensor triggers. A model can play a different animation when switched on, so a blade can stay hidden until then.
  - Trap doors already drop when stepped on, which suits pit traps.

## Trap ideas

A brainstorm, grouped by what each trap does. The "How" column says which game system each one would use. Exact numbers go in the spec.

### Holding and slowing

| Trap | What it does | How |
| --- | --- | --- |
| **Hunter's Trap** | A steel jaw trap that clamps the first zombie to step on it and holds it in place for a few seconds, with some bleeding. It has to be re-armed (repaired) after a few catches | A floor block with `BuffsWhenWalkedOn`: a short buff with `DisableMovement` and bleeding, on the spikes' class so each catch wears it down. Shorter holds on ferals, radiated and bosses. Check that `DisableMovement` stops zombie AI |
| **Snare Wire** | Barbed tangle wire that slows everything walking through it, but doesn't stop it | `BuffsWhenWalkedOn` with a strong `WalkSpeed` and `RunSpeed` slow |
| **Caltrops** | Cheap scattered spikes that cause bleeding and a limp | Low-health damage blocks with a bleeding buff and a small slow. They break quickly |
| **Tar Pit** | A floor of sticky tar that slows zombies badly. A Molotov sets it alight for a short time | A slow buff on walk. Lighting it could swap it to a burning version that uses vanilla's campfire burn buff, then burns out back to tar. Check how to swap the block on fire |
| **Leg Breaker** | A heavy hinged plate that snaps a zombie's legs, so it crawls | A buff that damages the legs hard enough to cripple. Check whether vanilla's leg dismemberment or crawling can be set off by a buff |

### Blades

| Trap | What it does | How |
| --- | --- | --- |
| **Floor Saw** | A saw blade hidden flush in a floor slot. It rises and spins when triggered, then sinks back | A powered trap like the blade trap, with a model that shows only the slot while off. Triggered by a pressure plate, tripwire or motion sensor |
| **Wall Saw** | The same, hidden in a wall panel, cutting at leg or waist height | As above, placed on a wall |
| **Pendulum Scythe** | A rusty scythe blade on an arm that swings across a corridor from the ceiling | A powered trap with a swinging animation. Damage on touch while it's on |
| **Mower Deck** | A salvaged ride-on mower deck, fixed blade-down over a gap, that shreds anything crawling or walking under it | A powered damage block. Good against crawlers and dogs |
| **Self-triggering Saws** | Floor and wall saws that sense zombies on their own, with no plate or wiring | Needs C#: a block that checks for zombies nearby and plays its attack. Optional modlet |

### Pushing and impact

| Trap | What it does | How |
| --- | --- | --- |
| **Spring Ram** | A car-spring piston in a wall that punches zombies back and knocks them down | A powered trap with a hit animation. The knockdown would use a buff that ragdolls the zombie. Check that a buff can do this |
| **Log Ram** | A spiked log that swings down once from the ceiling when a tripwire is cut. Big damage and knockback, then it has to be re-hung | One-use: the block breaks or swaps to a "sprung" version after it fires |
| **Pit Trap** | A trap door over a pit of spikes, wood or iron | Vanilla trap door over spike blocks, sold as a kit or a single multi-block |

### Shooting and fire

| Trap | What it does | How |
| --- | --- | --- |
| **Tripwire Shotgun** | A sawn-off shotgun fixed to a post, fired by a tripwire. One or two shots, then reload it with shells | Like the dart trap, firing shotgun shells. Unlike the vanilla shotgun turret, it needs no power and isn't automatic |
| **Bolt Trap** | A crossbow on a tripwire that fires one heavy bolt | Like the dart trap, with crossbow bolts as ammo |
| **Flame Vent** | A floor vent that bursts fire upward when triggered, using gas cans as ammo | A powered launcher-style trap firing a short flame burst, or a burning buff on walk while it's on |
| **Live Floor Plate** | A scrap metal plate wired to power that shocks and stuns whatever stands on it | A powered block that gives the shocked buff on walk while it's on |

### Explosives and alarms

| Trap | What it does | How |
| --- | --- | --- |
| **Propane Tripwire** | A propane tank rigged to a tripwire. A big blast, and one use | A tripwire-triggered explosive block, like a landmine. Damages blocks too |
| **Can Rattle Alarm** | Tin cans on a string that rattle when something walks through. Warns the player, but also draws zombies | A noise-making tripwire. Check whether a block can make noise that zombies hear |
| **Meat Bait** | A hook of rotting meat that draws nearby zombies, to lead them onto traps | A lure. Check whether the game's distraction effects can be used by a block, or whether this needs C# |

## Balance rules

- **Control traps do little damage, and damage traps don't control.** A Hunter's Trap holds a zombie, but doesn't kill it. Combining traps is what makes a strong defence.
- **Upkeep:** every trap wears with use, and one-use traps must be re-armed. Re-arming costs materials, not just time.
- **Big zombies resist control.** Ferals, radiated zombies and bosses are held and slowed for less time, so a corridor of Hunter's Traps can't make a blood moon easy.
- **Players get hurt too.** A player who walks into their own trap gets the same effect, as with vanilla spikes. Make traps easy to spot when placing them, and let players see armed traps clearly.
- **Hidden traps cost more**, because the zombies can't see them either.

## How players get them

To decide in the spec. Options:

- Unlocked through the vanilla trap magazines and the Electrician perk, alongside the vanilla traps.
- Simple, unpowered traps (Hunter's Trap, Caltrops, Snare Wire) early, from a hunting-themed book or workbench recipes.
- Some parts only from loot, such as saw blades and car springs, so better traps come from exploring.

## Out of scope for now

- Changes to the vanilla traps.
- Traps that need zombie AI changes, such as decoys that zombies attack, except in the optional C# modlet.
- Automated turrets: vanilla already has them.

## Inspiration

- Vanilla blade traps, spikes, dart traps and trap doors.
- Hunting gear: leg-hold traps, snares and deadfalls.
- Booby traps from war and survival films: tripwire guns, swinging logs and pit traps.
- Kill corridors that players already build in 7 Days to Die.

## Mod structure

- **`BinaryNest_BetterTraps`:** the traps that work in XML: the holding, slowing, powered blade, ram, shooting and explosive traps.
- **An optional C# modlet** for traps that trigger themselves or change zombie behaviour, such as self-triggering saws and Meat Bait. It needs EAC turned off. Follow the [C# modding guide](../../guides/csharp-modding.md).
- **Models:** each trap needs a custom model, and the hidden blades need animations for hidden and attacking. Follow the [art guide](../../guides/art-guide.md).

## Open questions

- Does `DisableMovement` actually stop a zombie walking, or only the player? The Hunter's Trap depends on it.
- Can a buff knock a zombie down, or cripple its legs?
- Which traps are in the first version? A first set could be the Hunter's Trap, Snare Wire, Floor Saw, Wall Saw and Tripwire Shotgun.
- Should the hidden saws stay powered traps, or are they worth the C# for self-triggering?
- Does the Tar Pit's fire need C#, or can it swap blocks in XML?
- How easy should armed traps be to see, for the player and for other players in multiplayer?
