# Typed Storage Boxes v0.1: Spec

Exact requirements for v0.1 of [Typed Storage Boxes](../idea.md): which boxes get a type, the built-in types, the container window changes, and the code they need. The [roadmap](../roadmap.md) has the version's status. The [mockups](https://claude.ai/artifact/JT3M2R2XxMVRzRirK6VEL7) show the design.

**Goal:** any storage box a player has placed can be given a type. Items that don't match the type are highlighted, with a short warning when one goes in. A Deposit button moves every matching item from the backpack, and the type shows in the window title and when looking at the box.

**Status:** released as [v0.1.0](https://github.com/JeremyC88/BinaryNest7DaysToDieMods/releases/tag/typedstorage-v0.1.0), playtested in part. The mod is in [`Mods/BinaryNest_TypedStorage`](../../../../Mods/BinaryNest_TypedStorage/README.md), and the [testing doc](testing.md) has the tests. See [Implementation notes](#implementation-notes) for the details settled while building it. The [technical findings](#technical-findings) come from decompiling the game, not from testing in game. The [type rules](#the-18-built-in-types) are starting values, to tune with the [item audit](#console-command).

## Scope

### What's in v0.1

- A type on every player-placed storage box, with **No type** as the default
- **18 built-in types**, defined in a types file, with fixed ids that other mods can use to give their own items a type (see [For other mods](#for-other-mods))
- A **Type** picker in the container window header
- The type in the **window title**
- **Highlights** on mismatched items, and a **warning message** when one is added
- A **Deposit** button that moves matching items from the backpack
- The type in the **interact prompt** when looking at a box
- **Multiplayer:** the type is saved on the box and synced
- A DLL, `BinaryNest.TypedStorage.dll`, with a custom tile entity feature, two UI controllers, Harmony patches and a console command

### Out of scope for v0.1

- Custom types, which are in the [roadmap backlog](../roadmap.md#later-versions)
- A strict mode that blocks mismatched items
- Changing the vanilla quick-move buttons
- Showing the type on the box's model, such as a label or colour
- Loot containers in POIs, vehicles, the land claim block, and dropped backpacks

## How it works

### Which boxes

- **Every block with the vanilla storage feature** (`TEFeatureStorage`) gets the type feature, through one XPath patch, except the land claim block. That covers the writable crates, safes, coolers, cabinets, bookcases, mailboxes and every other storage shape, including other mods' storage blocks that use the same feature.
- **Only boxes a player placed** show the Type picker. The game records an owner on every composite block a player places (`TileEntityComposite.PlayerPlaced`). Loot containers in POIs have no owner, so they keep the vanilla window. This matters because many furniture blocks, such as cabinets and bookcases, are both POI loot containers and blocks the player can craft.
- **No type is the default.** New boxes, and boxes placed before the mod was added, start with no type and work exactly like vanilla.
- **Upgrading or downgrading a box keeps its type**, such as upgrading a wood crate to iron, or a lock being broken.
- **Picking up an empty box loses its type.** A box with items in it can't be picked up, so nothing is lost.

### The Type picker

- The container window header gets a **Type** picker on the right, in the space vanilla leaves free next to the title. It lists **No type** and the 12 built-in types.
- It's a vanilla combobox (`ComboBoxList<string>`): click the arrows or use the scroll wheel, or use the gamepad bumpers. This is a change from the mockup's dropdown list: the combobox is the vanilla control for this, works with a gamepad, and needs no new popup code. If it feels slow with 13 options, a popup list can come in a later version.
- Changing the type takes effect straight away: the title, highlights and Deposit button update without closing the box.
- The picker only shows for boxes that can have a type. If the window is narrow, such as the 6-column cooler, the title gets less room. It's never hidden.

### The window title

| Box | Title |
| --- | --- |
| Writable box with a label | The label, unchanged |
| Writable box with no label, typed | The type, such as **Food** |
| Box with no writable text, typed | Block name · type, such as **Gun Safe · Weapons**, with the type in gold (`F2CC85`) as in the mockup. The format is the `bnTsTitleWithType` localization key |
| Any box with no type | Vanilla |

### Mismatched items

An item is **mismatched** when the box has a type, the item belongs to at least one type, and it doesn't belong to the box's type. Items that belong to no type at all (see [Unsorted](#unsorted-items)) are never flagged.

- **Highlight:** a mismatched slot gets an amber outline and a small warning icon in its corner. Only slots in the container window are highlighted, never the backpack or toolbelt.
- **Warning message:** when mismatched items are added to the box, the vanilla tooltip message shows once:
  - one new mismatched item: "Steel doesn't belong in Food"
  - several at once (such as Move All): "3 items don't belong in Food"
- The warning only shows for items **added** while the window is open. Opening a box that already has mismatched items doesn't show it, but the highlights do.
- **Nothing is blocked.** Any item can go in any box.

### Deposit

- A **Deposit** button sits in the container window header, next to the Type picker. It uses the vanilla "store similar" icon, tinted amber, with the tooltip "Deposit Food items" (with the box's type).
- It moves every item from the **backpack** that belongs to the box's type. It fills stacks already in the box first, then empty slots, the same as vanilla.
- It **never moves** items from the toolbelt or from locked backpack slots, and it never tops up stacks of mismatched items.
- If the box fills up, it stops and the rest stays in the backpack.
- It's **hidden** when the box has no type. The vanilla quick-move buttons are unchanged.

### In the world

- The interact prompt when looking at a typed box shows the type on a second line, under the vanilla text, such as "[E] Open Kitchen shelf 2" then "Food". The type is in gold (`F2CC85`), as in the mockup, using an NGUI colour code. The format is the `bnTsPromptType` localization key, so the colour can be changed there.
- It shows the **type only**. Mismatched items only show once the box is opened.
- Boxes with no type, and boxes in POIs, show the vanilla prompt.

### Multiplayer

- The type is saved on the box, in the same tile entity data as its items, so everyone sees the same type and highlights.
- The type can only be changed by the player with the box open. Vanilla already allows one player in a box at a time.
- Changing the type sends the box to the server the same way vanilla does when an item moves.

### Adding and removing the mod

- **Adding to an existing save:** every box starts with no type. The game logs one warning per box type that "will use default values", which is expected.
- **Removing from a save:** boxes keep their items. The game skips the saved type and logs a warning ("no longer defines feature hash ... Skipping payload"). Nothing breaks. This needs testing in game before release.

## The 18 built-in types

### How an item gets its types

Each item's types are worked out once, after every mod's XML has loaded, in this order:

1. **Its own `StorageType` property**, if it has one. This is how other mods give their items a type (see [For other mods](#for-other-mods)). It wins over everything below.
2. **The rules in the types file**, checked in order. The first match gives the item its **main type**.
3. **Unsorted**, if nothing matches (see [Unsorted items](#unsorted-items)).

Most vanilla items are sorted by the rules, by their internal name, because vanilla names follow a pattern (`food…`, `ammo…`, `gun…`, `meleeTool…`). Tags and groups fill the gaps, and short lists handle the exceptions.

### The rules

The **id** is what boxes save and what other mods use, so it never changes. Checked in this order. The first match wins:

| Order | Type | Id | Starting rules |
| --- | --- | --- | --- |
| 1 | **Books** | `books` | Names starting `book`, `note`. Names ending `Schematic` or `SkillMagazine`. Tag `books` |
| 2 | **Ammo** | `ammo` | Names starting `ammo`, `thrown` (grenades, pipe bombs, dynamite, molotovs) |
| 3 | **Clothing & Armour** | `clothing` | Names starting `armor`, `apparel`, `clothing`, `modArmor`, `modCloth`, except armour parts |
| 4 | **Mods** | `mods` | Names starting `mod` (gun, melee, vehicle and robotic mods; armour mods are caught by the rule above) |
| 5 | **Weapons** | `weapons` | Names starting `gun`, `meleeWpn`, `meleeHand`, except weapon parts |
| 6 | **Gear Parts** | `gearparts` | Crafting parts: names starting `gun`, `meleeWpn` or `meleeTool` and ending `Parts` (such as `gunHandgunT1PistolParts` and `meleeToolAllSteelParts`), plus `armorParts` and `resourceLegendaryParts`. Weapons, Tools and Clothing exclude names ending `Parts`, so they're only here |
| 7 | **Tools** | `tools` | Names starting `meleeTool`, except tool parts. Plus `resourceRepairKit`, `resourceLockPick`, `resourceLockPickBundle`, `bucketEmpty` |
| 8 | **Medical** | `medical` | Names starting `medical`, `drug`. Tag `medical` |
| 9 | **Ingredients** | `ingredients` | Names starting `foodRaw`, `foodCrop`, `resourceCrop`. Plus `foodEgg`, `foodCornMeal`, `foodHoney`, `resourceAnimalFat`, and the three waters (`drinkJarRiverWater`, `drinkJarBoiledWater`, `drinkJarPureMineralWater`). Seeds (blocks starting `planted`) |
| 10 | **Food** | `food` | Names starting `food`, `drink` |
| 11 | **Valuables** | `valuables` | `resourceSilverNugget`, `resourceGoldNugget`, `resourceRawDiamond`, `oldCash`, `casinoCoin` (Dukes), treasure maps (tag `treasureMap`), and quest reward bundles (names starting `questReward`) |
| 12 | **Junk / Scrap** | `junk` | `resourceDoorKnob`, `resourceCandleStick`, `resourceRadiator`, `resourceFishingWeight`, `resourceTrophy1`, `resourceTrophy2`, `candle` |
| 13 | **Smelting** | `smelting` | Raw materials from mining: scrap iron, lead and brass, small stones, clay, sand, broken glass, coal, potassium nitrate, oil shale, and their bundles. What the forge makes (forged iron and steel) stays in Resources |
| 14 | **Electrical** | `electrical` | Blocks that need or make power (`powered="true"`): generator, solar and battery banks, relays, switches, timers, sensors, pressure plates, trip wires, speakers, electric traps, turrets, powered lights and powered doors. Blocks that work without power aren't here |
| 15 | **Vehicles** | `vehicles` | Names starting `vehicle`: the placeable vehicles and their chassis, handlebars, wheels and accessories. Plus `smallEngine` and `carBattery`, even though batteries have other uses. Vehicle mods stay in Mods, and the vehicles skill magazine in Books |
| 16 | **Furnishings** | `furnishings` | Every item starting `tool` (the workstation add-ons, such as the cooking pot and anvil). Blocks in the creative menu's decor, residential, commercial, industrial, plumbing, loot, signs, lighting, electrical and helper categories (`block_filter`): furniture, decoration, unpowered lights, appliances, storage boxes and workstations. Plus the player file cabinets. Not doors, garage doors, rocks or ore boulders |
| 17 | **Construction** | `construction` | All other blocks: building shapes, doors, windows, terrain, unpowered traps and mines. Plus `resourceWood`, `resourceWoodBundle`, `resourceCobblestones`, `resourceConcreteMix`, `resourceCement`, `resourceNail` |
| 18 | **Resources** | `resources` | Names starting `resource`, `unit_`. Plus `solarCell` |

Mods from this repo mostly follow the same naming, so their items sort themselves: Adapting Farming's crops start `foodCrop` (Ingredients), Expanded Cooking's meals start `food` (Food), and every High Tech Weapons item sorts correctly (weapons, ammo, Trinitite materials in Resources, the Prototype Bench and its tools in Furnishings). Expanded Cooking's stations and their tools sort into Furnishings too. The items that would land in the wrong type get the property, in [Adapting Farming v0.2.2](../../adapting-farming/v0.2.2/spec.md) (four forest forage items, from Resources to Ingredients) and [Expanded Cooking v0.2.2](../../expanded-cooking/v0.2.2/spec.md) (ten cooking ingredients, including milk and cheese, from Food to Ingredients).

### Items in two types

An item can belong to more than one type. It counts as matching each of them, so it's never flagged in any of them. It's set either with `also` in the types file or by listing several ids in the item's property. v0.1 starts with:

- **Water** (`drinkJarRiverWater`, `drinkJarBoiledWater`, `drinkJarPureMineralWater`): Ingredients and Food

### Unsorted items

Items with no property that match no rule are **unsorted**, and are never flagged in any box. That covers quest items, admin and test items, and items from other mods that don't follow vanilla naming and don't set the property. It avoids false warnings when a player uses other mods. An item can also be marked unsorted on purpose with `StorageType` `none`.

## The types file

The types live in the mod's `Config/typedstorage.xml`, not in code, so they're easy to tweak.

```xml
<typedstorage>
  <type id="books" name_key="bnTsTypeBooks">
    <match prefix="book" />
    <match prefix="note" />
    <match suffix="Schematic" />
    <match suffix="SkillMagazine" />
    <match tag="books" />
  </type>
  <type id="ingredients" name_key="bnTsTypeIngredients">
    <match prefix="foodRaw" />
    <match item="foodEgg" />
    <match item="drinkJarBoiledWater" also="food" />
    <match block_prefix="planted" />
  </type>
  <!-- ... -->
</typedstorage>
```

- `<type>`: `id` is saved on the box, so it must never change. `name_key` is its localization key. Types are checked in file order.
- `<match>`: one of `item` (exact name), `contains` (part of the name), `prefix`, `suffix`, `tag` (item tag), `group` (the item's `Group` property), `blocks="true"` (every block), `block_prefix`, `block_filter` (any of a comma list of the block's creative menu `FilterTags`, such as `SC_decor`) or `powered="true"` (blocks whose class needs or makes power: `BlockPowered` or `BlockPowerSource`). Every attribute on one match must hold. `also` adds a second type for the items it matches.
- `<exclude>`: the same attributes, to skip items a `match` would catch.
- **Other mods** can also patch it with the normal XPath commands, from a `Config/typedstorage.xml` in their own mod folder. The DLL applies them in mod load order, the same way the game patches its own files. This is a second option for bulk rules, such as "every item starting `hightech` is Weapons". For single items the property is better, because it doesn't depend on this file's format.
- The file only changes which items match which type. It **can't add new types** in v0.1. A type id the box saved that's no longer in the file shows as No type, and the saved id is kept in case it comes back.

## For other mods

Other mods build on this mod's types. This mod doesn't keep a list of other mods' items.

**The contract:** the 18 type ids in [the rules](#the-rules), plus `none`. They never change, because boxes save them.

**The hook:** a mod adds one property to its own item, in its own `items.xml`:

```xml
<item name="foodAppleRaw">
  <property name="StorageType" value="ingredients" />
</item>
```

- Several ids, separated by commas, put the item in several types: `value="ingredients,food"`.
- `none` marks the item as unsorted on purpose, so it's never flagged.
- Block items use the same property on the block, in `blocks.xml`.
- A mod can also add the property to another mod's or vanilla's items with an XPath `append` or `set`.

**Why a property:**

- **No hard dependency.** Without this mod, the game keeps the unknown property and ignores it, so the other mod works on its own. Its `ModInfo.xml` doesn't need to mention this mod.
- **Load order doesn't matter.** The game has no way for a mod to say it depends on another: mods load in alphabetical order of their folder names. This mod reads every item's property after all mods have loaded, so it sees the final items whichever order the mods loaded in.
- **It's inherited.** `Extends` copies properties, so a variant of a typed item gets the same type, unless it sets its own.
- **It wins.** The property overrides the naming rules, so a mod can fix an item that would land in the wrong type.

**Mistakes:** an id that isn't one of the 18 (or `none`) is ignored, and logged once as a warning naming the item and the id. If no id in the property is valid, the item falls back to the rules.

**Custom types later** keep this contract: custom types will start from the built-in ids, so the ids stay the stable base.

## Code

### Project

- Project `src/BinaryNest.TypedStorage`, built to `Mods/BinaryNest_TypedStorage/BinaryNest.TypedStorage.dll`, set up the same way as the throwing spears project (see the [C# modding guide](../../../guides/csharp-modding.md)).
- Harmony ID `com.binarynest.typedstorage`. `ModInfo.xml` sets `SkipWithAntiCheat`, because the mod does nothing without its DLL.
- Server and every client need the mod, as with any DLL mod.

### Components

| Component | What it does |
| --- | --- |
| **`TEFeatureBNStorageType`** | A new tile entity feature, added to storage blocks through XML. It holds the box's type id, saves and loads it, syncs it, and copies it on upgrade or downgrade. See [the feature](#the-tile-entity-feature) |
| **`StorageTypes`** | Loads `typedstorage.xml` (with other mods' patches), and works out which types each item belongs to, once, after the game's item data has loaded: from the item's `StorageType` property first, then the rules. It answers "does this item belong to this type?" with an array lookup by item id |
| **`XUiC_BNStorageTypePicker`** | A UI controller added to the container window header. It runs the Type picker and the Deposit button, and gives the header its bindings (`bn_typeable`, `bn_typed`, `bn_deposit_tooltip`). It also tracks the mismatch count and shows the warning message |
| **`DepositSimilar`** | Moves matching items from the backpack grid into the box, skipping locked slots. It follows the vanilla stash code (`XUiM_LootContainer.StashItems`): fill existing stacks with `TryStackItem`, then `AddItem` |
| **Harmony patches** | Small hooks into vanilla code. See [patches](#harmony-patches) |
| **Console command** | `typedstorage`, for testing and tuning. See [console command](#console-command) |

### The tile entity feature

Storage boxes are composite tile entities: a list of features, such as storage, a lock and a sign, read from the block's `CompositeFeatures` in `blocks.xml`. The game finds feature classes in every loaded mod DLL by their class name, so a new feature is the cleanest way to store the type.

- **XML:** one XPath `append` adds `<property class="TEFeatureBNStorageType" />` to every `CompositeFeatures` that has `TEFeatureStorage` and doesn't have `TEFeatureLandClaim`.
- **Class name:** the feature is saved by a hash of its class name, so `TEFeatureBNStorageType` must **never be renamed**. The `BN` prefix avoids a clash with a future vanilla feature.
- **Data:** the type id as a string, empty for No type. Saving the id rather than a number means reordering the types file never changes a box's type.
- **Save format:** `ushort` version (1), then the type id string. It's written in every stream mode, so it goes to clients and back to the server with the rest of the box.
- **`IsTypeable`:** true when the box was placed by a player (`Parent.PlayerPlaced`).
- **`SetType(id)`:** stores the id, then calls `Parent.SetModified()`. On a client that sends the box to the server, and on the server it sends it to nearby clients, exactly like an item moving in the box.
- **`UpgradeDowngradeFrom` and `CopyFromInternal`:** copy the type from the old box.
- **`GetActivationText`:** returns null, so vanilla's text is used. The type line is added by a patch.

### Harmony patches

All Postfixes. None skip the original method.

| Patch | Why |
| --- | --- |
| `XUiC_LootWindow.GetBindingValueInternal` | For `lootcontainer_name`: use the type as the title when a writable box has no label, and add " · Type" for boxes with no writable text |
| `XUiC_ItemStack.GetBindingValueInternal` | Adds a `bn_mismatch` binding, used by the highlight in the slot template. It's only true for slots in the container window (`StackLocation` is `LootContainer`) when the item is mismatched. Every other slot returns false straight away |
| `XUiC_LootContainer.HandleLootSlotChangedEvent` and `XUiC_LootContainer.OnTileEntityChanged` | Tell the picker controller the box's items changed, so it can recount mismatches, refresh the highlights and show the warning if the count went up. Between them these cover dragging, shift-clicking, Move All and the Deposit button |
| `BlockCompositeTileEntity.GetActivationText` | Adds the type line to the interact prompt for typed, player-placed boxes |

### XUi changes

| File | Change |
| --- | --- |
| `XUi_InGame/windows.xml` | In `windowLooting`'s header: add the picker rect (controller `BinaryNest.TypedStorage.BNStorageTypePicker, BinaryNest.TypedStorage`) with the combobox and Deposit button, and make room for it by moving the title label's right anchor |
| `XUi_InGame/templates.xml` | In the `item_stack` template: add the amber outline sprite and warning icon, both `visible="{bn_mismatch}"`. The patch answers `bn_mismatch` for every slot, and it's only true in the container window, so other grids are unaffected |

Exact positions, the amber colour and the warning icon sprite are chosen in game in Phase 2. Vanilla has no warning symbol in its XML, so the icon may be an existing UI sprite or a small new one.

### Console command

`typedstorage` (alias `ts`), for testing:

- `ts dump`: writes every item and block with its types to `typedstorage_items.csv` in the save folder, with a count per type and a list of unsorted items. Each row says where its types came from (the property, the rule that matched, or unsorted). Invalid ids in properties are listed at the end. Used to check and tune the type rules, and to find other mods' items that need the property.
- `ts info`: prints the type, owner and typeable state of the box you're looking at.
- `ts set <id>`: sets the type of the box you're looking at (`none` for No type). Used in Phase 1, before the picker.
- `ts item <name>`: prints one item's types and where they came from.
- `ts reload`: reloads `typedstorage.xml` without restarting.

### Performance

- Each item's types are worked out **once**, after the item data loads, and kept in an array by item id. Checking a slot is one array lookup.
- The `bn_mismatch` binding only does work for container slots. It's only read when a slot refreshes, not every frame.
- The interact prompt patch runs every frame while looking at a box. It does nothing for untyped boxes, and caches the type line per type so it doesn't build a new string each frame.

## Files

| File | What changes |
| --- | --- |
| `Mods/BinaryNest_TypedStorage/ModInfo.xml` | Mod info, `SkipWithAntiCheat` |
| `Config/blocks.xml` | Adds the type feature to storage blocks |
| `Config/typedstorage.xml` | The 18 types and their rules (new) |
| `Config/XUi_InGame/windows.xml` | The picker and Deposit button in the container window |
| `Config/XUi_InGame/templates.xml` | The mismatch highlight in the item slot |
| `Config/Localization.csv` | Type names, the picker label, the Deposit tooltip and the warning messages |
| `BinaryNest.TypedStorage.dll` | The feature, controllers, patches and console command |
| `src/BinaryNest.TypedStorage/` | The source, added to `src/BinaryNest.Mods.sln` |

## Build plan

1. **Phase 1: save a type.** The feature class, the XML patch, `ts info`, and setting a type from the console. Check it saves, loads, survives upgrade and downgrade, and stays off POI containers.
2. **Phase 2: picker and title.** The picker controller, the header XML, and the title patch.
3. **Phase 3: types.** `typedstorage.xml`, `StorageTypes`, the `StorageType` property, other mods' patches and `ts dump`. Tune the rules with the dump, and add the property to this repo's mods where they land in the wrong type.
4. **Phase 4: highlights and warning.** The slot template, the `bn_mismatch` binding and the change patches.
5. **Phase 5: Deposit.** The button and `DepositSimilar`.
6. **Phase 6: interact prompt.**
7. **Phase 7: multiplayer and saves.** A dedicated server with a client connected, adding the mod to an existing save, removing it, and other UI mods.

## Implementation notes

Details settled while building v0.1, on 2026-12-13. All of these are starting values to check in game.

- **Feature class:** `TEFeatureBNStorageType` is in the global namespace, like the vanilla features, so `blocks.xml` names it without a namespace. The XPath matches 449 vanilla blocks.
- **Header layout:** the title label's right anchor moves from -170 to -214. The picker rect takes the last 210 px: the combobox is 164 px wide, and the Deposit button sits after it. Both are hidden by bindings when they don't apply.
- **Colours and icons:** amber is `255,180,40`. The highlight is a `menu_empty3px` outline and the `ui_game_symbol_info_notice` icon in the slot's top right. Deposit uses `ui_game_symbol_store_similar_down`, the backpack's own "store similar" icon.
- **Warning count:** the mismatch count is kept per item, by total count in the box. Changes are batched and checked once a frame, so Move All gives one message. "3 items" means three different items. Adding to a stack of mismatched items that's already in the box shows the message again.
- **Deposit:** stops at the first item that doesn't fit, like the spec says. It works on the backpack window's grid, so it uses the same slots and locks the player sees.
- **Rebuilding the item types:** the per-item types are worked out again at each game start, and when the game's item list changes, such as joining a server.
- **Type rules:** a few vanilla items were added to the rules after checking the names in `items.xml`. See [the rules](#the-rules).

## Technical findings

Checked against V3.4.0 (b10) by decompiling `Assembly-CSharp.dll`, on 2026-12-13.

### Storage boxes

- Every storage block is a `CompositeTileEntity` with a list of features in `blocks.xml` (`TEFeatureStorage`, `TEFeatureLockable`, `TEFeatureSignable` and so on).
- `TileEntityCompositeData` finds feature classes with `ReflectionHelpers.FindTypesImplementingBase(typeof(ITileEntityFeature))`, which searches every loaded mod assembly. The class name used in XML is the type's short name. A mod feature needs a parameterless constructor. Inheriting from `TEFeatureAbs` gives empty defaults for everything.
- **Saving:** `TileEntityComposite.write` saves each feature as the hash of its name, then a size marker, then its data. `read` looks each hash up in the block's current features. An unknown hash logs a warning and is skipped. A feature missing from the save logs a warning and keeps its default values. This is why adding and removing the mod is safe.
- **Owner:** `TileEntityComposite.OnBlockAdded` stores the placing player as `Owner`, and `PlayerPlaced` is `Owner != null`. Prefabs are saved with no owner, so POI containers have none. Upgrades copy the owner.
- **Sync:** `TileEntity.setModified` on the server sends `NetPackageTileEntity` to nearby clients. On a client it sends the whole tile entity to the server, which reads it and sends it on to the other clients. The sign text and every item move use the same path.

### Player storage blocks

- The writable crates (wood, iron, steel, each with an insecure version), wall and desk safes, gun safes, coolers, the steel wall cabinet, mailboxes, cash register, file cabinet and produce baskets all use `TEFeatureStorage`, and only the crates have `TEFeatureSignable`.
- Craftable furniture, through the variant helpers (`cntWoodFurnitureBlockVariantHelper`, `…Helper2`), includes cabinets, bookcases, nightstands, desks and wine barrels. Several of these, such as `cntCounterHollowCabinet` and `cntBookcaseFull`, are the same blocks used as POI loot. That's why the owner check is needed, rather than a list of blocks.
- The land claim block (`keystoneBlock`) also has `TEFeatureStorage`, so the XML patch leaves it out.

### Container window

- `windowLooting` in `XUi_InGame/windows.xml` uses `XUiC_LootWindow`. The title label shows `{lootcontainer_name}`, and its right anchor leaves 170 px free in the header.
- `XUiC_LootWindow.SetTileEntityChest` sets the title to the block name, then replaces it with the sign text if the box has a non-empty sign.
- `xui.LootContainer` is the open box's `TEFeatureStorage`, so any controller can find the box and its features.
- The slots are `XUiC_ItemStack` controllers using the `item_stack` template in `XUi_InGame/templates.xml`. The container grid sets each slot's `StackLocation` to `LootContainer`.
- `XUiC_LootContainer.HandleLootSlotChangedEvent` runs when a slot changes from the UI, and `OnTileEntityChanged` when the box changes from code (quick moves, shift-click, other players).
- Controllers from a mod DLL are found by `ReflectionHelpers.GetTypeWithPrefix("XUiC_", name)`, with the assembly-qualified name in the XML.
- The vanilla combobox `ComboBoxList`1[System.String]` is used in 57 places in the vanilla XUi, so it's well tested.

### Quick move

- The vanilla deposit buttons (`btnMoveFillAndSmart`, `btnMoveAll`) are in the **backpack** window, and the take buttons are in the container window. Both use `XUiC_ContainerStandardControls`, which calls `XUiM_LootContainer.StashItems`.
- `StashItems` skips the player's locked slots and stack-locked slots, tries `TryStackItem` on every item, then `AddItem` depending on the move kind. It only moves backpack slots, never the toolbelt.
- There's no hook to filter which items it moves, so Deposit has its own short version of the same loop.
- The backpack window's toolbar has no free space: the category filter icons fill the left side. That's why Deposit goes in the container header instead.

### Interact prompt

- `BlockCompositeTileEntity.GetActivationText` asks each feature in turn and uses the first non-null text. `TEFeatureStorage` always returns one, so the type has to be added by a Postfix on the block's method.

### Items

- 1,436 items in vanilla `items.xml`. Only 329 set a `Group` directly, but `Extends` copies properties, so groups and tags are complete once loaded.
- Vanilla item names follow clear prefixes: `book` (133), `armor` (178), `melee` (109: `meleeWpn`, `meleeTool`, `meleeHand`), `resource` (80), `mod` (70), `ammo` (66), `food` (65), `gun` (36), `drink` (21), `drug` (18), `tool` (16), `medical` (8), `thrown` (7).
- Items and blocks keep every property in their XML in `DynamicProperties`, including ones the game doesn't know, and `Extends` copies them. So a `StorageType` property costs nothing when this mod isn't installed, and can be read from `ItemClass.Properties` or `Block.Properties` when it is.
- `ModManager` loads mods in alphabetical order of their folder names (`Array.Sort` on the folders), with no way to declare a dependency.
- The `junk` tag is too broad for the Junk / Scrap type: it includes crafting parts such as mechanical parts, springs and duct tape. Junk / Scrap uses a hand-picked list instead.
- Blocks have no names or groups that say "furniture": most are in the `Building` group. The creative menu's `FilterTags` (`MC_building`, `SC_decor`, `SC_doors` and so on) are the best signal. The game parses them into `Block.FilterTags` after `Extends` has copied the parent's properties. A few player blocks have none, such as the player file cabinets.
- Every block that takes power is a `BlockPowered` (relays, switches, sensors, traps, turrets, powered lights and doors) or a `BlockPowerSource` (generator, solar and battery banks). The creative menu's `SC_electrical` category is broader: it also has fridges, ovens and the TV, which don't need power.
- The seven treasure maps (`qt_...`) all have the `treasureMap` tag. Old Cash is `oldCash` and Dukes are `casinoCoin`.
- The game only loads its own list of config files, so `typedstorage.xml` has to be loaded by the DLL. Check in Phase 3 that the game ignores the unknown file in the mod's `Config` folder without an error. `XmlPatcher.PatchXml` is public, so other mods' patches can be applied the same way the game does.

## Decisions

Answers to the idea's open questions for v0.1. They can change after testing.

| Question | v0.1 choice | Why |
| --- | --- | --- |
| Every box, or only new typed boxes? | Every player-placed storage box, including other mods' | Agreed. The owner check keeps POI loot containers out |
| Can an item belong to more than one type? | Yes, as a listed exception, starting with water | Keeps sorting simple, with a way out for the obvious cases |
| Modded items with no matching rule? | Unsorted, never flagged | No false warnings with other mods |
| How do other mods give their items a type? | A `StorageType` property on their own items, with the type ids as the contract. Patching the types file is a second option for bulk rules | No dependency on this mod and no reliance on load order, which the game can't declare |
| How strong is the warning? | Highlight and a message, no option | Matches the mockup, and nothing is blocked |
| Strict mode? | No | Out of scope for v0.1 |
| Change the vanilla quick move, or a new button? | A new Deposit button | Vanilla buttons keep working the way players expect |
| Should Deposit top up mismatched stacks? | No | Deposit is about the box's type only |
| Where does the Deposit button go? | Container window header | There's no room in the backpack toolbar, and it belongs with the type |
| Dropdown or combobox for the picker? | Vanilla combobox | Gamepad support and no new popup code |

## Open questions

- Does the picker fit in the header of the narrowest windows (the 6-column cooler, trash can and file cabinet) without squashing the title too much?
- Do the starting type rules feel right? Check `ts dump`, especially Resources vs Construction vs Junk / Scrap, and where seeds and bundles go.
- Which warning icon? Vanilla has no warning symbol in its XML, so check the UI atlas in game.
- Does the vanilla tooltip message suit the warning, or is it too easy to miss?
- Do popular UI mods that replace `windowLooting` or the `item_stack` template still work? The XPath patches fail quietly if the elements are gone, so the mod should still load, but without the picker or highlights.
