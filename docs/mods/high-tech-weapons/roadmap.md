# High Tech Weapons: Roadmap

What each version of [High Tech Weapons](idea.md) adds, at a high level. Each version has its own spec, with the exact details, and its own testing doc. Work that isn't in a version yet goes in the [backlog](#later-versions).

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
| [v0.1](#v01-the-full-high-tech-weapon-set) | The full High Tech weapon set, with custom models and icons | Implementing |
| [Later versions](#later-versions) | Backlog | Not scheduled |

---

## v0.1: The full High Tech weapon set

**Status:** Implementing. **Spec:** [v0.1 spec](v0.1/spec.md). **Tests:** [v0.1 testing](v0.1/testing.md)

**What it adds:** a complete path from the wasteland to every High Tech weapon, with custom models and icons. Effects and sounds stay vanilla.

- **4 materials:** Trinitite (mined in the wasteland), Prototype Components (looted in the wasteland), Trinitite Alloy and Power Cores
- **A new workstation:** the Prototype Bench, with 3 add-ons
- **13 new skills:** Prototype Engineering, with its own magazines, and 12 High Tech weapon skills that use the vanilla weapon books
- **24 weapons:** two for each of the 12 weapon types
- **7 explosives:** 3 grenades, 2 mines and 2 charges
- **4 special ammo types:** the Trinitite Slug, the Trinitite Grenade Shell for the FBI Tactical Shotgun, and two launcher rockets
- **Wasteland-only loot** for materials, magazines, weapons, ammo, grenades and mines
- **Custom models** for every weapon, explosive, ammo item and material, plus the bench, its add-ons and the Trinitite boulder
- **Custom inventory icons** for every item, including the Prototype Engineering magazine

**Tasks:**

- [x] Build the Phase 1 prototypes, and confirm the main ideas in game
- [x] Stage 1: build the risk checks, and pass them in single-player
- [x] Stage 2: build the materials, bench, add-ons and unlocks
- [x] Stage 3: build both rifles and Trinitite Slugs
- [x] Stage 4: build High Tech Blades and both blades
- [x] Stage 5: build the High Tech loot
- [x] Build the other 20 weapons, explosives, launchers and rockets (Phases 3–7)
- [x] Rebuild the Concussion Cannon as the FBI Tactical Shotgun, a pump-action shotgun with Trinitite Grenade Shells (Ekalb's idea). Rename it and redo its XML, recipe, loot, model, icon, poster card and README entry, following the [spec](v0.1/spec.md#fbi-tactical-shotgun)
- [ ] Finish the remaining Phase 1 checks
- [ ] Pass the loot checks on a dedicated server
- [ ] Pass the Phase 2 tests
- [ ] Pass the Phase 3–7 tests
- [ ] Decide whether to keep the Breaching Charge, after testing it against land claims
- [ ] Stage 6: balance, random stats, mod restrictions, descriptions and README updates
- [ ] Test removing the mod from a save, and add the result to the README
- [x] Make draft models, with previews, in [art/drafts/high-tech-models](../../../art/drafts/high-tech-models/)
- [ ] Finish the custom models, and fit each one to its vanilla base weapon's animations. The grips and directions match vanilla. Still to do: bake the stencils into the textures, add LODs and check the fit in game
- [x] Show the bench's add-ons on its model
- [x] Export the models through Unity to a `.unity3d` bundle, and point the XML at them
- [ ] Make custom inventory icons, based on the models, including a cover for the Prototype Engineering magazine. Done: all 24 weapons, including the FBI Tactical Shotgun (made with Krea 2 from the [icon prompts](../../../art/drafts/high-tech-models/icon-prompts.md)), the bench, the magazine, Trinitite, the ore blocks, both grenades, the Arc Mine and the Caustic Charge. Still to do: the Punch Mine, ammo (including the Trinitite Grenade Shell), rockets, Components, Alloy, Power Cores and the bench add-ons
- [ ] Check every model and icon in game
- [ ] Pass the acceptance checklist
- [ ] Release v0.1.0

---

## Later versions

The backlog: work for after v0.1, in no particular order. Nothing here has a version until it's chosen for the next one. New roadmap items go here.

- **Effects:** follow the [effects plan](v0.1/spec.md#effects). Reuse vanilla effects, and make a stasis burst, a ground shockwave and a glowing material for the Laser Sword.
- **Sounds:** custom sounds for the weapons and explosives.
- **Trinitite ore texture:** the ore uses oil shale's texture. Either choose a vanilla terrain texture that no ore uses, which works in XML, or make a glassy green Trinitite texture. Custom terrain textures probably need C#, so check what's possible in the current game version first.
- **Tech container:** a custom container, such as a computer or server, that gives Prototype Components. There's no vanilla loot list for tech containers.
- **Caustic Charge cloud:** a real lingering cloud, instead of poisoning everything in its blast. Vanilla's lingering area only damages players, so this needs more work.
- **Grounded:** the Reactive Gauntlets' protection against shocks. It reacts to the shock buff in [New Zombie Types](../new-zombies/idea.md), so build it with that mod.
- **Knockdown limits:** shorter knockdowns on Infernal, Fused and Bulwark zombies, once `Ragdoll` has been tested against Infernals.
- **Siren Grenade upgrade:** lure zombies that are already chasing the player, and decide whether it should lure sleeping zombies too. The game's lure AI won't start if a zombie already has a target, so this needs C#, and EAC turned off. Put it in a small optional modlet, so the main mod stays XML-only and the ambush version still works without it. Follow the [C# modding guide](../../guides/csharp-modding.md).
  - **Balance:** limit how many zombies it lures, for how long and how often. Decide whether it works on blood moons, bosses and special zombies. Players mustn't be able to keep pulling a horde away from their base.
  - **Testing:** check that zombies go back to chasing the player afterwards. Test performance with large groups, multiplayer and dedicated servers.
