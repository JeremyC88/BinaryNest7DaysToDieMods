# Armour and Weapon Stands

**Status:** Idea

## Summary

Adds stands for showing off and storing your gear. **Weapon stands** hold weapons and tools, either free-standing on the floor or mounted on a wall, and show the actual items placed on them. **Armour stands** are mannequins, based on the mannequins already in the game, that you can dress in a full set of armour: helmet, chest, gloves and boots. What you put on a stand is what you see on it, so a base can have an armoury with every gun on the wall and every armour set ready to wear.

## Goals

- Let players show off their gear, and make a base feel lived in.
- See what you own at a glance, without opening a box.
- Make swapping armour sets quick, such as a Miner set for digging and a Nomad set for looting.
- Keep the items safe: a stand is storage, so items on it are kept like items in a box.
- Reuse vanilla models where they fit: the mannequins for armour stands, and each item's own model for what's on a stand.

## How it fits with vanilla

Checked against the V3 game files and code.

- **Vanilla mannequins are only decoration.** `decoMannequinMale`, `decoMannequinFemale`, their broken versions and `decoMannequinMilitaryCommando` are plain blocks with a fixed model. They hold nothing.
- **Vanilla gun racks are loot containers with the guns baked in.** `cntGunRackLargeGuns01`, `cntGunRackSmallArmor` and the others use a model with guns or vests already on it, and the model doesn't change with what's inside. The empty versions (`cntGunRackSmallEmpty01` to `03`, `cntGunRackLargeGunsEmpty01` and `02`) are plain decoration. The empty wall racks could be a starting point for the wall-mounted stand.
- **Every item can make its own model in the world.** `ItemClass.CloneModel` builds an item's world model, which is how dropped items appear on the ground. A weapon stand can use it to show the real weapon at each slot.
- **Armour on the player is built by SDCS**, the game's character system (`SDCSUtils`, `EModelSDCS`). Armour pieces are meshes fitted to the player's skeleton, not separate models. The character screen already shows the player wearing their gear, so the game can build a dressed body outside the player. An armour stand could use the same system on a mannequin-like body.
- **It needs C#.** Vanilla blocks can't change their model to match what's inside them, so showing the items needs a Harmony patch and new code, and EAC must be off, like our other code mods.

## Weapon stands

- **Free-standing:** a floor stand or rack holding a few long weapons upright, such as rifles, shotguns, spears, bows and sledgehammers.
- **Wall-mounted:** a rack or pegboard on a wall that holds weapons flat. Smaller versions for pistols, knives and tools.
- **What fits:** any weapon or tool. Maybe ammo boxes or magazines on a shelf version.
- **Shows the real item:** each slot shows the item placed in it, in its own model. Empty slots show nothing.
- **How it's used:** open the stand to put items in and take them out, like a small box with one slot per mount point. Maybe also a quick "take" and "put back" from the stand without opening it.

## Armour stands

- **Mannequin based:** use the vanilla mannequin models (male, female, and maybe the military commando) or a mannequin-like body, and dress it in what's placed on it.
- **Slots:** head, chest, hands and feet, matching the player's armour slots. Maybe a weapon in hand too.
- **Shows the real armour:** each piece shows on the mannequin as it does on a player.
- **Quick swap:** one action swaps everything you're wearing with everything on the stand, so changing between armour sets is a single press. Armour mods stay on their armour.
- **Cosmetics:** unclear yet whether a stand shows cosmetic outfits, or only real armour.

## Balance rules

- **Storage, not a bonus.** Stands don't repair, upgrade or give buffs. They only hold and show items.
- **Small capacity.** A stand holds only the slots it shows, so it isn't a cheap way to get more storage.
- **Cheap to craft,** from wood, scrap metal or polymer, like other furniture. Early in the game.

## Out of scope

- Display cases for other items, such as books or food. Trophies have their own mod, [Survivor Trophies](../trophies/idea.md).
- Repairing or modding items on a stand.
- Changing the vanilla decoration mannequins and gun racks that appear in POIs.

## Ideas for later

Not planned, just worth remembering:

- Lockable stands, like secure boxes, for multiplayer bases.
- Showing a weapon's mods (scopes, barrels) on the stand, if the world model can show them.
- Different poses for the armour stand.
- Ties in with [Typed Storage Boxes](../typed-storage/idea.md), such as a Deposit button that moves weapons or armour onto the stand.
- Ties in with [Armour Perk Mods](../armour-perk-mods/idea.md): one press to change to the set with the mods for the job.

## Inspiration

- Armour stands and item frames in Minecraft.
- Mannequins and weapon racks in Skyrim houses.
- The vanilla gun racks and mannequins found in gun stores and clothing stores.

## Mod structure

- **`BinaryNest_DisplayStands`:** the stand blocks, recipes, models and the C# (Harmony) code that shows items on them. EAC must be off. Follow the [C# modding guide](../../guides/csharp-modding.md).
- `blocks.xml`: the stand blocks, each holding a few slots.
- `recipes.xml`: recipes for the stands.
- **Code:** places each item's world model at its mount point, and for armour stands, dresses the mannequin.
- **Assets:** the stand models with named mount points. Maybe a mannequin body that armour can fit onto. Follow the [art guide](../../guides/art-guide.md).

## Open questions

- Can armour be fitted to a vanilla mannequin model, or does the stand need a body with the player's skeleton, built by SDCS and given a mannequin look?
- Do the armour models look right on a female mannequin and a male one, or does the stand pick the body from the armour?
- Does `CloneModel` give a good-looking model for every weapon, including modded weapons from High Tech Weapons and Throwing Spears?
- Should a stand be a container you open, or should items go on and come off with a single press?
- Does the quick swap need to handle a player wearing only part of a set?
- Which stands are in the first version? A first set could be one wall rack, one floor rack and one armour stand.
- How many weapons does each rack hold?
