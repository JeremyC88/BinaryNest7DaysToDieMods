# Mod Docs

Design and planning docs for each mod, organised by mod. Guides that apply to every mod, such as the [art guide](../guides/art-guide.md), are in [docs/guides](../guides/).

## Mods

| Mod | Status | Docs |
| --- | --- | --- |
| Adapting Farming | v0.2.2 released, still being tested | [idea](adapting-farming/idea.md), [roadmap](adapting-farming/roadmap.md), v0.1 [spec](adapting-farming/v0.1/spec.md) and [testing](adapting-farming/v0.1/testing.md), v0.2 [spec](adapting-farming/v0.2/spec.md) and [testing](adapting-farming/v0.2/testing.md), v0.2.1 [spec](adapting-farming/v0.2.1/spec.md) and [testing](adapting-farming/v0.2.1/testing.md), v0.2.2 [spec](adapting-farming/v0.2.2/spec.md) and [testing](adapting-farming/v0.2.2/testing.md) |
| Expanded Cooking (requires Adapting Farming) | v0.2.2 released, still being tested | [idea](expanded-cooking/idea.md), [roadmap](expanded-cooking/roadmap.md), v0.2 [spec](expanded-cooking/v0.2/spec.md) and [testing](expanded-cooking/v0.2/testing.md), v0.2.1 [spec](expanded-cooking/v0.2.1/spec.md) and [testing](expanded-cooking/v0.2.1/testing.md), v0.2.2 [spec](expanded-cooking/v0.2.2/spec.md) and [testing](expanded-cooking/v0.2.2/testing.md) |
| High Tech Weapons | v0.1 test release | [idea](high-tech-weapons/idea.md), [roadmap](high-tech-weapons/roadmap.md), v0.1 [spec](high-tech-weapons/v0.1/spec.md) and [testing](high-tech-weapons/v0.1/testing.md) |
| Wasteland Relics (requires High Tech Weapons) | Designing | [idea](wasteland-relics/idea.md) |
| Return of the Throwing Spears | v0.1 implementing | [idea](throwing-spears/idea.md), [roadmap](throwing-spears/roadmap.md), v0.1 [spec](throwing-spears/v0.1/spec.md) and [testing](throwing-spears/v0.1/testing.md) |
| Typed Storage Boxes | v0.1.0 released, still being tested | [idea](typed-storage/idea.md), [roadmap](typed-storage/roadmap.md), v0.1 [spec](typed-storage/v0.1/spec.md) and [testing](typed-storage/v0.1/testing.md) |
| New Zombie Types | Designing | [idea](new-zombies/idea.md) |
| New Boss POIs | Idea | [idea](boss-pois/idea.md) |
| Vehicle Weapons | Idea | [idea](vehicle-weapons/idea.md) |
| Armour Perk Mods | Idea | [idea](armour-perk-mods/idea.md) |
| Better Traps | Idea | [idea](better-traps/idea.md) |
| Minimap (Ekalb's idea) | Idea | [idea](minimap/idea.md) |
| Animal Companions | Idea | [idea](animal-companions/idea.md) |
| Visible Coop Chickens | v0.1 built, not yet tested in game | [idea](coop-chickens/idea.md), [roadmap](coop-chickens/roadmap.md), v0.1 [spec](coop-chickens/v0.1/spec.md) and [testing](coop-chickens/v0.1/testing.md) |
| Armour and Weapon Stands | Idea | [idea](display-stands/idea.md) |
| Survivor Trophies | Idea | [idea](trophies/idea.md) |
| Overhaul Mod | Idea | [idea](overhaul/idea.md) |

**Mod statuses:** Idea → Designing → In progress → Testing → Released

## Structure

Each mod has its own folder. High Tech Weapons is the example to copy.

```
docs/mods/
  <mod-name>/
    idea.md
    roadmap.md
    v0.1/
      spec.md
      testing.md
    v0.2/
      spec.md
      testing.md
```

A mod that's only an idea just has `idea.md`. Until it has a roadmap, its idea can keep a rough phase plan and notes on the game systems it touches. The roadmap is added once the first version is planned, and each version gets its own folder once its spec is started. When the roadmap is added, the rough plan moves into it, and the game systems notes move into the first spec.

## Document types

| Doc | What it's for | What goes in it | What doesn't |
| --- | --- | --- | --- |
| **idea.md** | The user need: what the mod is for and what it adds | Summary, goals, how it fits with vanilla, the new features at a high level, balance rules, out of scope, inspiration, mod structure and design questions. It changes as the mod grows | Exact numbers, recipes, unlock levels, XML, tests and version plans |
| **roadmap.md** | A snapshot of what each version adds | A version table, a section for each planned version with its status, a short summary with counts and links to its spec and testing doc, a task checklist from **Spec ready** onwards, and the **Later versions** backlog | Exact details, which belong in the spec |
| **v\<x.y\>/spec.md** | Exact requirements for one version | How each system works, recipes and costs, unlock levels, stats, loot, assets, files touched, build stages, technical findings, decisions and open questions about values | Test steps and results |
| **v\<x.y\>/testing.md** | Tests for one version | Setup, step-by-step tests, checklists, results so far and the acceptance checklist | Requirements, which belong in the spec |

The mod's own README in `Mods/<ModFolder>/` ships with the mod. It says what's in the build, how to install it and links to these docs.

## Roadmap rules

**Version statuses:** Proposed → Writing spec → Spec ready → Implementing → Testing → Completed

| Status | Meaning |
| --- | --- |
| **Proposed** | The version's contents are listed in the roadmap, but there's no spec yet |
| **Writing spec** | Its spec is being written |
| **Spec ready** | The spec is agreed, and the roadmap has the version's task checklist |
| **Implementing** | It's being built |
| **Testing** | It's built and being tested in game. Fixes and balance changes happen here |
| **Completed** | Every task is done and the version is released |

- **Adding to the roadmap:** new work goes in the **Later versions** backlog as a short item, without a version number. It moves into a version when that version is planned.
- **Patch versions:** fixes and balance changes to a version that's already built get a patch number, such as v0.2.1, with their own folder, spec and testing doc. The spec only covers what changes.
- **High level:** if the idea says "5 new weapons", the roadmap says which version adds which ones, such as 2 in v0.1 and 3 in v0.2.
- **Task checklist:** every version at **Spec ready** or later has one. Tick tasks off as they're done.

## Adding a new mod

1. Create `docs/mods/<mod-name>/idea.md` with these sections: **Summary**, **Goals**, **How it fits with vanilla**, the new features, **Out of scope**, **Inspiration**, **Mod structure** and **Open questions**.
2. Add the mod to the table above, and to the [root README](../../README.md).
3. When the first version is planned, add `roadmap.md`, then `v0.1/spec.md` and `v0.1/testing.md`.
