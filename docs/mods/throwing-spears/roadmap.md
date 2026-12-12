# Return of the Throwing Spears: Roadmap

What each version of [Return of the Throwing Spears](idea.md) adds, at a high level. Each version has its own spec, with the exact details, and its own testing doc. Work that isn't in a version yet goes in the [backlog](#later-versions).

**Version statuses:**

| Status | Meaning |
| --- | --- |
| **Proposed** | The version's contents are listed here, but there's no spec yet |
| **Writing spec** | Its spec is being written |
| **Spec ready** | The spec is agreed, and this page has the version's task checklist |
| **Implementing** | It's being built |
| **Testing** | It's built and being tested in game. Fixes and balance changes happen here |
| **Completed** | Every task is done and the version is released |

| Version | Theme | Status |
| --- | --- | --- |
| [v0.1](#v01-three-throwing-spears) | Three throwing spears that can be picked back up | Implementing |
| [Later versions](#later-versions) | Backlog | Not scheduled |

---

## v0.1: Three throwing spears

**Status:** Implementing. **Spec:** [v0.1 spec](v0.1/spec.md). **Tests:** [v0.1 testing](v0.1/testing.md)

**What it adds:** all three throwing spears, crafted and unlocked like the vanilla spears, with vanilla models, icons, animations and sounds.

- **3 weapons:** Stone, Iron and Steel Throwing Spears. Melee on the attack, a throw on the power attack
- **Pickup:** from blocks and the ground, and from bodies once they're gone
- **Quality, durability and mods** kept through a throw
- **3 recipes and unlocks** in the vanilla Spears crafting skill
- **A small DLL** with four Harmony patches, because the game's thrown weapon code loses the item in flight and can ignore the next throw

**Tasks:**

- [x] Phase 1: find the old thrown spear setup, and check what still works in the game code
- [x] Build all three spears, recipes, unlocks and descriptions in XML
- [x] Build the Harmony fix for the thrown item, and the minimum throw strength
- [ ] Pass the throw and pickup tests with the Stone Throwing Spear
- [ ] Pass the quality, durability and mods tests
- [ ] Pass the Iron and Steel tests, and the crafting and unlock tests
- [ ] Test multiplayer on a dedicated server with a client connected
- [ ] Decide on the open questions in the [spec](v0.1/spec.md#open-questions), after testing
- [ ] Balance damage, stamina and durability
- [ ] Test removing the mod from a save, and add the result to the README
- [ ] Pass the acceptance checklist
- [ ] Release v0.1.0

---

## Later versions

The backlog: work for after v0.1, in no particular order. Nothing here has a version until it's chosen for the next one. New roadmap items go here.

- **Throw animation:** a proper wind-up and throw, if the vanilla spear animations don't have one. Check in v0.1 testing first.
- **Sounds:** a throw whoosh and an impact sound, instead of the melee swing sound.
- **Trail or glow:** an effect so a thrown spear is easy to find, beyond the compass marker.
- **Custom icons:** icons that show a throwing spear, instead of the tinted vanilla icons.
- **Loot and traders:** add the spears to loot and trader stock at the right game stages.
- **Throw perks:** throw-specific bonuses in the Spear Hunter perk, if the shared melee bonuses aren't enough.
- **Corpse loot:** put a spear stuck in a body into the body's loot, instead of dropping it when the body goes. Needs more C#.
- **Saving stuck spears:** keep spears stuck in blocks through a save and reload, if testing shows they're lost.
- **Wasteland Relics:** a unique spear that comes back to you, in [Wasteland Relics](../wasteland-relics/idea.md).
