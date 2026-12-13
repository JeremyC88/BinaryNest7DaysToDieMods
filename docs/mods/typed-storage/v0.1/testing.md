# Typed Storage Boxes v0.1: Testing

How to test [Typed Storage Boxes](../idea.md) v0.1, and the results so far. The [spec](spec.md) has the details, and the [roadmap](../roadmap.md) has the task checklist. The mod is in [`Mods/BinaryNest_TypedStorage`](../../../../Mods/BinaryNest_TypedStorage/README.md). What we know from the game code is in the spec's [technical findings](spec.md#technical-findings).

**Results so far (13 December 2026):** released as v0.1.0 after a playtest of the picker, window titles, interact prompt and type sorting, which all worked. The test checklist below is still to do. Checked outside the game:

- The DLL builds against V3.4.0 (b10) with no errors or warnings.
- The `blocks.xml` XPath, run against vanilla `blocks.xml`, adds the type feature to 449 blocks, and leaves out the land claim block.
- The `windows.xml` and `templates.xml` XPaths each find their target in vanilla.
- The name rules, run against the names in vanilla `items.xml`, sort the items as the spec expects. A simulation of the rules over vanilla and this repo's mods also sorted the blocks: every power-using block lands in Electrical, furniture, storage and workstations in Furnishings, and the rest in Construction. The only player-visible items left unsorted are hidden quest items, river water in a bucket and the domesticated chicken. Item mods are in `item_modifiers.xml`, so only the game can check those (`ts dump`).

Things most likely to need fixing in game, because they can only be checked there:

- The picker and Deposit button's positions and sizes in the header, and the title's room.
- The amber colour, and the warning icon sprite (`ui_game_symbol_info_notice`, the closest vanilla symbol).
- Whether the game finds the picker controller from the XML.

## Setup

