# Overhaul Mod

**Status:** Idea

**Working title:** Nest Pack

## Summary

Not fully defined yet. To start with, this is a combined pack of every BinaryNest mod so they can be tested together for compatibility. Once there are enough mods, it might become a released overhaul with its own identity.

## Goals

### Now: compatibility testbed

- Load every BinaryNest modlet at once and check that they work together.
- Catch XPath conflicts (two mods patching the same node), duplicate names, and balance problems.
- Keep a known-good set of mod versions that work together.

### Later (maybe): released overhaul

- A single install with a consistent theme and balance across all features.
- Possibly its own changes on top (progression, difficulty, UI) that don't make sense as separate modlets.

## How it could work

- **Option A, mod list:** the overhaul is just a documented list of modlets, plus a script that copies them into the game's `Mods` folder.
- **Option B, glue modlet:** a small `BinaryNest_zz_NestPack` modlet that loads after the other BinaryNest mods (see [Load order](#load-order)). It contains only the patches needed to link the mods together, such as boss POIs using boss zombies. Don't add relic drops here, because [New Zombie Types](../new-zombies/idea.md#working-with-the-weapon-mods) adds them when Wasteland Relics is installed.
- **Option C, merged mod:** combine everything into one mod for release.

The likely path is to start with A and B and only consider C when releasing.

## Load order

Checked against the V3.4.0 (b10) game code. This matters for Option B, because Nest Pack must load after every BinaryNest mod it changes.

- **Use `BinaryNest_zz_NestPack`:** the game sorts each `Mods` folder by folder name. `BinaryNest_NestPack` would load before `BinaryNest_Weapons`, `BinaryNest_Weapons_Relics` and `BinaryNest_Zombies`, so its patches to them might not work.
- **Keep `zz` lowercase:** the game uses a default text sort that can depend on language settings. If it compares exact characters, `BinaryNest_ZZ_NestPack` would load before `BinaryNest_Zombies`. Lowercase `zz` comes last whether or not the sort ignores case, and with English and German sorting.
- **Use one `Mods` folder:** the game loads the `Mods` folder in the user data folder first, then the one in the game folder. Each is sorted separately, so names can't control the order between them. Put every BinaryNest mod in the same folder.
- **Check the game log:** some languages sort letters differently. For example, Estonian puts `Z` before `W`, so Nest Pack could load before the weapon mods if the game uses Estonian sorting. The `[MODS]` lines in the log show the order, so check them instead of relying only on the name.

The intended order is:

1. `BinaryNest_Farming`
2. `BinaryNest_Farming_Cooking`
3. `BinaryNest_Weapons`
4. `BinaryNest_Weapons_Relics`
5. `BinaryNest_Zombies`
6. `BinaryNest_zz_NestPack`

When adding a new mod, check that it still sorts before Nest Pack and after any mods it needs to patch.

## Compatibility checklist

- [ ] All BinaryNest mods are in the same `Mods` folder, and the `[MODS]` lines in the log match the intended [load order](#load-order), with Nest Pack last.
- [ ] Game starts with no XML or XPath errors in the console or log (`F1` console, `output_log` file).
- [ ] No duplicate item, block, buff or entity names across the mods.
- [ ] Every new item has a localization entry and an icon.
- [ ] New loot shows up at sensible rates when everything is installed.
- [ ] RWG world generates successfully with all POIs.
- [ ] Multiplayer: a dedicated server with all mods installed works, and clients connect.
- [ ] Performance check on a blood moon with the new zombies.

## Open questions

- Final name and theme, if it gets released? ("Nest Pack" is a placeholder for now.)
- Should it also support popular third-party mods, or only BinaryNest mods?
- How will versions be tracked: one overhaul version mapped to specific modlet versions?
