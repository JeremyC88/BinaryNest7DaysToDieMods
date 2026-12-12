# Return of the Throwing Spears v0.1: Testing

How to test [Return of the Throwing Spears](../idea.md) v0.1, and the results so far. The [spec](spec.md) has the exact values, and the [roadmap](../roadmap.md) has the task checklist. The mod is in [`Mods/BinaryNest_ThrowingSpears`](../../../../Mods/BinaryNest_ThrowingSpears/README.md). What we know from the game code is in the spec's [technical findings](spec.md#technical-findings).

**Results so far (12 December 2026):** throwing (A2), damage to a zombie (A7) and picking the spear up from a block and a body (B2, B5) work in game. Two bugs were found:

- **Fixed and retested:** the spear never landed, and the console filled with `NullReferenceException` from `ItemAction.GetDismemberChance`.
- **Fixed and retested:** the first throw after picking a spear up did nothing and showed no power bar (B9). The same fix covers switching weapons and reload, which still need checking (B10, B11).

## Setup

1. Close the game, then run the [deploy script](../../../../README.md#deploying-mods-for-testing) from the repo root:

   ```powershell
   powershell -NoProfile -File tools/deploy-mods.ps1
   ```

2. Start the game with **EAC turned off**, and make a **new** test world.
3. Open the console (`F1`). Check for `[BinaryNest.ThrowingSpears] Loading`, and for red errors that mention `BinaryNest_ThrowingSpears`, `ThrowingSpear` or `Harmony`. Stop here if there are any, and copy the first one.
4. In the console, turn on the test tools:

   ```
   dm
   cm
   showhits
   ```

   `dm` turns on the debug menu, `cm` the creative menu and `showhits` the hit details. Use the debug spawn menu, or `se`, to spawn zombies.

`giveself` options are: item, quality, count, put in inventory, add weapon mods. It adds weapon mods by default, which would change the damage, so **always end with `true false`**:

```
giveself meleeWpnSpearT0StoneThrowingSpear 1 1 true false
```

For each test, note **pass, fail or unsure**, and what happened. Please include any numbers and console errors.

## A. Throwing (Stone Throwing Spear)

Do A to C with the Stone Throwing Spear first. If the throw itself doesn't work, stop and report it before going on.

1. Hold the spear and attack. **Expected:** the same stab as the vanilla Stone Spear.
2. Hold the power attack for about a second, then let go. **Expected:** the power bar fills while you hold, then the spear flies forward and leaves your hand. Your hand is empty after the throw.
3. Note what the throw looks like: is there a wind-up and throw animation, or does the spear just vanish from your hand?
4. Watch the spear in flight. **Expected:** it flies point first and arcs down. Note if it flies sideways or backwards.
5. Tap the power attack quickly. **Expected:** the spear still flies a few metres, not straight down at your feet.
6. Throw from full stamina and watch the stamina bar. **Expected:** about 37 stamina used. With less than about 20 stamina, the throw shouldn't start.
7. Throw at a zombie with `showhits` on. **Expected:** about 46 damage on a body hit at quality 1, much more than a stab (12).
8. Throw at a wooden block. **Expected:** it takes block damage (less on wood, stone and metal, like the vanilla spear).

## B. Getting it back

1. Throw the spear into a wall. **Expected:** it sticks in the wall, point in.
2. Look at it. **Expected:** an interact prompt. Press interact. **Expected:** the spear goes back into your inventory.
3. Throw it onto the ground. **Expected:** it sticks in the ground and can be picked up the same way.
4. Open the compass and map while a spear is stuck somewhere. **Expected:** a yellow spear marker.
5. Throw the spear into a zombie and kill it. Try to pick the spear out of the body. Note whether you can.
6. Loot or harvest the body until it disappears. **Expected:** the spear drops on the ground next to where the body was, and can be picked up.
7. Fill your inventory, then try to pick a spear up. **Expected:** an "inventory full" message, and the spear stays.
8. Throw a spear into the sky, or somewhere it won't hit anything, and note what happens.
9. Throw a spear, pick it up and hold the power attack straight away. **Expected:** the power bar shows on the first press, and it throws.
10. Switch to another weapon and back, then hold the power attack. Do the same after pressing reload with the spear out. **Expected:** the same.
11. Start charging a throw, switch weapon while still holding the button, let go, then switch back and throw. **Expected:** the first press works, and the spear isn't thrown by itself.

## C. Quality, durability and mods

1. Get a quality 4 spear with a mod in it: `giveself meleeWpnSpearT0StoneThrowingSpear 4 1 true true`. Note its quality, durability and mods.
2. Throw it into a zombie and pick it back up. **Expected:** the same quality and mods, and 1 less durability.
3. Do the same with a throw into a wall. **Expected:** the same result.
4. Use the spear until it breaks (0 durability). **Expected:** the power attack plays the jammed sound and doesn't throw.
5. Repair it with Small Stones. **Expected:** it works again.
6. Add a cosmetic to a spear, throw it and pick it up. **Expected:** the cosmetic is kept.

## D. Iron and Steel Throwing Spears

Repeat A1, A2, A7, B1, B2 and C2 with each one.

| Spear | Command | Expected throw damage at quality 1 | Expected stamina |
| --- | --- | --- | --- |
| Iron | `giveself meleeWpnSpearT1IronThrowingSpear 1 1 true false` | About 77 | About 41 |
| Steel | `giveself meleeWpnSpearT3SteelThrowingSpear 1 1 true false` | About 127 | About 45 |

## E. Crafting and unlocks

1. Start a new character. Open the crafting menu and search for "Throwing". **Expected:** the Stone Throwing Spear can be crafted in the backpack, at quality 1, with the same ingredients as the Stone Spear.
2. Open the Spears crafting skill window. **Expected:** the three throwing spears are listed next to the vanilla spears, at the same levels.
3. Read a Spear Hunter magazine (or use the creative menu) to raise Spears to 11 and then 36. **Expected:** the Iron, then Steel Throwing Spear unlock at the same time as the vanilla ones. The Steel one needs a workbench.
4. Check the icons and descriptions. **Expected:** vanilla spear icons with a gold tint, and descriptions that explain the throw.
5. Scrap a throwing spear. **Expected:** the same as scrapping the vanilla spear.

## F. Save and reload

1. Throw a spear into a wall and leave it there. Save and quit to the menu, then load the world again.
2. Note whether the spear is still in the wall, lying on the ground as an item, or gone.

## G. Dedicated server

Run a dedicated server with the mod, and connect a client with the mod. If you have a second client, use it to watch.

1. Throw a spear at a zombie. **Expected:** it hits and does damage.
2. Pick it up from a wall and from a body. **Expected:** both work.
3. With a second player watching: note whether they see the spear fly and stick.

## Acceptance checklist

- [ ] No errors in the console on load
- [ ] All three spears stab like the vanilla spear at their tier
- [ ] All three throw on the power attack, and a tap throws a short way
- [ ] Throws do about 3.85x melee damage
- [ ] Spears can be picked up from blocks, the ground and bodies
- [ ] Quality, durability, mods and cosmetics are kept through a throw
- [ ] A broken spear can't be thrown
- [ ] Recipes and unlocks match the vanilla spears
- [ ] Works on a dedicated server
- [ ] Removing the mod from a save tested, and the result written in the README
