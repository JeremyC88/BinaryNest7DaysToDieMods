# Vehicle Weapons

**Status:** Idea

## Summary

Lets players fight from vehicles. Two parts: **drive-bys**, where a passenger (and maybe the driver of a bike) can fire their own handheld guns while riding, and **mounted weapons**, where a vehicle carries a fixed gun that the driver or a gunner seat controls.

## Goals

- Make vehicles useful in a fight, not just for getting away from one.
- Give multiplayer groups a reason to ride together: one drives, one shoots.
- Keep it balanced: shooting from a moving vehicle should be less accurate than standing still, and ammo still costs the same.
- Don't make horde night trivial. Driving circles around a horde while a turret mows it down should be risky or limited.

## How it could work

### Drive-bys (handheld guns)

- Passengers can hold and fire one-handed or light weapons (pistols, SMG, maybe shotguns) while seated.
- Reloading is slower, or not allowed, while riding.
- Accuracy penalty based on vehicle speed.
- The driver probably can't shoot, except maybe on the minibike or motorcycle with a pistol only, with big penalties.

### Mounted weapons

- A new vehicle with a gun built in (for example an armoured 4x4 with a roof gun), or a **vehicle mod** that adds a gun to an existing vehicle.
- Weapon options to think about: a machine gun that uses 7.62 ammo, a shotgun turret, or a reused junk turret that aims by itself.
- Ammo is loaded into the vehicle's storage or a dedicated ammo slot.
- Two ways to aim:
  - **Gunner seat:** a second player controls the gun with the camera. Best for multiplayer.
  - **Auto-turret:** the gun picks its own targets, like the vanilla junk and shotgun turrets. Works solo, and might be simpler because it can reuse turret targeting.

## How hard is it?

**Hard.** This is very likely the hardest idea on the list so far, because XML alone almost certainly can't do it.

- In vanilla, the player's held item is put away and can't be used while attached to a vehicle. Changing that means a **C# (Harmony) patch** to the player and vehicle code.
- Vehicles are built from parts listed in `vehicles.xml` (seats, engine, fuel tank, headlights, horn...). Each part type is a C# class, so a mounted gun probably needs a **new vehicle part class** written in C#.
- Aiming, firing, hit detection, sounds and effects all need to work in **multiplayer**, which means syncing between server and clients.
- A new vehicle or a visible gun on the roof needs a **Unity model** and an asset bundle.
- C# mods have to be installed on the server and every client, and need EAC turned off.

The drive-by part is likely the most doable first step: it's mostly about letting the existing gun code run while seated, rather than building new weapon systems.

## Inspiration

- Older 7 Days to Die community mods that added drive-bys or armed vehicles (worth researching what exists for the current game version and how they did it).
- Vanilla junk turret and shotgun turret, for auto-aiming and ammo handling.
- Vehicle combat in other survival games.

## Game systems involved

- `vehicles.xml`: vehicle parts, seats, and any new mounted-gun part.
- `entityclasses.xml`: a new armed vehicle entity, if we add one.
- `items.xml`: the vehicle placeable item, and maybe a mounted-gun item or vehicle mod.
- `item_modifiers.xml`: if mounted guns are a vehicle mod (like the vanilla vehicle mods).
- `recipes.xml`, `progression.xml`: crafting and unlocks, probably tied to vehicle and machine gun perks.
- `Localization.txt`: names and descriptions.
- **Code (required):** Harmony patches to allow held items while seated, plus a new vehicle part class for mounted guns. See the [C# modding guide](../../guides/csharp-modding.md).
- **Assets:** a gun model for the roof or bike, and possibly a whole new vehicle model.

## Plan

1. **Phase 1 (research):** read the decompiled vehicle and player code to see exactly where held items are disabled while seated, and look at how any existing community mods handled it.
2. **Phase 2 (drive-by prototype):** a Harmony patch that lets a 4x4 passenger fire a pistol. Single player first.
3. **Phase 3:** add the accuracy penalty, weapon limits, reload rules, and test in multiplayer.
4. **Phase 4 (mounted gun prototype):** a new vehicle part that fires a reused turret projectile, using an auto-turret style first since it needs no player aiming.
5. **Phase 5:** gunner seat aiming, ammo handling, a gun model, and balance.
6. **Phase 6:** decide whether it's a new armed vehicle, a vehicle mod for existing vehicles, or both.

## Open questions

- Start with drive-bys only, and only build mounted guns if that goes well?
- Which weapons are allowed from a seat? Pistols only, or anything one-handed? What about bows?
- Can the driver ever shoot, or only passengers?
- Mounted gun: auto-turret, gunner seat, or both?
- New armed vehicle, or a vehicle mod that fits existing vehicles?
- How do we stop it breaking horde night? Ammo cost, vehicle damage, zombies targeting vehicles more?
- Should mounted guns damage blocks, or only entities?
- Does this belong in the [Overhaul Mod](../overhaul/idea.md) only, or as its own release?
