# Typed Storage Boxes (BinaryNest_TypedStorage)

**Give the storage boxes you place a type, such as Food or Ammo.** This is v0.1 on the [roadmap](../../docs/mods/typed-storage/roadmap.md), from the [Typed Storage Boxes idea](../../docs/mods/typed-storage/idea.md). The [v0.1 spec](../../docs/mods/typed-storage/v0.1/spec.md) has the details and the [v0.1 testing doc](../../docs/mods/typed-storage/v0.1/testing.md) has the tests.

**Version:** 0.1.0 ([release](https://github.com/JeremyC88/BinaryNest7DaysToDieMods/releases/tag/typedstorage-v0.1.0)). Playtested in part, with most of the test checklist still to do
**Requires:** nothing
**Built against:** V3.4.0 (b10)
**Code:** has a DLL (`BinaryNest.TypedStorage.dll`), so **EAC must be turned off**. With EAC on, the game skips the whole mod
**Multiplayer:** the server and every client need the mod

## What it does

- **Type picker:** every storage box you place gets a **Type** picker in the header of its window. Pick No type (the default) or one of 18 types: Books, Ammo, Clothing & Armour, Mods, Weapons, Gear Parts, Tools, Medical, Ingredients, Food, Valuables, Junk / Scrap, Smelting, Electrical, Vehicles, Furnishings, Construction and Resources.
- **Highlights:** items in the box that belong to a different type get an amber outline and a warning icon. When you add some, a message says so, such as "Forged Iron doesn't belong in Food". Nothing is blocked.
- **Title:** a box with no label shows its type as its title. A box with a label keeps the label. Boxes you can't write on show "Gun Safe · Weapons", with the type in gold.
- **Deposit:** an amber button next to the picker moves everything of the box's type from your backpack into the box. It skips the toolbelt and locked slots.
- **In the world:** looking at a typed box shows its type in gold under the usual prompt.
- **Only boxes you place.** Loot containers in POIs, and the land claim block, never get a type.

Items that fit no type, such as quest items, are never flagged.

## For other mods

Give your own items a type with one property, in your own `items.xml` (or `blocks.xml` for blocks):

```xml
<property name="StorageType" value="ingredients" />
```

- The ids are `books`, `ammo`, `clothing`, `mods`, `weapons`, `gearparts`, `tools`, `medical`, `ingredients`, `food`, `valuables`, `junk`, `smelting`, `electrical`, `vehicles`, `furnishings`, `construction` and `resources`. They never change.
- List several with commas (`value="ingredients,food"`), or use `none` to never be flagged.
- Your mod doesn't need this mod: without it the game ignores the property. Load order doesn't matter.

For bulk rules, a mod can also patch `Config/typedstorage.xml` with XPath, from a `Config/typedstorage.xml` in its own folder. The [spec](../../docs/mods/typed-storage/v0.1/spec.md#for-other-mods) has the details.

## Files

| File | What it does |
| --- | --- |
| `Config/blocks.xml` | Adds the type feature to every storage block, except the land claim block |
| `Config/typedstorage.xml` | The types and the rules that sort items into them. Read by the DLL, not the game |
| `Config/XUi_InGame/windows.xml` | The picker and Deposit button in the container window header |
| `Config/XUi_InGame/templates.xml` | The mismatch highlight on item slots |
| `Config/Localization.csv` | Type names and messages |

## The code

The source is in [src/BinaryNest.TypedStorage](../../src/BinaryNest.TypedStorage/).

| Part | What it does |
| --- | --- |
| `TEFeatureBNStorageType` | A tile entity feature that saves the box's type with the box, and keeps it on upgrade. **Never rename it**: saves store it by a hash of its name |
| `StorageTypes` | Loads the types file and other mods' patches, and works out each item's types once per game |
| `XUiC_BNStorageTypePicker` | The picker, the Deposit button and the mismatch warning |
| `DepositSimilar` | Moves matching backpack items into the box |
| `ConsoleCmdTypedStorage` | The `ts` console command, for testing |

| Patch | What it does |
| --- | --- |
| `XUiC_LootWindow.GetBindingValueInternal` | The window title |
| `XUiC_ItemStack.GetBindingValueInternal` | The `bn_mismatch` binding for the slot highlight |
| `XUiC_LootContainer.HandleLootSlotChangedEvent` and `OnTileEntityChanged` | Tell the picker the box's items changed |
| `BlockCompositeTileEntity.GetActivationText` | The type line in the interact prompt |

To rebuild it: `dotnet build src/BinaryNest.TypedStorage -c Release`. The build copies the DLL here. It finds the game from `tools/deploy-mods.local.txt`, the `BINARYNEST_7D2D_DIR` environment variable or `-p:GameDir=...`.

## Console command

`ts` (or `typedstorage`): `ts info` and `ts set <id>` for the box you're looking at, `ts item <name>` for one item, `ts dump` to write every item's types to a CSV in the save folder, and `ts reload` to reload the types file.

## Testing it

1. Close the game and run `tools/deploy-mods.ps1`.
2. Start the game with EAC off, in a new test world.
3. Open the console (F1) and check for `[BinaryNest.TypedStorage] Loading`.
4. Place a Wood Writable Storage Box and open it. The testing doc has the full tests.

## Adding and removing it

- **Adding to a save:** boxes start with No type. The log shows a warning per box type that a feature "will use default values", which is expected. Not tested yet.
- **Removing from a save:** boxes should keep their items, and the log shows a warning that the type is skipped. Not tested yet.
