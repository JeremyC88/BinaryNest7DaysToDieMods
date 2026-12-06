# Minimap

**Status:** Idea. Suggested by Ekalb.

## Summary

Adds a small minimap in a corner of the HUD, showing the same detail as the large map around the player: terrain, roads, buildings and the player's markers. A keybind turns it on and off, and the choice is remembered, so players who don't like minimaps never have to see it. It never shows zombies. A later version could add a perk, armour mod or gadget that sends out a sensor pulse, showing nearby enemies for a moment.

## Goals

- Let players find their way without opening the full map every few seconds.
- Show only what the large map already shows, so it doesn't give away anything new: unexplored areas stay hidden, and zombies never appear.
- Make it easy to switch off, and remember that choice for each player, because some players don't want a minimap at all.
- Keep it small and out of the way of the vanilla HUD: the compass, stat bars, toolbelt and buff list.

## How it fits with vanilla

- Vanilla has a full-screen map, opened from the map tab, and a compass bar at the top of the HUD with markers on it. There's no minimap.
- The minimap copies the large map's look and its fog of war. It only shows chunks the player has explored, using the same map data.
- **Markers** on the minimap are the same ones the large map shows: the player arrow, waypoints, quest markers, the bedroll, land claims, vehicles, backpacks, traders and party members. The game draws these as nav objects, set in `nav_objects.xml`.
- **No zombies:** the minimap leaves out every enemy nav object, including the vanilla `zombie` nav object class.
- **Needs C#.** The HUD layout is XML, but following the player, cutting out a round or square view, and adding a new keybind all need code. The vanilla map controller (`XUiC_MapArea`) builds the map picture from the explored map data, so a minimap controller can probably reuse that instead of drawing its own.

## How it should work

- **Position:** a corner of the HUD, top right by default, so it sits clear of the compass and the toolbelt. Players could move it later.
- **Shape:** round or square. Pick one for the first version, and add the other as an option later.
- **Rotation:** north stays up, like the large map, and the player arrow turns. A rotating option, where the map turns so the player always faces up, could come later.
- **Zoom:** a fixed zoom that shows a useful area around the player, about a few hundred metres across. A key to zoom in and out could come later.
- **Toggle:** one keybind turns it on and off. It appears in the game's controls menu, so players can change the key, and the choice is saved for that player.
- **Off by default, or on?** To decide. Off by default suits players who don't like minimaps. On by default helps players find it.
- **Hidden** whenever the full map, inventory or another full-screen window is open, and when the HUD is hidden.

## Later versions

- **Sensor Pulse:** a perk, armour mod or High Tech gadget that sends out a pulse when used. Nearby enemies appear on the minimap as blips for a few seconds, then fade. It has a cooldown, and costs something, such as battery power or stamina. It could fit a helmet slot in [Armour Perk Mods](../armour-perk-mods/idea.md), or be a High Tech item.
- **Options:** shape, size, position, zoom and rotation, in a small settings window or in the game's options menu.
- **Extra markers:** optional markers for things players already know about, such as their own workstations and storage. No markers for loot they haven't found.

## Balance rules

- **Show nothing the big map doesn't.** No zombies, no hidden loot, no unexplored areas.
- **Enemy markers only from a sensor pulse,** for a few seconds, with a cooldown, and not until a later version.
- **It mustn't make navigation trivial in the dark** or in bad weather any more than the large map already does.

## Out of scope for now

- Showing zombies, animals or other players outside the party.
- Changes to the full-screen map.
- A minimap for vehicles only, or a different map style.

## Inspiration

- Minimaps in other open-world survival games.
- The vanilla compass bar, which already shows markers on the HUD.
- Community minimap mods for 7 Days to Die, for what players expect. Don't copy their code.

## Mod structure

- **`BinaryNest_Minimap`:** one modlet with a small DLL and the HUD XML. Because it needs C#, it needs EAC turned off. Follow the [C# modding guide](../../guides/csharp-modding.md).
- **Multiplayer:** each player's minimap only runs on their own game, using map data the game already sends them. It should work on servers without changing anything on the server, but check this.

## Open questions

- Round or square in the first version?
- Off or on by default?
- Which corner, and how big? It must not cover the compass, buffs or the vanilla HUD at different screen sizes and HUD scales.
- Can the minimap reuse the vanilla map controller's picture, or does it need its own?
- How costly is it to redraw every frame? It may need to update a few times a second instead.
- Should the toggle also be a console command, for players who don't want another keybind?
