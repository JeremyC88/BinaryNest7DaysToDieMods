# BinaryNest 7 Days to Die Mods

A collection of mods (modlets) for [7 Days to Die](https://7daystodie.com/), built by BinaryNest.

> **Status:** Early days. Adapting Farming, Expanded Cooking and Typed Storage Boxes are released, and High Tech Weapons has a test release. Downloads are on the [releases page](https://github.com/JeremyC88/BinaryNest7DaysToDieMods/releases). Planned work is tracked in [docs/mods](docs/mods/README.md).

## Planned mods

| Mod | Summary | Docs |
| --- | --- | --- |
| Adapting Farming | New crops (carrots, wheat) and fruit trees (apple, coconut, cocoa), plus possible changes to how farming works | [idea](docs/mods/adapting-farming/idea.md), [roadmap](docs/mods/adapting-farming/roadmap.md), [mod](Mods/BinaryNest_Farming/README.md) |
| Expanded Cooking | Add-on to Adapting Farming: new recipes, a Food Preparation Station and an Oven, each upgraded with tool add-ons. Requires Adapting Farming | [idea](docs/mods/expanded-cooking/idea.md), [roadmap](docs/mods/expanded-cooking/roadmap.md), [mod](Mods/BinaryNest_Farming_Cooking/README.md) |
| High Tech Weapons | A weapon tier above steel, made from wasteland materials at a new crafting station, with two weapons to choose from for each type, plus new grenades, mines and charges. New High Tech skills still use the vanilla weapon books. Needs EAC off | [idea](docs/mods/high-tech-weapons/idea.md), [roadmap](docs/mods/high-tech-weapons/roadmap.md), [v0.1 spec](docs/mods/high-tech-weapons/v0.1/spec.md), [v0.1 testing](docs/mods/high-tech-weapons/v0.1/testing.md), [mod](Mods/BinaryNest_Weapons/README.md) |
| Wasteland Relics | Add-on to High Tech Weapons: one-of-a-kind weapons with special abilities, covering every High Tech weapon type and crafted from relic fragments. Requires High Tech Weapons | [idea](docs/mods/wasteland-relics/idea.md) |
| Return of the Throwing Spears | New stone, iron and steel throwing spears: melee on the primary attack, a throw on the power attack, and they can be picked back up like arrows. Needs EAC off | [idea](docs/mods/throwing-spears/idea.md), [roadmap](docs/mods/throwing-spears/roadmap.md), [v0.1 spec](docs/mods/throwing-spears/v0.1/spec.md), [v0.1 testing](docs/mods/throwing-spears/v0.1/testing.md), [mod](Mods/BinaryNest_ThrowingSpears/README.md) |
| Typed Storage Boxes | Set a storage box to a type (Food, Construction, Books...); items that don't match are highlighted with a warning, and a Deposit button moves matching items in. Custom types later. Needs EAC off | [idea](docs/mods/typed-storage/idea.md), [roadmap](docs/mods/typed-storage/roadmap.md), [v0.1 spec](docs/mods/typed-storage/v0.1/spec.md), [v0.1 testing](docs/mods/typed-storage/v0.1/testing.md), [mod](Mods/BinaryNest_TypedStorage/README.md) |
| New Zombie Types | A new Fused tier above Infernal, special zombies that different weapons work better against, and bosses. Entirely new enemy types come later | [idea](docs/mods/new-zombies/idea.md) |
| New Boss POIs | Endgame POIs bigger and harder than Tier 5 | [idea](docs/mods/boss-pois/idea.md) |
| Vehicle Weapons | Drive-bys (passengers firing handheld guns) and vehicles with mounted guns. Needs C# | [idea](docs/mods/vehicle-weapons/idea.md) |
| Armour Perk Mods | New armour mods with small, perk-like abilities: more seeds, more of one ore, better trader prices, a higher jump. Some only fit one armour set, such as Farmer | [idea](docs/mods/armour-perk-mods/idea.md) |
| Better Traps | Scrap-built traps that hold, slow, cut, push or lure zombies: hunter's traps, hidden floor and wall saws, spring rams and tripwire guns | [idea](docs/mods/better-traps/idea.md) |
| Minimap | A small HUD minimap with the large map's detail and a keybind to turn it off. No zombies shown. Needs C# | [idea](docs/mods/minimap/idea.md) |
| Animal Companions | Buy an animal from a trader with Old Cash, starting with a dog that follows you, helps fight zombies you've already woken, and comes back at your bedroll if it falls. Needs C# | [idea](docs/mods/animal-companions/idea.md) |
| Visible Coop Chickens | Animated chickens outside the vanilla chicken coop, one for each in its slots, inside a wider Chicken Run that still fits the coop's footprint. A feed pile shows the feed left, and hungry chickens squawk. Needs EAC off | [idea](docs/mods/coop-chickens/idea.md), [roadmap](docs/mods/coop-chickens/roadmap.md), [v0.1 spec](docs/mods/coop-chickens/v0.1/spec.md), [v0.1 testing](docs/mods/coop-chickens/v0.1/testing.md), [mod](Mods/BinaryNest_CoopChickens/README.md) |
| Armour and Weapon Stands | Weapon racks, free-standing or on a wall, and mannequin armour stands that show the real items placed on them, with a quick swap between armour sets. Needs C# | [idea](docs/mods/display-stands/idea.md) |
| Survivor Trophies | Small collectable trophies with a matching gold base and a design for what each one marks, starting with one for each row in the Challenges window. A glass trophy cabinet and a wall shelf show them off. Needs C# | [idea](docs/mods/trophies/idea.md) |
| Overhaul Mod (working title: Nest Pack) | Combines all the mods to test compatibility; may become a release later | [idea](docs/mods/overhaul/idea.md) |

## Repository layout

```
BinaryNest7DaysToDieMods/
├── README.md          # This file
├── docs/
│   ├── guides/        # How-to guides (C# modding, art)
│   └── mods/          # One folder per mod: idea, roadmap, and a spec and testing doc per version
├── Mods/              # One folder per modlet
├── src/               # C# source for modlets that need code (see the C# modding guide)
├── tools/             # Helper scripts (deploying mods to a game install)
└── unity/
    └── BinaryNestModAssets/  # Unity 2022.3.62f2 project for building asset bundles (models)
```

Each modlet will follow the standard 7 Days to Die layout:

```
Mods/
└── BinaryNest_ModName/
    ├── ModInfo.xml        # Name, version, author, description
    ├── Config/            # XPath patches to the game's XML (items.xml, blocks.xml, ...)
    │   └── Localization.txt
    ├── Resources/         # (optional) Unity asset bundles: models, textures, sounds
    ├── Prefabs/           # (optional) Custom POIs
    └── UIAtlases/         # (optional) Item and icon images
```

Prefixing every folder with `BinaryNest_` keeps the mods grouped together and makes load order (alphabetical by folder name) easy to predict.

## Installing a mod

1. Find your game folder (Steam: right-click 7 Days to Die → Manage → Browse local files).
2. Create a `Mods` folder there if it doesn't exist.
3. Copy the modlet folder (for example `BinaryNest_Weapons`) into `Mods`.
4. Start the game. For multiplayer, the server needs the mod too. Mods that ship custom assets (`Resources/`) also have to be installed on every client.

Mods that only change XML usually run with Easy Anti-Cheat (EAC) on. Mods with custom C# code (DLLs) need EAC turned off.

## Deploying mods for testing

[tools/deploy-mods.ps1](tools/deploy-mods.ps1) copies the Farming and Cooking mods, the High Tech Weapons prototypes and the Throwing Spears (`BinaryNest_Farming`, `BinaryNest_Farming_Cooking`, `BinaryNest_Weapons`, `BinaryNest_ThrowingSpears`) into a game install's `Mods` folder. Run it from the repo root.

The first time, point it at the game folder (the one with `7DaysToDie.exe`). It saves the folder to `tools/deploy-mods.local.txt`, which git ignores, so each computer keeps its own:

```powershell
powershell -NoProfile -File tools/deploy-mods.ps1 -GameDir "C:\Path\To\7DaysToDie"
```

After that, run it with no arguments:

```powershell
powershell -NoProfile -File tools/deploy-mods.ps1
```

Add `-WhatIf` to see what would change without copying anything. You can also set the `BINARYNEST_7D2D_DIR` environment variable instead of saving a folder.

- Close the game first: it keeps asset bundles open, so the script refuses to run while that install is running.
- Each mod folder in the game is made an exact copy of the repo's, so files deleted from the repo are deleted from the game too.
- Only the folders listed in the script are touched. Other mods in the game's `Mods` folder are left alone.

## Development notes

- **XML first:** keep as much as possible to XPath patches in `Config/`. They're the easiest to keep compatible with game updates and with other mods. When code is needed, follow the [C# modding guide](docs/guides/csharp-modding.md).
- **Test in isolation, then together:** test each modlet on its own first, then with everything else through the Overhaul Mod.
- **Game version:** each modlet's `ModInfo.xml` and README will say which game version it was built and tested on.
- **Art:** icons and models follow the [art guide](docs/guides/art-guide.md).

## License

Not chosen yet.
