# Return of the Throwing Spears (BinaryNest_ThrowingSpears)

**Stone, Iron and Steel Throwing Spears, for testing only.** This is v0.1 on the [roadmap](../../docs/mods/throwing-spears/roadmap.md), from the [Throwing Spears idea](../../docs/mods/throwing-spears/idea.md). Each spear stabs like the vanilla spear at its tier, and its power attack throws it. Pick it back up afterwards. The [v0.1 spec](../../docs/mods/throwing-spears/v0.1/spec.md) has the values and the [v0.1 testing doc](../../docs/mods/throwing-spears/v0.1/testing.md) has the tests. Nothing is balanced yet.

**Version:** 0.1.0 (not yet tested in game)
**Requires:** nothing
**Built against:** V3.4.0 (b10)
**Code:** has a DLL (`BinaryNest.ThrowingSpears.dll`), so **EAC must be turned off**. With EAC on, the game skips the whole mod
**Multiplayer:** the server and every client need the mod

## What's in it

| Spear | Internal name | Unlocks with | Throw damage |
| --- | --- | --- | --- |
| **Stone Throwing Spear** | `meleeWpnSpearT0StoneThrowingSpear` | Spears crafting skill 1, like the Stone Spear | 3.85x its melee damage |
| **Iron Throwing Spear** | `meleeWpnSpearT1IronThrowingSpear` | Spears crafting skill 11, like the Iron Spear | 3.85x its melee damage |
| **Steel Throwing Spear** | `meleeWpnSpearT3SteelThrowingSpear` | Spears crafting skill 36, like the Steel Spear | 3.85x its melee damage |

- **Attack:** the same stab as the vanilla spear at that tier.
- **Power attack:** hold to wind up, let go to throw. Holding for 1 second throws furthest. A quick tap still throws a short way.
- **Getting it back:** a spear that hits a block or the ground stays there. Look at it and press the interact key. A spear in a zombie or animal drops on the ground when the body goes. A thrown spear shows on the compass and map.
- **Quality, durability and mods** stay on the spear through a throw and pickup.
- **Recipes** cost the same as the vanilla spear at each tier.
- Icons are the vanilla spear icons with a gold tint. The models are the vanilla spears.

Nothing is in loot or traders.

## The code

The game still has the old thrown-spear action (`ThrownWeapon`), but it has a bug: the thrown spear loses its item data the moment it leaves your hand, so it does no damage and gives back an empty item. The DLL fixes that with four small Harmony patches, which also fix throws that don't start. The source is in [src/BinaryNest.ThrowingSpears](../../src/BinaryNest.ThrowingSpears/).

| Patch | What it does |
| --- | --- |
| `ItemActionThrownWeapon.instantiateProjectile` | Gives the thrown spear its own copy of the item, so it keeps its damage, quality, durability and mods |
| `ItemActionThrownWeapon.ExecuteAction` | Makes a quick tap throw at the minimum strength instead of dropping the spear at your feet |
| `ItemActionThrownWeapon.CancelAction` | Makes the first throw work after you pick the spear up or switch back to it |
| `ItemActionThrownWeapon.StartHolding` | Makes the next throw work after you switch weapon while charging one |

To rebuild it: `dotnet build src/BinaryNest.ThrowingSpears -c Release`. The build copies the DLL here. It finds the game from `tools/deploy-mods.local.txt`, the `BINARYNEST_7D2D_DIR` environment variable or `-p:GameDir=...`.

## Testing it

1. Close the game and run `tools/deploy-mods.ps1`.
2. Start the game with EAC off, in a new test world.
3. Open the console (F1) and check for `[BinaryNest.ThrowingSpears] Loading`.
4. Use the creative menu, or `giveself meleeWpnSpearT0StoneThrowingSpear 1 1 true false`, to get a spear. The testing doc has the full tests.

## Removing it

Not tested yet. A save will still contain any throwing spears you made.
