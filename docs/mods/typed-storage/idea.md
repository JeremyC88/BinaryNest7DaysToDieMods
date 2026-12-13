# Typed Storage Boxes

**Status:** v0.1 implementing, not yet tested in game. See the [roadmap](roadmap.md) for what each version adds.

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
- **Player-placed storage only:** the feature goes on the existing vanilla storage boxes the player can place, starting with the wood / iron / steel storage crate. There are no separate "typed" versions to craft. Loot containers in POIs keep the vanilla window with no type picker.
- **Putting items in:** any item can still be placed in any box.
- **Mismatched items:**
  - Highlight the slot (for example a red or amber border or tint) for any item that doesn't match the box's type.
  - Show a short warning when a mismatched item is added, such as a tooltip or a small message ("Steel doesn't belong in Food").
- **Seeing the type:**
  - In the container window title. A box's label stays the title; a box with no label shows its type instead; boxes with no writable text show their block name followed by the type.
  - In the world: the interact prompt when looking at a box shows its type under the box's name. It doesn't show mismatched items: the player opens the box to see those.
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

**Chosen for v0.1:** a separate Deposit button next to the type picker. The vanilla buttons are unchanged. See the [v0.1 spec](v0.1/spec.md#deposit).

## Built-in types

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

Most items are sorted by their names, which follow clear patterns in vanilla (`food…`, `ammo…`, `gun…`), and by the tags and groups they already have in `items.xml`, with a small list of hand-picked exceptions. Items that fit no type are never flagged. The [v0.1 spec](v0.1/spec.md#the-12-built-in-types) has the rules.

**Other mods** build on this mod's types rather than this mod listing their items: each type has a fixed id, and a mod gives its own items a type with a `StorageType` property in its own `items.xml`. It needs no dependency on this mod and doesn't rely on load order. See [For other mods](v0.1/spec.md#for-other-mods).

## Custom types

- Players create their own types and give them a name ("Bullets for the AK", "Farm stuff").
- Choose which items are allowed, by picking them from a searchable list, or by adding whatever is in the box right now.
- Maybe start from a built-in type and add or remove items from it.
- Custom types could be shared across all boxes in a base, or with other players on the server.

## Inspiration

- Storage filters in factory and colony games (Factorio, RimWorld, Minecraft sorting mods).
- Vanilla's writable storage labels, which already let players name boxes.
- Other 7 Days to Die storage and sorting mods.

## Mod structure

- **`BinaryNest_TypedStorage`:** one mod with a DLL, so it needs EAC turned off. The type is saved by a new storage-box feature in C#, and the container window changes are XUi patches with small Harmony patches. The [v0.1 spec](v0.1/spec.md#code) has the code design.

## Open questions

The questions about multiple types per item, unsorted modded items, warning strength, strict mode and the Deposit button are answered for v0.1 in the spec's [decisions](v0.1/spec.md#decisions).

- Could this grow into a "deposit to all nearby boxes" button later, sending each item to the right typed box in range?
- Does it clash with popular UI mods that replace the container window, or other mods that change the vanilla storage boxes? Changing the existing boxes makes this more likely than adding new ones would.
