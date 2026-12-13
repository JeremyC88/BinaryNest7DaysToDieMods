# Typed Storage Boxes

**Status:** Idea

## Summary

Storage boxes that the player can set to a type of item, such as Ingredients, Food, Construction or Books. Any item can still go in, but items that don't match the box's type are flagged with a warning and highlighted, so it's easy to see what's in the wrong place. Later versions let players make their own types and choose exactly which items belong in each one.

## Goals

- Make keeping a base organised easier, especially with lots of boxes and lots of item types.
- Show at a glance when something is in the wrong box, without blocking the player from putting it there.
- Never get in the way: a typed box should still work like a normal box when the player is in a hurry.
- Start simple with a fixed list of types, then grow into fully custom types.

## How it should work

- **Setting a type:** open the box and pick a type from a list in the container window. A box with no type set works like a normal box.
- **No type by default:** "No type" is the first option in the list, and every box starts with it: new boxes, and boxes that were already placed before the mod was added. Installing the mod changes nothing until a player picks a type.
- **Player-placed storage only:** only storage the player has placed gets a type. Loot containers in POIs keep the vanilla window with no type picker.
- **Putting items in:** any item can still be placed in any box.
- **Mismatched items:**
  - Highlight the slot (for example a red or amber border or tint) for any item that doesn't match the box's type.
  - Show a short warning when a mismatched item is added, such as a tooltip or a small message ("Steel doesn't belong in Food").
- **Seeing the type:** show the box's type in the container window title. Later, maybe show it on the box itself when you look at it, or use it as the box's label.
- **Multiplayer:** the type is saved with the box, so everyone sees the same type and the same highlights.

## Mockups

[Typed Storage Boxes mockups](https://claude.ai/artifact/JT3M2R2XxMVRzRirK6VEL7) (a design canvas, private until shared):

- **Container window** (interactive): the wood / iron / steel storage crate with a Type dropdown in the header, highlighted mismatched items, the warning message and a "Deposit Similar" button. Its tweaks switch between the warning styles, strict mode, and a separate button vs a changed vanilla quick move.
- **Window titles and box labels:** a box with no type (the default), a crate with a label, a crate with no label (the type becomes the title), other storage shapes such as the gun safe, and the prompt shown when looking at a box.
- **Custom type editor:** a later version where players name their own types and choose the allowed items.

## Quick move: "Deposit Similar"

Vanilla's quick-move buttons in the container window (such as moving everything across, or only topping up stacks the box already has) don't know about the box's type. Typed boxes could use the type here too, in one of two ways:

- **Change the existing quick move:** when a box has a type, the quick move only moves items from the player's inventory that match the type. Boxes with no type keep the vanilla behaviour.
- **Add a new "Deposit Similar" button:** keep the vanilla buttons as they are, and add a separate button that moves every item from the player's inventory that matches the box's type.

Either way, the player's locked slots (if any) and the toolbelt should be left alone, the same as vanilla quick move.

## Version 1: built-in types

A fixed list, chosen to cover most items in the game:

| Type | Example items |
| --- | --- |
| **Ingredients** | Raw meat, crops, eggs, flour, animal fat, water |
| **Food** | Cooked meals, canned food, drinks |
| **Medical** | Bandages, first aid kits, painkillers, antibiotics |
| **Construction** | Wood, cobblestone, concrete mix, frames, building blocks |
| **Resources** | Iron, lead, coal, nitrate, oil shale, clay |
| **Books** | Skill magazines, schematics, recipe books |
| **Weapons** | Guns, melee weapons, bows |
| **Ammo** | Bullets, arrows, shells, explosives |
| **Tools** | Pickaxes, axes, shovels, augers, repair kits |
| **Clothing & Armour** | Armour pieces, clothes, mods for them |
| **Mods** | Weapon and tool mods |
| **Junk / Scrap** | Items mostly kept to scrap or sell |

Most items could be sorted by tags or groups they already have in `items.xml`, with a small list of hand-picked exceptions for anything that ends up in the wrong place.

## Later versions: custom types

- Players create their own types and give them a name ("Bullets for the AK", "Farm stuff").
- Choose which items are allowed, by picking them from a searchable list, or by adding whatever is in the box right now.
- Maybe start from a built-in type and add or remove items from it.
- Custom types could be shared across all boxes in a base, or with other players on the server.

## Inspiration

- Storage filters in factory and colony games (Factorio, RimWorld, Minecraft sorting mods).
- Vanilla's writable storage labels, which already let players name boxes.
- Other 7 Days to Die storage and sorting mods.

## Game systems involved

- **Code (C#, Harmony):** this mod needs code, not just XML. It needs to:
  - save the chosen type on each storage box (on the tile entity), and sync it in multiplayer.
  - check each item against the type when it goes into the box or the window opens.
  - add the type picker and the slot highlights to the container UI.
  - change the quick move, or add the "Deposit Similar" action, so it moves only matching items.
- `XUi/windows.xml` / `XUi/controls.xml` (XUi): the type dropdown in the container window, the highlight style for mismatched slots, and the "Deposit Similar" button if it's added.
- `items.xml`: read existing item tags and groups to sort items into types. Possibly add new tags for items that don't fit cleanly.
- `blocks.xml`: either make typed versions of the storage boxes, or add the feature to the existing boxes (see open questions).
- **Config file (new):** a data file (XML) that defines the built-in types and which tags, groups or items belong in each. This keeps the types easy to tweak and lets other mods add their own items.
- `Localization.txt`: type names, warning messages and tooltips.

## Plan

1. **Phase 1:** research how the container window and storage tile entities work, and how vanilla saves extra data on a box (such as the writable label).
2. **Phase 2:** save a type on one box and show it in the window title. No highlights yet.
3. **Phase 3:** add the type picker with the built-in types, and sort items into types using tags and groups.
4. **Phase 4:** highlight mismatched items and show the warning when one is added.
5. **Phase 5:** "Deposit Similar": either change the quick move for typed boxes or add the new button.
6. **Phase 6:** test multiplayer (type saving and syncing) and compatibility with other storage and UI mods.
7. **Phase 7:** custom types: create, name and edit types, and choose allowed items.

## Open questions

- Should this work on every player-placed vanilla storage box, or only on new typed boxes? Changing all boxes is easier for players but more likely to clash with other mods. (Loot containers are out either way.)
- Can an item belong to more than one type (for example, water is both an ingredient and a drink)?
- Should modded items with no matching tags count as "unknown" and never be flagged, or always be flagged?
- How strong should the warning be: highlight only, a message too, or an option to choose?
- Should there be an optional strict mode that actually blocks mismatched items?
- For "Deposit Similar": change the vanilla quick move on typed boxes, or add a separate button? Changing it is fewer buttons, but could surprise players who expect vanilla behaviour.
- Should "Deposit Similar" also top up stacks of mismatched items that are already in the box, like vanilla does?
- Could this grow into a "deposit to all nearby boxes" button later, sending each item to the right typed box in range?
- Does it clash with popular UI mods that replace the container window?