1. Close the game, then run the [deploy script](../../../../README.md#deploying-mods-for-testing) from the repo root:

   ```powershell
   powershell -NoProfile -File tools/deploy-mods.ps1
   ```

2. Start the game with **EAC turned off**, and make a **new** test world.
3. Open the console (`F1`). Check for these lines:
   - `[BinaryNest.TypedStorage] Loading`
   - `[BinaryNest.TypedStorage] Loaded 18 storage types` (when you first open a box or use `ts`)
   - `[BinaryNest.TypedStorage] Sorted ... items and blocks into storage types`

   Also check for red errors that mention `BinaryNest_TypedStorage`, `TypedStorage`, `TEFeatureBNStorageType`, `typedstorage.xml`, `XUi` or `Harmony`. Stop here if there are any, and copy the first one.
4. In the console, turn on the creative menu with `cm`, and the debug menu with `dm`.

The mod's console command is `ts` (or `typedstorage`):

| Command | What it does |
| --- | --- |
| `ts info` | The type, owner and typeable state of the box you're looking at |
| `ts set <id>` | Sets the type of the box you're looking at. `ts set none` for No type |
| `ts item <name>` | The types of one item or block, and where they came from |
| `ts dump` | Writes every item and block with its types to `typedstorage_items.csv` in the save folder |
| `ts reload` | Reloads `typedstorage.xml` |

The type ids are `books`, `ammo`, `clothing`, `mods`, `weapons`, `gearparts`, `tools`, `medical`, `ingredients`, `food`, `valuables`, `junk`, `smelting`, `electrical`, `vehicles`, `furnishings`, `construction` and `resources`.

For each test, note **pass, fail or unsure**, and what happened. Please include any console errors, and a screenshot of anything that looks wrong in the window.

## A. Saving a type (phase 1)

1. Place a Wood Writable Storage Box (`cntWoodWritableCrate`). Look at it and run `ts info`. **Expected:** "Player placed: True", "Saved type id: (none)", "Active type: No type".
2. Run `ts set food`, then `ts info`. **Expected:** the type is `food` (Food).
3. Run `ts set bananas`. **Expected:** "Unknown type", and the list of ids. The type doesn't change.
4. Save and quit to the menu, load the world again, and run `ts info` on the box. **Expected:** still Food.
5. Upgrade the box to iron, then to steel, with a hammer or nail gun. Run `ts info` after each. **Expected:** still Food.
6. Find a POI with a loot container that is also a craftable block, such as a cabinet or bookcase. Look at it and run `ts info`, then `ts set food`. **Expected:** "Player placed: False", and "This box wasn't placed by a player".
7. Look at the land claim block and run `ts info`. **Expected:** "That box has no type feature".

## B. The Type picker and title (phase 2)

1. Open a new Wood Writable Storage Box. **Expected:** a **Type** picker on the right of the header, showing **No type**. No Deposit button. The title is vanilla.
2. Click the arrows to step through the types. **Expected:** No type and the 18 types, in the spec's order, wrapping round at the ends. The title changes to the type straight away, such as **Food**.
3. Try the scroll wheel over the picker, and a gamepad if you have one. **Expected:** both change the type.
4. Close and reopen the box. **Expected:** the picker shows the type you picked.
5. Write a label on the box (the sign text), then reopen it. **Expected:** the title is the label, not the type.
6. Clear the label. **Expected:** the title is the type again.
7. Place a Gun Safe (`cntGunSafe_Player`), give it the Weapons type and reopen it. **Expected:** the title is "Gun Safe · Weapons" (or the safe's name · Weapons), with Weapons in gold. If it shows `[F2CC85]` as text instead, the title doesn't support colour codes.
8. Place a cooler or another narrow box (6 columns). **Expected:** the picker still fits, and the title is shorter but readable. Take a screenshot.
9. Open a POI loot container. **Expected:** no picker, and the vanilla window.
10. Note whether the picker or button overlaps anything, and whether the title is cut off too early. Take a screenshot of the header.

## C. Types (phase 3)

1. Run `ts dump`. **Expected:** the console gives the path of `typedstorage_items.csv`. Open it.
2. Check the counts per type at the bottom, and look through the unsorted list. Note anything that looks wrong, such as an item in the wrong type, or something that should have a type but is unsorted.
3. Run `ts item` with a few items, and check each type:

   | Item | Expected |
   | --- | --- |
   | `foodCanChili` | food |
   | `foodRawMeat` | ingredients |
   | `drinkJarBoiledWater` | ingredients food |
   | `ammo9mmBulletBall` | ammo |
   | `thrownGrenade` | ammo |
   | `gunHandgunT1Pistol` | weapons |
   | `gunHandgunT1PistolParts` | gearparts |
   | `meleeWpnBladeT3MacheteParts` | gearparts |
   | `meleeToolAllSteelParts` | gearparts |
   | `armorParts` | gearparts |
   | `resourceLegendaryParts` | gearparts |
   | `meleeToolAxeT1IronFireaxe` | tools |
   | `modGunScopeSmall` | mods |
   | `modArmorHelmetLight` | clothing |
   | `armorPrimitiveHelmet` | clothing |
   | `medicalBandage` | medical |
   | `bookFiremansAlmanacHeat` | books |
   | `resourceForgedIron` | resources |
   | `resourceWood` | construction |
   | `resourceDoorKnob` | junk |
   | `resourceGoldNugget` | valuables |
   | `qt_sarah` | valuables (a treasure map) |
   | `resourceScrapIron` | smelting |
   | `resourceOilShale` | smelting |
   | `generatorbank` | electrical (a block) |
   | `ceilingLight01_player` | electrical (a powered light) |
   | `ironGarageDoor_PoweredRed` | electrical (a powered door) |
   | `toolCookingPot` | furnishings |
   | `workbench` | furnishings (a block) |
   | `lanternDecorLightWhite_player` | furnishings (an unpowered light) |
   | `cntFridgeStainlessSteel` | furnishings (needs no power) |
   | `trapSpikesWoodMaster` | construction (a trap that needs no power) |
   | `vehicleMinibikeChassis` | vehicles |
   | `vehicleBicyclePlaceable` | vehicles |
   | `carBattery` | vehicles |
   | `questRewardT1HandgunBundle` | valuables (a quest reward bundle) |
   | `cntFileCabinetTallClosedGrey_Player` | furnishings |
   | `plantedCorn1` | ingredients (a seed) |
   | `cntWoodWritableCrate` | furnishings (a block) |
   | `woodShapes` | construction (a block) |
   | `questItem` | unsorted |

4. Check the game didn't log an error about the unknown `typedstorage.xml` file in the mod's `Config` folder.

### Other mods

5. With Adapting Farming v0.2.2, Expanded Cooking v0.2.2 and High Tech Weapons installed, run `ts dump` and check none of their items are unsorted or in the wrong type. Their own v0.2.2 testing docs ([Adapting Farming](../../adapting-farming/v0.2.2/testing.md), [Expanded Cooking](../../expanded-cooking/v0.2.2/testing.md)) list the items with the property.
6. **The property:** add `<property name="StorageType" value="weapons" />` to a vanilla food item with an XPath in a test mod (or temporarily in this mod's `Config`), restart, and run `ts item` on it. **Expected:** weapons, from the property.
7. Change the value to `bananas`. **Expected:** a warning in the log naming the item and `bananas`, the item falls back to food, and `ts dump` lists it under invalid ids.
8. Change the value to `none`. **Expected:** unsorted (`MarkedNone`).
9. **Patching the types file:** in a test mod, add a `Config/typedstorage.xml` with an `append` into the Weapons type, such as `<append xpath="/typedstorage/type[@id='weapons']"><match item="foodCanChili" /></append>`, and move the item out of Food first with an `insertBefore`, or just check the dump. **Expected:** "Applied typedstorage.xml patches from ..." in the log, and the item follows the patched rules.

## D. Highlights and warning (phase 4)

1. Give a box the Food type. Put a can of chili in it. **Expected:** no highlight.
2. Put a stack of Forged Iron in it. **Expected:** an amber outline and a small warning icon on that slot, and the message "Forged Iron doesn't belong in Food".
3. Put more Forged Iron on the same stack. **Expected:** the message shows again. Note whether that's helpful or annoying.
4. Put a quest item or another unsorted item in it. **Expected:** no highlight and no message.
5. Put Boiled Water in it. **Expected:** no highlight (water is Ingredients and Food).
6. Fill the backpack with a mix of items, and use the vanilla Move All button from the backpack. **Expected:** one message, "3 items don't belong in Food" (with the number of different mismatched items), not one per item.
7. Close and reopen the box. **Expected:** the highlights are still there, but no message.
8. Change the type to Resources. **Expected:** the highlights move straight away: Forged Iron is fine, the chili is flagged. No message.
9. Change it to No type. **Expected:** no highlights.
10. Check the backpack and toolbelt slots. **Expected:** never highlighted.
11. Open a POI loot container with mixed loot. **Expected:** no highlights.

## E. Deposit (phase 5)

1. Give a box the Food type. **Expected:** an amber "store similar" button next to the picker, with the tooltip "Deposit Food items".
2. Put some food, some ammo and some iron in the backpack, and some food on the toolbelt. Press Deposit. **Expected:** only the backpack food moves into the box. The toolbelt food, ammo and iron stay.
3. With a part stack of a food item already in the box, deposit more of it. **Expected:** it tops up that stack first, then uses empty slots.
4. Lock a backpack slot with food in it (the lock button in the backpack window), then press Deposit. **Expected:** the locked slot stays.
5. Fill the box until there's no room, then press Deposit with more food in the backpack. **Expected:** it stops, and the rest stays in the backpack. Nothing is lost.
6. Give the box No type. **Expected:** the Deposit button is hidden. The vanilla quick-move buttons still work as normal.

## F. Interact prompt (phase 6)

1. Look at a typed box. **Expected:** the vanilla prompt, such as "[E] Open Wood Writable Storage Box", with the type on a second line, in gold. (Playtested before the colour was added: the prompt and type line worked, in white.)
2. Put mismatched items in it and look at it again. **Expected:** still only the type, nothing about mismatched items.
3. Look at a box with No type, and a POI container. **Expected:** the vanilla prompt.
4. Look at a big box made of several blocks, if there is one, from each part. **Expected:** the type shows from every part.

## G. Multiplayer and saves (phase 7)

### Dedicated server

Run a dedicated server with the mod, and connect a client with the mod. If you have a second client, use it too.

1. On a client, place a box and give it a type. **Expected:** it works the same as single player.
2. Close it, and open it from a second client (or relog). **Expected:** the same type, title and highlights.
3. Restart the server. **Expected:** the type is kept.
4. Deposit and Move All on a client. **Expected:** the items arrive, and nothing is duplicated or lost.

### Adding to an existing save

5. Load a save that was made without the mod, with storage boxes in it. **Expected:** the boxes open normally with No type, and the items are all there. The log shows a warning per box type that a feature "will use default values". That's expected.

### Removing from a save

6. Give some boxes types and put items in them, save, quit, and remove the mod. Load the save. **Expected:** the boxes open in the vanilla window with all their items. The log shows warnings about skipping a feature. Note the exact warning text.

### Other UI mods

7. If you use another mod that changes the container window or item slots, test with it. Note anything that breaks or overlaps.

## Acceptance checklist

- [ ] No errors in the console on load
- [ ] The type saves, loads, and survives upgrade and downgrade
- [ ] POI containers and the land claim block never get a type
- [ ] The picker works with the mouse, the scroll wheel and a gamepad
- [ ] The title follows the spec's rules
- [ ] The types match the spec for the items in C3, and `ts dump` looks right
- [ ] The `StorageType` property and other mods' patches work
- [ ] Mismatched slots are highlighted, only in the container
- [ ] The warning shows once for items added, not on opening
- [ ] Deposit moves only matching backpack items, and skips locked slots and the toolbelt
- [ ] The interact prompt shows the type only
- [ ] Works on a dedicated server
- [ ] Adding to and removing from a save tested, and the result written in the README
