# Typed Storage Boxes: Roadmap

What each version of [Typed Storage Boxes](idea.md) adds, at a high level. Each version has its own spec, with the exact details, and its own testing doc. Work that isn't in a version yet goes in the [backlog](#later-versions).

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
| [v0.1](#v01-built-in-types-and-the-typed-container-window) | Built-in types and the typed container window | Testing (released v0.1.0) |
| [Later versions](#later-versions) | Backlog | Not scheduled |

---

## v0.1: Built-in types and the typed container window

**Status:** Testing (released v0.1.0). **Spec:** [v0.1 spec](v0.1/spec.md). **Tests:** [v0.1 testing](v0.1/testing.md). **Mod:** [BinaryNest_TypedStorage](../../../Mods/BinaryNest_TypedStorage/README.md). **Mockups:** [Typed Storage Boxes mockups](https://claude.ai/artifact/JT3M2R2XxMVRzRirK6VEL7)

**What it adds:** a type on every storage box the player places, with warnings for items in the wrong box. It's the whole mod apart from custom types.

- **18 built-in types** plus **No type**, which every box starts with, so installing the mod changes nothing until a player picks a type
- **A Type picker** in the container window header, on every storage box a player has placed, including the wood / iron / steel storage crate and every other storage shape. Loot containers in POIs keep the vanilla window
- **Item sorting:** a types file (XML) that puts items into types by their names, tags and groups, with a short list of hand-picked exceptions. Other mods can patch it
- **Mismatch warnings:** slots holding items that don't match the type are highlighted, and a short message shows when one is added
- **The type in the window title:** a box's label stays the title, a box with no label shows its type, and boxes with no writable text show "Block name · Type"
- **The type in the world:** the interact prompt when looking at a box shows its type only. Mismatched items are only shown once the box is opened
- **A Deposit button** next to the Type picker: moves every matching item from the player's backpack into the box, leaving the toolbelt and locked slots alone. The vanilla quick-move buttons are unchanged
- **Multiplayer:** the type is saved on the box and synced, so everyone sees the same type and highlights
- **A DLL** with a new storage-box feature that holds the type, two UI controllers, four Harmony patches and a `typedstorage` console command

**Tasks:** everything is built, following the spec's build plan. Each phase is checked off once it passes its section of the [testing doc](v0.1/testing.md).

- [x] Research how the container window, storage tile entities and interact prompts work, and how vanilla saves extra data on a box. See the spec's [technical findings](v0.1/spec.md#technical-findings)
- [x] Build the whole mod: the feature, types file, picker, highlights, Deposit, interact prompt, console command and XML
- [ ] Phase 1: save a type on a box, and check it saves, survives upgrades and stays off POI containers (tests A)
- [ ] Phase 2: the Type picker and the window title. Adjust positions and sizes in game (tests B)
- [ ] Phase 3: tune the item sorting with `ts dump`, and test the `StorageType` property and other mods' patches (tests C)
- [ ] Phase 4: mismatch highlights and the warning. Choose the final colour and icon (tests D)
- [ ] Phase 5: the Deposit button (tests E)
- [ ] Phase 6: the type in the interact prompt (tests F)
- [ ] Phase 7: multiplayer, adding and removing the mod from a save, and other UI mods (tests G)
- [x] Add the `StorageType` property to this repo's mods where their items land in the wrong type: in [Adapting Farming v0.2.2](../adapting-farming/v0.2.2/spec.md) and [Expanded Cooking v0.2.2](../expanded-cooking/v0.2.2/spec.md). High Tech Weapons needs none
- [ ] Decide on the open questions in the [spec](v0.1/spec.md#open-questions), after testing
- [ ] Pass the acceptance checklist
- [x] Release v0.1.0 (released before the test checklist was finished, after a playtest)

---

## Later versions

The backlog: work for after v0.1, in no particular order. Nothing here has a version until it's chosen for the next one. New roadmap items go here.

- **Custom types:** players create, name and edit their own types ("Bullets for the AK", "Farm stuff"), and choose which items are allowed, from a searchable list or by adding whatever is in the box. Maybe start from a built-in type, and share types across a base or with the server. See the custom type editor in the [mockups](https://claude.ai/artifact/JT3M2R2XxMVRzRirK6VEL7).
