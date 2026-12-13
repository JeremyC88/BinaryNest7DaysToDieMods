# Visible Coop Chickens (BinaryNest_CoopChickens)

**See the chickens in your chicken coop.** This is v0.1 on the [roadmap](../../docs/mods/coop-chickens/roadmap.md), from the [Visible Coop Chickens idea](../../docs/mods/coop-chickens/idea.md). The [v0.1 spec](../../docs/mods/coop-chickens/v0.1/spec.md) has the details and the [v0.1 testing doc](../../docs/mods/coop-chickens/v0.1/testing.md) has the tests.

**Version:** 0.1.0, not yet tested in game
**Requires:** nothing
**Built against:** V3.4.0 (b10)
**Code:** has a DLL (`BinaryNest.CoopChickens.dll`), so **EAC must be turned off**. With EAC on, the game skips the whole mod
**Multiplayer:** the server and every client need the mod

## What it does

- **Chickens:** each chicken in a coop's chicken slots appears at the coop, up to 6. Four stand in front of it, three of them pecking at the ground now and then, and with the Nesting Box two more sit on its roofs. They're the vanilla chicken, a bit smaller.
- **A wider Chicken Run:** the Chicken Run now fences in the whole front of the coop, so the chickens have room. It's built from the coop's own textures, and the coop's size doesn't change.
- **Feed pile:** a pile of feed by the feeder shows roughly how much feed is left, and disappears when there's none.
- **Hungry chickens:** with no feed, the chickens stop pecking, and one squawks now and then. Zombies can't hear the squawks.

The chickens are only for show: they can't be hit, picked up or harvested, and the coop works exactly as in vanilla.

## Files

| File | What it does |
| --- | --- |
| `Config/blocks.xml` | Stops the coop showing the vanilla Chicken Run, so the mod can show the wide one |
| `Config/sounds.xml` | Adds the squawk sound, without the noise zombies hear |
| `BinaryNest.CoopChickens.dll` | The chickens, run, feed pile and squawks |

## Removing it

Nothing is saved, so the mod can be removed at any time. Coops go back to the vanilla run.
