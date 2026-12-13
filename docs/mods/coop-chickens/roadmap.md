# Visible Coop Chickens: Roadmap

What each version of [Visible Coop Chickens](idea.md) adds, at a high level. Each version has its own spec, with the exact details, and its own testing doc. Work that isn't in a version yet goes in the [backlog](#later-versions).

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
| [v0.1](#v01-chickens-wide-run-and-feed) | Chickens, the wide run and feed | Testing |
| [Later versions](#later-versions) | Backlog | Not scheduled |

---

## v0.1: Chickens, the wide run and feed

**Status:** Testing (built, not yet run in game). **Spec:** [v0.1 spec](v0.1/spec.md). **Tests:** [v0.1 testing](v0.1/testing.md). **Mod:** [BinaryNest_CoopChickens](../../../Mods/BinaryNest_CoopChickens/README.md)

**What it adds:** the whole idea.

- **Up to 6 chickens** at the coop, one for each chicken in its slots: 4 on the ground at the front and 2 sitting on the roofs. They're the vanilla chicken, shown smaller, with its own animations
- **The wide run:** the Chicken Run is rebuilt as wide as the coop's footprint, in code, from the coop's own textures. The vanilla run no longer shows
- **The feed pile** by the feeder, which shrinks as the feed runs low
- **Stressed chickens** when the coop is out of feed, with an occasional squawk that doesn't attract zombies
- **A DLL** with one Harmony patch and two components, plus small `blocks.xml` and `sounds.xml` changes

**Tasks:**

- [x] Research the coop model, the chicken and how the coop shows its mod parts. See the spec's [technical findings](v0.1/spec.md#technical-findings)
- [x] Build the mod: chickens, wide run, feed pile, stress and squawks
- [ ] Phase 1: chickens appear, are the right size and stand in the right spots (tests A)
- [ ] Phase 2: animation, pecking and sitting (tests B)
- [ ] Phase 3: the wide run and the feed pile (tests C)
- [ ] Phase 4: stress and squawks (tests D)
- [ ] Phase 5: multiplayer, many coops, and adding and removing the mod (tests E)
- [ ] Decide on the open questions in the [spec](v0.1/spec.md#open-questions), after testing
- [ ] Pass the acceptance checklist
- [ ] Release v0.1.0

---

## Later versions

The backlog: work for after v0.1, in no particular order. Nothing here has a version until it's chosen for the next one. New roadmap items go here.

- Chickens go inside the coop at night or in the rain
- Chicks appear while the coop is breeding a new chicken
- Wild chickens look different from domesticated ones
