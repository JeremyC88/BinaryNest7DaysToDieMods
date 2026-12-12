# Return of the Throwing Spears v0.1: Spec

Exact requirements for v0.1 of [Return of the Throwing Spears](../idea.md): how the spears work, their values, recipes, unlocks and the code they need. The [roadmap](../roadmap.md) has the version's status and task checklist, and the [testing doc](testing.md) has the tests.

All damage, stamina and durability values are **starting values for playtesting**.

**Goal:** three throwing spears, one at each vanilla spear tier, that stab on the attack and throw on the power attack, and can be picked back up with their quality, durability and mods.

**Status:** implementing. Everything below is built in [`Mods/BinaryNest_ThrowingSpears`](../../../../Mods/BinaryNest_ThrowingSpears/README.md) and passes the offline checks (the XML is valid and the DLL builds), but **nothing has been tested in game yet**. The [decisions](#decisions) are starting choices, to confirm after testing.

## Scope

### What's in v0.1

- Stone, Iron and Steel Throwing Spears
- Throwing on the power attack, with hold-to-charge
- Pickup from blocks, the ground and bodies
- Quality, durability and mods kept through a throw
- Recipes and unlocks, the same as the vanilla spears
- A small DLL with four Harmony patches

### Out of scope for v0.1

- New models, icons, animations, sounds and effects. Everything reuses the vanilla spears
- Loot and trader stock
- New perks or perk changes
- Anything in the [roadmap backlog](../roadmap.md#later-versions)

## The spears

| Spear | Internal name | Extends | Melee damage | Throw damage | Throw stamina | Gravity |
| --- | --- | --- | --- | --- | --- | --- |
| **Stone Throwing Spear** | `meleeWpnSpearT0StoneThrowingSpear` | `meleeWpnSpearT0StoneSpear` | 12 | 46 | 36.9 | -7.5 |
| **Iron Throwing Spear** | `meleeWpnSpearT1IronThrowingSpear` | `meleeWpnSpearT1IronSpear` | 20 | 77 | 40.6 | -6 |
| **Steel Throwing Spear** | `meleeWpnSpearT3SteelThrowingSpear` | `meleeWpnSpearT3SteelSpear` | 33 | 127 | 44.8 | -6 |

Damage is at quality 1 with no perks or mods. Quality, the Spear Hunter perk and mods raise both melee and throw damage the same way they raise the vanilla spear's. For comparison, the vanilla spear's melee power attack does 2x its melee damage (24, 40 and 66).

### Attack (melee)

- The same stab as the vanilla spear at that tier: `Action0` is copied unchanged.
- Melee damage, attack speed, stamina, durability, armour piercing and mod slots are the same as vanilla.
- There's **no melee power attack**. The power attack is the throw. That's the trade-off against the vanilla spear.

### Power attack (throw)

`Action1` uses the game's `ThrownWeapon` action. These are the old vanilla values, which are still in vanilla `items.xml` as comments.

| Property | Value | What it does |
| --- | --- | --- |
| `Class` | `ThrownWeapon` | Throws the held item as a projectile |
| `Hitmask_override` | `Bullet` | What the spear can hit |
| `Delay` | 1.2 | Seconds between throws |
| `Throw_strength_max` | 18 | Speed when fully charged |
| `Max_strain_time` | 1 | Seconds to fully charge |
| `Throw_strength_default` | 6 | The minimum speed, for a quick tap (needs the [DLL](#code)) |
| `FlyTime` | 0 | Gravity pulls from the start |
| `Gravity` | -7.5 (stone), -6 (iron and steel) | Heavier drop for the stone spear |
| `LifeTime` | 60 | Seconds before a spear that never hits anything disappears |
| Stamina requirement | 20.1 (stone), 22.8 (iron and steel) | Can't throw below this much stamina |

- **Hold to charge:** hold the power attack to wind up, and let go to throw. The game's throw power bar shows while charging. Speed is `held seconds / 1 × 18`, at least 6.
- **Throw damage:** the "Throw" effect group adds +285% to entity and block damage on the secondary action, so a throw does **3.85x** melee damage.
- **Stamina:** the throw costs 36.9, 40.6 or 44.8 stamina, taken when the spear leaves your hand.
- **Durability:** a throw that hits something uses 1 durability, like a melee hit. A spear at 0 durability can't be thrown.

### Getting the spear back

- **In a block or the ground:** the spear sticks where it hits (`IsSticky`). Look at it and press the interact key to pick it up.
- **In a zombie or animal:** the spear sticks in the body. It drops on the ground next to the body when the body is removed (looted, harvested or despawned). It doesn't go into the body's loot. This is how the game's thrown weapon code works, and arrows work the same way.
- **Finding it:** a thrown spear shows on the compass and map with the vanilla `spear` marker.
- **What comes back:** the same item, with its quality, durability, mods and cosmetics.
- **Inventory full:** the game shows "inventory full" and the spear stays where it is.

The sticky settings are the old vanilla values: `StickyOffset` 0.7, `StickyColliderUp` 1, `StickyColliderRadius` 0.1, `StickyColliderLength` 2. `StickyMaterial` uses the spears' normal materials, because the old sticky ones are no longer in the game. It can't be left out: the game would give a landed spear an empty material, which shows as bright pink.

## Recipes

The same ingredients and crafting area as the vanilla spear at each tier.

| Spear | Ingredients | Where |
| --- | --- | --- |
| Stone Throwing Spear | 5 Small Stones, 3 Plant Fibers, 3 Wood | Backpack |
| Iron Throwing Spear | 16 Forged Iron, 10 Wood, 2 Leather, 2 Duct Tape | Backpack |
| Steel Throwing Spear | 1 Steel Spear Parts, 10 Forged Steel, 10 Wood, 3 Duct Tape | Workbench |

Higher quality costs more, the same as vanilla (the recipes copy vanilla's `CraftingIngredientCount` effects).

## Unlocks

Each throwing spear unlocks with the vanilla spear at the same tier, in the vanilla **Spears** crafting skill (`craftingSpears`), which the Spear Hunter magazines level up.

| Spear | Recipe unlocks | Quality 1–6 unlocks at |
| --- | --- | --- |
| Stone Throwing Spear | 1 | 1, 2, 4, 6, 8, 10 |
| Iron Throwing Spear | 11 | 11, 15, 20, 25, 30, 35 |
| Steel Throwing Spear | 36 | 36, 43, 51, 59, 67, 75 |

The spears are added to the skill's list in the crafting skill window.

## Assets

- **Models:** the vanilla spear models, through `Extends`.
- **Icons:** the vanilla spear icons (`CustomIcon`), tinted gold (`CustomIconTint` `ffe0a0`) so they look different in the inventory.
- **Animations:** the vanilla spear's. The thrown weapon code triggers the `WeaponPreFire` and `WeaponFire` animation events. If the spear animations don't have a wind-up for them, the spear just leaves your hand. Check this in testing.
- **Sounds:** the melee swing sound (`spear_fire`) on the throw, and the vanilla stab sounds on hits. The old `spear_throw` sound may not exist any more, so it isn't used.

## Code

The mod has a small DLL, `BinaryNest.ThrowingSpears.dll`, built from [src/BinaryNest.ThrowingSpears](../../../../src/BinaryNest.ThrowingSpears/). It needs **EAC turned off**. `ModInfo.xml` sets `SkipWithAntiCheat`, so with EAC on the game skips the whole mod instead of loading spears that don't throw properly.

| Patch | Type | Why |
| --- | --- | --- |
| `ItemActionThrownWeapon.instantiateProjectile` | Postfix | The thrown spear keeps a reference to the item in your hand, and the game clears that item straight after the throw. The patch gives the spear its own copy (`ItemValue.Clone()`). Without it, the thrown spear does no damage from the item's effects, and gives back an empty item when picked up. The patch also gives the spear its own action data holding that copy. Without it, the game looks for the item in the empty hand slot when the spear lands, and logs an error every physics tick instead of hitting |
| `ItemActionThrownWeapon.ExecuteAction` | Postfix | The throw strength comes only from how long you held the button, so a quick tap drops the spear at your feet. The patch raises it to at least `Throw_strength_default` when you let go |
| `ItemActionThrownWeapon.CancelAction` | Postfix | Putting the spear away or throwing it marks the throw as cancelled, and the next power attack then does nothing. A spear picked up into the same slot keeps that mark, so its first throw was lost. The patch clears it |
| `ItemActionThrownWeapon.StartHolding` | Postfix | Switching weapon while charging a throw leaves the spear waiting for a button release it never gets, so the next power attack does nothing. The patch resets that when you take the spear out |

All four patches only affect items that use the `ThrownWeapon` action. No vanilla item does.

Splitting the code into its own modlet wouldn't help: without the fix, throwing doesn't work at all. So the whole mod needs EAC off.

## Files touched

| File | What changes |
| --- | --- |
| `Config/items.xml` | The three spears |
| `Config/recipes.xml` | Their recipes |
| `Config/progression.xml` | Their unlocks in `craftingSpears` |
| `Config/Localization.csv` | Names and descriptions |
| `BinaryNest.ThrowingSpears.dll` | The Harmony patches |
| `ModInfo.xml` | `SkipWithAntiCheat` |

### Game systems involved

- `items.xml`: new items that `Extends` the vanilla spears, with `param1="Action1"` so the vanilla power attack isn't merged into the throw.
- `item_modifiers.xml`: not changed. The spears keep the vanilla spear tags, so the same mods fit.
- `recipes.xml` and `progression.xml`: as above.
- `nav_objects.xml`: not changed. The vanilla `spear` marker is still there.
- `loot.xml` and `traders.xml`: not changed in v0.1.

## Build plan

1. **Phase 1 (done):** find the old thrown spear setup and check the game code. See [technical findings](#technical-findings).
2. **Phase 2 (built):** all three spears, recipes, unlocks and descriptions.
3. **Phase 3 (built):** the Harmony fix, so pickup returns the real item.
4. **Phase 4 (testing):** test throw, pickup, quality, durability and mods with the Stone Throwing Spear first, then Iron and Steel. See the [testing doc](testing.md).
5. **Phase 5:** balance, multiplayer, and removing the mod from a save.

The idea's Phase 6 (animation, sounds and effects) is in the [backlog](../roadmap.md#later-versions).

## Technical findings

Checked against V3.4.0 (b10) by decompiling `Assembly-CSharp.dll`, on 2026-12-06.

### Vanilla reference

- Vanilla `items.xml` still has the old thrown spear setup as comments on all three spears, marked "Keep for modding": the sticky properties, `Action1` with `Class` `ThrownWeapon`, and a "Throw" effect group. v0.1 uses those values.
- The vanilla spears' `Action1` is now a melee power attack (`DynamicMelee` with `UsePowerAttackAnimation`).

### What we know from the game code

- `ItemActionThrownWeapon` and `ThrownWeaponMoveScript` are still in the game, and nothing in vanilla uses them.
- **`Extends` doesn't copy `effect_group` or `stats`.** Each item only gets the effects and stats in its own XML. Properties are copied, and the inner properties of a class like `Action1` are **merged** with the child's. `Extends` with `param1` lists properties or classes not to copy, which is how the vanilla power attack is left out.
- **The item-clearing bug:** `ItemActionThrownWeapon.instantiateProjectile` passes `invData.itemValue` (the item in the hand) to the thrown spear without copying it. Then `Inventory.DecHoldingItem` calls `ItemStack.Clear`, which calls `ItemValue.Clear` on that same object. Grenades (`ItemActionThrowAway`) clone the item first. This is what the DLL fixes.
- **Throw strength:** `ItemActionThrownWeapon.ExecuteAction` sets strength to `min(Max_strain_time, held) / Max_strain_time × Throw_strength_max`. It reads `Throw_strength_default` but never uses it.
- **Damage:** the throw uses the item's `EntityDamage` and `BlockDamage` with the `secondary` tag and the item's tags, so quality, perks and mods apply. The damage type is piercing.
- **Durability:** each hit adds `DegradationPerUse` to the thrown item. A spear at 0 durability plays the jammed sound instead of throwing.
- **Pickup:** a spear that hits a block becomes a projectile item (`ProjectileManager.AddProjectileItem`). Looking at it and pressing interact calls `ThrownWeaponMoveScript.TryCollect`, which only works if the item `IsSticky`.
- **Bodies:** a spear in an entity is parented to it. When it's destroyed with the body, it drops the item next to the body (`ItemDropServer`).
- **Multiplayer:** only the thrower's game creates the flying spear. Other players may not see it fly. Damage and the dropped item go through the server.
- **Saving:** stuck spears are kept in memory by `ProjectileManager`, not in the save. When the game shuts down it removes them all, which tries to drop each one as an item. It's not clear whether those drops are saved.

## Decisions

Starting choices for the idea's open questions. Change them after testing if they don't feel right.

| Question | v0.1 choice | Why |
| --- | --- | --- |
| Hold-and-release or tap? | Hold to charge, with a minimum for a tap | That's how the game's code works, and the minimum stops a tap wasting the throw |
| Break on impact? | No, only durability | Simple, and losing a spear you can't find is already a cost |
| How long does a thrown spear stay? | Until it's picked up, the area unloads, or the game closes | That's how the game's code works. A spear that never hits anything disappears after 60 seconds |
| New throw perks? | No. Spear Hunter affects the throw the same way it affects melee | Keeps v0.1 small. Throw perks are in the backlog |
| Lower melee damage than vanilla? | No. Same melee as vanilla, but no melee power attack | Losing the power attack is already a real choice |
| Carry several and throw them in a row? | Yes, no limit | They don't stack, so each one takes a slot, which limits it naturally |

## Open questions

- Does the spear fly point first? The game turns the model to face its flight path assuming the model points along its up axis. If the vanilla spear model points another way, it will fly sideways. A fix would need C# or a model change.
- Does the spear show a wind-up and throw animation, or just disappear from the hand?
- Are 46, 77 and 127 throw damage right? Compare with the bows and crossbows at the same tier.
- Is 1 durability per throw right, or should a throw wear the spear more than a stab?
- Are stuck spears lost on save and reload, or dropped as items?
- Should the iron and steel spears get a different gold tint, or does the tint need to change at all?
