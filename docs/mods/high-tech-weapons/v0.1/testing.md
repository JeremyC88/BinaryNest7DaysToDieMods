# High Tech Weapons v0.1: Testing

How to test [High Tech Weapons](../idea.md) v0.1, and the results so far. The [spec](spec.md) has the exact values and build stages, and the [roadmap](../roadmap.md) has the task checklist. The mod is in [`Mods/BinaryNest_Weapons`](../../../../Mods/BinaryNest_Weapons/README.md). What we know from the game code is in the spec's [technical findings](spec.md#technical-findings).

v0.1 was built in phases, following the [spec's plan](spec.md#phases), so the tests are grouped the same way. Phase 1 built the prototypes, Phase 2 the first complete path, and Phases 3–7 the rest of the weapon set.

## Setup

1. Close the game, then run the [deploy script](../../../../README.md#deploying-mods-for-testing) from the repo root:

   ```powershell
   powershell -NoProfile -File tools/deploy-mods.ps1
   ```

2. Start a **new** test world. Open the console (`F1`) and check for red errors that mention `BinaryNest_Weapons` or the names above. Stop here if there are any, and copy the first one.
3. In the console, turn on the test tools:

   ```
   dm
   cm
   showhits
   ```

   `dm` turns on the debug menu, `cm` the creative menu and `showhits` the hit details. To spawn zombies, run `se` with no options to list them, or use the debug spawn menu. `giveselfxp 10000000` levels you up, so you can get skill points for perks.

`giveself` options are: item, quality, count, put in inventory, add weapon mods. It adds weapon mods by default, which would change the damage, so **always end with `true false`**.

For each test, note **pass, fail or unsure**, and what happened. Please include any numbers and console errors.

### Testing loot

Test loot by opening lots of **new** containers, because each container creates its loot the first time it's opened. Use a temporary 100% chance for the place and skill checks, then test a lower chance. **Remove all temporary loot and chances before Stage 2.** Only containers created by the world have loot. Ones placed by players are always empty, so Stage 1 puts its test items in trash cans and rolling trash bins. Use the `loot container` command to measure chances over a large sample. It **skips every requirement**, because it doesn't use a player, so use real containers to test the place and skill checks.

## Phase 2 tests

None of these have been tested in game yet. The wasteland is dangerous for a new character, so use god mode (`Q` by default, after `dm`) while exploring.

### A. Unlocks and crafting

```
giveself prototypeSkillMagazine 1 30 true false
giveself resourceTrinitite 1 1000 true false
giveself resourcePrototypeComponents 1 50 true false
giveself resourceForgedSteel 1 300 true false
giveself resourceMechanicalParts 1 100 true false
giveself resourceElectricParts 1 100 true false
giveself resourceSpring 1 50 true false
```

Read magazines one at a time. Check each level before reading more:

| Prototype Engineering | Expected | Result |
| --- | --- | --- |
| 0–9 | Nothing new can be crafted. The skill page shows the four unlocks at 10, 15, 20 and 25 | |
| **10** | The **Prototype Bench** can be crafted at a workbench. At the bench, **Trinitite Alloy** can be crafted without add-ons | |
| **15** | The **Induction Coil** can be crafted at the bench | |
| **20** | The **Precision Lathe**, and **Trinitite Slugs** with the Lathe in the bench | |
| **25** | The **Core Calibrator**, and **Power Cores** with the Calibrator in the bench | |

- [ ] The bench opens with three tool slots, and no fuel slot. Each slot only takes its own add-on.
- [ ] Every add-on can be crafted without Power Cores or the other add-ons.
- [ ] Recipes that need an add-on don't work without it, and work once it's in the bench.
- [ ] Add-ons stay in the bench after saving and reloading. Picking up the bench doesn't delete or duplicate them.
- [ ] Every skill level stays the same after saving and reloading.

### B. High Tech weapon skills

Use a **new world**, so the skills start at 0. Repeat the Phase 1 [rifle book test](#1-rifle-books-do-this-before-the-other-phase-1-tests) for **Blades**, using Knife Guy magazines (`bladesSkillMagazine`):

- [ ] **High Tech Blades** is listed after Blades, starts at **0/40**, and shows the Power Scythe and Laser Sword.
- [ ] At Blades **75**, High Tech Blades is still **0**. The next book unlocks both blades at **Q1**.
- [ ] At High Tech Blades **8**, both can be crafted at **Q2**.
- [ ] Below 40/40, the Knife Guy magazine doesn't look read.
- [ ] High Tech Rifles now also shows **Judgement**, and unlocks it alongside Farsight.

### C. Crafting the weapons

With Prototype Engineering 25, use `adminSkillMagazine` in a test world to max the weapon skills. Put all three add-ons in the bench.

| Weapon | Add-on | Q1 cost | Result |
| --- | --- | --- | --- |
| **Farsight** | Lathe | 13 Rifle Parts, 10 Alloy, 6 Components, 10 Duct Tape | |
| **Judgement** | Lathe | 13 Rifle Parts, 12 Alloy, 4 Components, 1 Power Core, 10 Duct Tape | |
| **Power Scythe** | Coil | 2 Machete Parts, 12 Alloy, 2 Components, 3 Duct Tape | |
| **Laser Sword** | Coil | 2 Machete Parts, 8 Alloy, 4 Components, 1 Power Core, 3 Duct Tape | |

- [ ] Costs go up with each quality. Judgement and the Laser Sword need **2 Power Cores** at Q4–Q6. Q6 also needs a **Legendary Part**.
- [ ] Each weapon repairs with **Trinitite**. Note how much a full repair uses.

### D. Weapons

```
giveself gunRifleT4Judgement 1 1 true false
giveself ammoTrinititeSlug 1 50 true false
giveself meleeWpnBladeT4LaserSword 1 1 true false
```

- [ ] **Judgement** only loads **Trinitite Slugs**, holds **one**, and takes about **4 seconds** to reload. Magazine mods and trigger group mods don't fit.
- [ ] A Q1 Judgement does about **450** body damage with no perks. Damage starts falling after about **40 m**. Each shot only hits one zombie.
- [ ] The **Laser Sword** stops radiated zombies healing. Hit one, and its health shouldn't go back up for about 30 seconds.
- [ ] It sometimes sets zombies on fire, for about 5 seconds. Burn kills give XP.
- [ ] It still doesn't cause bleeding. It wears out about twice as fast as a T3 machete.
- [ ] It makes you easier to spot when sneaking, like the Burning Shaft mod. It doesn't look as if it glows yet.

### E. Loot

Components and magazines need the **wasteland** only. Weapons and Slugs also need **Prototype Engineering 10** and **loot stage 185** or above. Use `gamestage` to see your loot stage, and `giveselfxp` to raise it. Open **unopened** containers.

| Container | Components | Magazines | Weapons | Slugs |
| --- | --- | --- | --- | --- |
| **T5 hardened chest** | 4–6, every time | 2, every time | 5–12% | 10–20% |
| **T4 hardened chest** | 2–4, every time | 1, every time | 5–12% | 10–20% |
| **Military footlocker, shelves, goods** | 35% | 35% | Never | 10–20% |
| **Army truck** | 35% | 35% | Never | Never |

- [ ] None of these appear outside the wasteland.
- [ ] Weapons and Slugs don't appear below Prototype Engineering 10 or loot stage 185.
- [ ] Found weapons are **Q1–Q3** and **empty**.
- [ ] For larger samples, use `loot container hardenedChestT5 1000 220`. It **skips** the place and skill checks, so it only shows chances and quality.

### F. Dedicated server

This is the **most important loot check that's left**. A game hosted from the main menu **doesn't count**, because your own game is the server.

- [ ] Install the same version of the mod on the server and your own game. Start a new world. Neither has any errors.
- [ ] Repeat [test E](#e-loot) for Components, magazines and Slugs, both in and outside the wasteland, and below and above Prototype Engineering 10. Reconnect, then open another unopened container.
- [ ] If possible, test with two players in a party: one below Prototype Engineering 10 and one at 10 or above. The result should depend on who opens the container.
- [ ] The bench works for both players, and add-ons stay in it.
- [ ] Have one player start bleeding with a machete while another uses the Laser Sword. It shouldn't remove the other player's bleeding or make it last longer.

## Phase 3–7 tests

None of these have been tested in game yet. Use `adminSkillMagazine` to max every skill, then `giveself` each item with `1 1 true false`. Use the bear (`se 0 animalBear 1`) for anything you need to time. Compare each weapon with its vanilla T3 version: the steel club, sledgehammer, spear and knuckles, the Stun Baton, compound bow, Desert Vulture, SMG, M60, Tactical AR, auto shotgun, double barrel and rocket launcher.

**The effects that are least certain**, because they use game features in new ways:

| Weapon | Check | Result |
| --- | --- | --- |
| **Gyro Bat** | Attack speed rises with hits in a row, and stamina comes back. A miss resets it | |
| **Seismic Hammer** | A power attack knocks down nearby enemies, not just the target | |
| **Rocket Hammer** | You slow down for about 2 seconds after each power attack | |
| **Rail Lance** | A power attack hits up to 3 zombies in a line | |
| **Stasis Pike** | Hits slow the target. Normal attacks reach further | |
| **Hydraulic Gauntlets** | A power attack stuns. Normal hits on a stunned zombie do more damage | |
| **Reactive Gauntlets** | Taking hits charges it. A charged power attack knocks back nearby zombies, then the charge resets | |
| **Arc Baton** | Once charged, hits shock zombies around the target | |
| **Overload Rod** | Every fifth hit on the same zombie does much more damage. The count resets if you stop for 3 seconds | |
| **Torsion Bow** | Draws more slowly. A full draw hits much harder than a partial one | |
| **Coil Pistol** | It's quieter, so sleeping zombies are less likely to wake. Headshots hit very hard | |
| **Flechette SMG** | Every hit causes bleeding | |
| **Spool Gun** | Damage rises during sustained fire, and resets when you stop. You move more slowly while holding it | |
| **Burst Carbine** | The third shot of each burst does double damage | |
| **Scorcher** | It often sets zombies on fire | |
| **FBI Tactical Shotgun** | Normal shells hold 4 and knock down zombies within 8 m, with damage falling off quickly beyond that. A Trinitite Grenade Shell loads one at a time, arcs, explodes on zombies, the ground and walls, and hurts you if you're within 3 m. Note who gets the kill and XP. Each grenade shell takes about twice as much durability as a normal shell. Magazine mods can't load a second grenade shell | |
| **Hailstorm** | It loads four rockets, fires them one at a time and reloads properly | |
| **Tankbuster** | One rocket does about 2,000 damage in a tiny area | |
| **Stasis Grenade** | It makes a purple dome that slows everything inside for 6 seconds, including you | |
| **Punch Mine** | It does huge damage to the zombie that sets it off, and little to others | |
| **Caustic Charge** | It sticks, then makes a poison cloud for 10 seconds that poisons anything that enters, including you | |
| **Breaching Charge** | It breaks blocks in a small area. Note what it does inside a land claim | |

**For every weapon:**

- [ ] There are no red errors when the world loads, or when you use it.
- [ ] Its drawback is noticeable. Note any weapon that feels better than its vanilla T3 version in every situation.
- [ ] It's in the right skill, unlocks at Q1 with the first book after the vanilla skill is full, and can be crafted at Q2 from level 8.
- [ ] It repairs with Trinitite.

**Skills and books:**

- [ ] All 12 High Tech skills are listed after their vanilla skills, and start at 0/40.
- [ ] **High Tech Batons** starts after Robotics **50**, not 100. The Tech Planet magazine doesn't look read until Robotics 100.
- [ ] **High Tech Explosives** shows the two launchers, and the grenades, mines and charges at levels 4, 12, 20, 28 and 36.
- [ ] Prototype Engineering 20 unlocks both rockets and Trinitite Grenade Shells as well as Slugs.

**Loot:**

- [ ] Hardened chests can have any of the 24 weapons. Ammo, grenades and mines appear in chests and military containers, but not army trucks. Charges are never found.

## Stage 1 results

Stage 1 tested the riskiest parts in single-player, using temporary test items that have now been removed.

| Check | Result |
| --- | --- |
| **Prototype Engineering** | ✅ Starts at 0, and magazines raise it |
| **Wasteland check** | ✅ Test items only appeared in containers opened while standing in the wasteland |
| **Skill check** | ✅ The skill test item didn't appear at level 9, and did at 10. Not tested outside the wasteland at level 10 |
| **Chance with `force_prob`** | ✅ A 20% chance appeared in 3 of 20 containers, not every time |
| **Trinitite** | ✅ Boulders, ore and the green map colour work, with ore under the boulder. After testing, boulders are now **three times as common**, use the **lead boulder** model and give **80** Trinitite |
| **No bleeding** | ✅ Without perks, and with Deep Cuts 3 and Agility Mastery 3. Bleeding stopped about 19 seconds after the last machete hit |
| **Dedicated server** | Not tested yet. It's now [test F](#f-dedicated-server) |

Not tested yet: Deep Cuts 4 and 5, Perception Mastery 3, the Serrated Blade mod, and the Laser Sword's Deep Cuts damage bonus. These can wait for full playtesting.

## Phase 1 tests

Phase 1 tested the prototypes in version 0.0.1. Farsight's cheap test recipe has since been replaced by the real one at the Prototype Bench. To check crafting in these tests now, you also need Prototype Engineering 20, the bench with the Precision Lathe, and the [real materials](#c-crafting-the-weapons). The skill and book checks don't need any of that.

### 1. Rifle books (do this before the other Phase 1 tests)

Run this command:

```
giveself riflesSkillMagazine 1 120 true false
```

Use a new character with no perks and no Nerd outfit, so books don't give bonus levels. Set **Magazine Progress** to its default, so each book gives one level. Don't use the developer magazine yet, because it maxes both skills.

**Start a new world after updating from the first version.** In that version, the skill started at 1. The game saves that level and doesn't reset it when the mod changes.

- [x] The mod loads, and **High Tech Rifles** is listed after Rifles with a working page. *(First test: passed, but the skill started at 1 and Farsight was already unlocked. Fixed with `min_level="0"`.)*
- [x] In a new world, High Tech Rifles starts at **0/40** and Farsight is locked on its page. *(Passed: it was still 0/40 and locked at Rifles 100.)*
- [x] Read books until Rifles reaches 99. High Tech Rifles is still 0, and Farsight is locked. *(Passed: still 0 and locked at 100.)*
- [x] Read one more. Rifles reaches **100**, but High Tech Rifles is **still 0** and Farsight is **still locked**. *(Passed.)*
- [x] **The most important check:** read the next book (in effect, Rifles 101). High Tech Rifles reaches **1** and unlocks Farsight at **Q1**. *(Passed: books still count once Rifles is full, and High Tech Rifles later reached 3/40. But the book showed the open book icon, as if it were already read. The `Unlocks` setting fixes this, as confirmed below.)*
- [x] **Icon fix:** at Rifles 100, with High Tech Rifles below 40, the book **doesn't** show the open book icon. Check the inventory and item info, plus a trader if you can. You can use the same world to test this, because the icon isn't saved. *(Passed.)*
- [ ] Once High Tech Rifles is **40/40**, the book **does** show the open book icon. Use `adminSkillMagazine` in a separate test world to check this quickly.
- [ ] Make sure **Use** in the inventory works after Rifles 100, and that it uses up one book.
- [ ] Hold a book and read it that way. High Tech Rifles goes up by one.
- [x] At High Tech Rifles 7, Farsight is still Q1. At **8**, it can be **Q2**. Spot-check 16 (Q3) if you have enough books. *(Passed.)*
- [x] Save, quit and reload. Both skill levels are still the same. *(Passed.)*
- [ ] In another new world, read one `adminSkillMagazine`. Rifles is 100, High Tech Rifles is 40, and Farsight shows as unlocked at **Q6** on the skill page.

Later, also test:

- A save that's already at Rifles 100 before the mod is added. High Tech Rifles should start at 0, and the next book should unlock Q1.
- Bonus levels. If a player at Rifles 99 gets one, the book should take Rifles to 100 and the bonus should give High Tech Rifles 1.
- A higher Magazine Progress setting, and a dedicated server.

### 2. Farsight

**Result so far:** yes, damage changes with distance using only XML. The exact numbers and the checks below haven't been recorded yet, but they're useful for balancing.

```
giveself gunRifleT4Farsight 1 1 true false
giveself gunRifleT3SniperRifle 1 1 true false
giveself ammo762mmBulletBall 1 200 true false
```

Place blocks to mark 5, 20, 45 and 75 m from the target, with one block for each metre. Compare **Farsight's own hits** at each distance. The game measures from you to the zombie, so stay well away from the 10, 30 and 60 m changes at first. The T3 sniper is only a rough comparison, because it has random bonuses. Farsight doesn't, so its own hits are the ones to rely on.

| Distance | Expected, compared with 20 m | Result |
| --- | --- | --- |
| 5 m | 0.6× | |
| 20 m | 1× | |
| 45 m | 1.5× | |
| 75 m | 2× | |

- [ ] Body shots match the table.
- [ ] Headshots also change with distance. Note the numbers.
- [ ] Check just either side of 10, 30 and 60 m.
- [ ] Shoot a close zombie, then a far one, then the close one again. Each uses its own distance, not the last target's.
- [ ] Note any console errors, and whether the damage shown on the item changes oddly after shooting.

### 3. Power Scythe

**Result so far:** yes, one swing can do useful damage to several enemies. The checks below haven't been recorded yet.

```
giveself meleeWpnBladeT4PowerScythe 1 1 true false
giveself meleeWpnBladeT3Machete 1 1 true false
showswings
```

Spawn at least three of the same zombie close together.

- [ ] A normal swing hits more than one zombie.
- [ ] A power attack hits more than one zombie.
- [ ] Zombies caught by the sweep take about **80%** of the main hit. Without this setting, it's 10%. Compare the same body part on each zombie.
- [ ] One swing doesn't damage the same zombie twice.
- [ ] `showswings` covers the swing without big gaps, and it doesn't feel as if it hits zombies behind you.
- [ ] Limit the frame rate to about 30 FPS and try again. It still hits several zombies reliably.
- [ ] Try it in a corridor, and note what happens when the swing hits a wall. Compare the feel and stamina use with the machete.

### 4. Volley Crossbow

**First test:** it fired three bolts at once and reloaded with **R**, but not always reliably. Clicking when it was empty didn't reload it, and it seemed to fire when right-clicking to aim.

**Cause:** guns also use `BurstRoundCount` for burst fire. After one three-bolt shot, the game thought two shots were left and kept trying to fire them. This stopped an empty click from reloading. Launchers also don't clear the burst when they reload, so it could fire by itself after a reload. That could happen while aiming, but right-clicking didn't cause it. If it fired straight after reloading, the reload would also look as if it had failed.

**Fix:** it uses three bolts only when three are loaded. `buffBNVolleyShot` keeps it that way just long enough to launch them. A simulation of the game code showed the same problems with the old version, and none with the fix in 2,520 runs. **Retest: passed.** The crossbow works well, and the trigger and reload problems are fixed. The unticked checks below haven't been recorded yet.

```
giveself gunBowT4VolleyCrossbow 1 1 true false
giveself ammoCrossbowBoltIron 1 60 true false
```

- [x] One shot fires three bolts. *(Passed with the old version. Check it again with the fix.)*
- [ ] **With the fix, one click still fires all three bolts**, and all three do damage. Iron bolts should do about 45 each before body part and armour effects. If it only fires one, tell us, because the buff isn't working in time.
- [x] **Right-click only aims.** Fire, reload, then aim for at least five seconds without left-clicking. It never fires by itself. Repeat about 10 times, and try aiming during the reload too. *(Passed: the trigger and reload problems are fixed.)*
- [x] **Left-click reloads when empty.** Fire, let go, then click again. It's fine if it starts reloading by itself when you let go. Try quick clicks, and try holding the trigger for a second or two. *(Passed: the trigger and reload problems are fixed.)*
- [x] **R reloads every time.** Press it at different times after firing. Try at least 10 times, and make sure three bolts are loaded and stay loaded. *(Passed: the trigger and reload problems are fixed.)*
- [ ] Click several times **during** a reload. It doesn't fire afterwards unless you click again or are still holding the trigger.
- [ ] Each full reload takes **three bolts** from the inventory. Note the reload time and whether it feels right.
- [ ] At about 5, 10 and 20 m, note how many bolts usually hit. Try it both aimed and from the hip.
- [ ] Note what the loaded bolts look like before and after firing and reloading.
- [ ] Switch weapons, change ammo type, and cancel a reload part way through. Check that it doesn't fire by itself, lose bolts or give free ones.
- [ ] Later, check it in multiplayer and on a dedicated server. Other players should see all three bolts.

**Too few bolts:** it should now fire **one bolt at a time**. Drop the extra bolts, then test with **exactly one** and **exactly two** left. The loaded count should never go below zero:

| Bolts loaded | Expected | Result |
| --- | --- | --- |
| 1 | One click fires one bolt, leaving 0 | |
| 2 | Each click fires one bolt: 2 → 1 → 0. Note if one click fires both | |

- [ ] After each, pick up 10 bolts and reload. It takes **exactly three**. **Any free bolts are an exploit**, so note exactly how it happened.

### 5. Siren Grenade

**First test:** it exploded but didn't lure zombies. That test **doesn't count**, because the player didn't know the zombies couldn't have noticed them first. `se` spawns zombies nearby, so they can notice you straight away. **Retest: passed.** It lures zombies that aren't chasing the player. Use the steps below for the remaining checks.

```
giveself thrownGrenadeT4Siren 1 10 true false
giveself resourceRockSmall 1 20 true false
```

**Make zombies ignore you first:**

1. Turn on debug mode with `dm`, then close the console and any menus.
2. Press **Shift + numpad \*** once. This is the default key, and pressing it again turns it off. **Make sure you hold Shift:** without it, the key freezes zombie AI, and nothing can be lured. It only works in a world you're hosting, such as single-player.
3. **Check that it works before testing the grenade.** Spawn one zombie and walk in front of it. If it chases you, press Shift + numpad \* again, use `killall` in this test world and spawn another. If it doesn't move at all, you may have frozen the AI. Press numpad \* without Shift to unfreeze it.
4. Once that zombie ignores you, use `killall` and spawn new ones for the test. Any zombie that has already chased you could still have you as its target. Don't hit the new zombies, as that can make them target you.

**Compare it with a rock:**

1. In daylight, spawn one zombie on open, flat ground with `se 0 zombieBoe 1`. Make sure nothing blocks its path.
2. Throw a **rock** so it lands about 5 m from the zombie, and not between you. Wait a few seconds. Repeat this a few times with a new zombie each time.
3. Do the same with the **Siren Grenade**.

| Rock | Siren Grenade | What it means |
| --- | --- | --- |
| Lured | Lured | It works. Test longer distances next |
| Lured | Not lured | There's a problem with the grenade |
| Not lured | Not lured | There's a problem with the test or the game's lure, so we can't tell whether the grenade works |
| Not lured | Lured | The result isn't consistent, so repeat the test |

When you've finished, press Shift + numpad \* again so zombies can notice you. Use that for the tests where they're already chasing you. In the table below, use the ignore setting only for zombies that haven't noticed you.

Prime and throw it like a vanilla grenade. Check each group separately. The lure starts when the grenade lands, and the code tries to attract zombies about once a second. The fuse is set to 10 seconds, so note the time between priming it and the explosion. This also shows whether fuses can last longer than six seconds.

| Zombies | Expected | Result |
| --- | --- | --- |
| Awake, haven't noticed you, about 5 m from the grenade | Lured | |
| Awake, haven't noticed you, about 15 m from the grenade | Lured, but may not arrive in time | |
| Already chasing you | **Not lured** | |
| Asleep (POI sleepers) | **Not lured by the distraction**, but noise may wake them | |
| Blood moon | **Probably not lured**, if they already have a target | |

- [ ] It explodes about 10 seconds after priming, even if you throw it late.
- [ ] Zombies it lures are still nearby when it explodes.
- [ ] Note how far zombies walk before the explosion, in daytime and at night.

### 6. Arc Mine

**Result so far:** yes, the blast shocks a group. It did a little too much damage, so blast damage is now **40** instead of 60. The shock also does about 5 damage a second for about four seconds, so the total is about **60** instead of 80, before any bonuses. Check whether that feels right. The checks below haven't been recorded yet.

```
giveself mineT4Arc 1 10 true false
giveself mineAirFilter 1 5 true false
```

- [ ] You can place the mine. Zombies set it off, and the console stays clear of errors.
- [ ] Every zombie within about 5 m shows the shock effect and slows down for about four seconds. Note any that don't.
- [ ] A normal Air Filter Mine doesn't cause the shock, so the effect is from our `Buff` setting.
- [ ] Test normal, Radiated, Charged and Infernal zombies. Charged zombies should recover sooner, because vanilla shortens their shock.
- [ ] It does very little damage to blocks nearby.
- [ ] Walk onto one. Note whether it shocks and slows **you**, and whether that feels fair.
- [ ] Place two a few metres apart and set one off. Note whether the other explodes, breaks or stays.

## Acceptance checklist

v0.1 is done when everything here passes.

**World and materials**

- [ ] New worlds have Trinitite rocks and ore in the wasteland's Radiated Mushrooms areas, and nowhere else. Test generated maps and Navezgane.
- [ ] Rocks and ore only give the intended drops. Yields work with mining tools and perks.
- [ ] Vanilla ore and decorations still appear as normal.
- [ ] Check an existing save's explored and unexplored areas, then add the result to the README.
- [ ] Raw materials don't come from traders, quest rewards, zombies or other biomes.

**Prototype Engineering and the bench**

- [ ] The skill starts at 0/25. One magazine normally gives one level, and bonus levels work like vanilla.
- [ ] Nothing unlocks at level 9. The bench and Alloy unlock at 10, the Coil at 15, the Lathe and Slugs at 20, and the Calibrator and Power Cores at 25.
- [ ] Earlier unlocks stay available at every level up to 25. With a temporary maximum of 35, they also work after level 25.
- [ ] Players can craft the bench at a vanilla workbench, and all add-ons without Power Cores or each other.
- [ ] The bench doesn't need fuel. All three slots only accept the correct add-ons, and they're still there after saving and reloading.
- [ ] Picking up or destroying the bench doesn't delete or duplicate add-ons or crafted items. Check it during crafting too.
- [ ] Recipes don't work if their add-on is missing. Weapons that use Power Cores don't need two add-ons in the bench.
- [ ] The bench works with a mouse, with a controller and in multiplayer.

**Skills and recipes**

- [ ] High Tech Rifles still passes its Phase 1 checks and unlocks both rifles at level 1.
- [ ] High Tech Blades stays at 0 when Blades reaches 75. The next book unlocks both blades at Q1.
- [ ] Test Q1–Q6 for both skills, plus bonus levels, saving and reloading, and saves that are already past the start level.
- [ ] Both books look unread until High Tech level 40, then look read. Players can read them from the inventory and in their hand.
- [ ] Both book-finding bonuses start and stop at the right levels, and don't change the vanilla bonuses.
- [ ] The skill menu shows the new skills clearly, and the developer magazine maxes all three.
- [ ] All four weapons show the correct costs for Q1–Q6, including the second Power Core from Q4 and Legendary Part at Q6.
- [ ] Repairs only use Trinitite, and use a sensible amount.

**Weapons**

- [ ] All remaining Phase 1 checks for Farsight and the Power Scythe pass.
- [ ] Judgement only uses Slugs, only ever loads one, takes about 4 seconds to reload and only hits one enemy. Test this with every allowed mod and perk.
- [ ] Judgement's damage starts falling after about 40 m. Armour piercing helps without making it the best choice against every enemy.
- [ ] The Laser Sword stops regeneration on radiated zombies. Burn kills give XP, and its glow makes stealth harder.
- [ ] The Laser Sword doesn't start or extend bleeding with normal attacks, power attacks, perks, books or mods. It doesn't remove bleeding caused by another player.
- [ ] Other blades still cause bleeding, and the Laser Sword still gets its other Blades perk bonuses.
- [ ] Compare all four weapons with T3 weapons of the same quality, both in and out of their niche. Test with and without perks, mods and special ammo.

**Loot**

- [ ] Components and magazines only appear in the planned containers. They don't need Prototype Engineering or loot stage 185.
- [ ] At Prototype Engineering 9, weapons and Slugs don't drop. They can at 10 if the other checks pass, even though Slugs can't be crafted until 20.
- [ ] At loot stage 184, weapons and Slugs don't drop. They can at 185 if the other checks pass.
- [ ] Weapons only appear in T4 and T5 hardened chests. They're Q1–Q3, empty and never bundled with Slugs.
- [ ] Slugs use a separate roll, and don't appear in army trucks.
- [ ] Chances are close to the planned numbers over a large test. Record the sample size, perks, outfit and loot settings.
- [ ] Vanilla loot drops at its normal rate, and full containers don't often stop our items appearing.
- [ ] On both sides of a biome border, loot uses the biome where the player is standing.
- [ ] In a party, test players with different Prototype Engineering levels. Note whose level is used each time.
- [ ] All loot checks work on a dedicated server, including after players reconnect.
- [ ] High Tech items and Prototype Engineering magazines don't appear in trader stock, quest rewards or infested caches.

**Models and icons**

Found in the first model playtest, fixed and waiting for a retest:

- [ ] **Prototype Bench:** the oscilloscope screen had a black wedge across it. The screen should be plain green, set slightly into the case.
- [ ] **Missing faces:** 21 models had faces missing or covering holes, most of all the Torsion Bow, both gauntlets and the Skullbreaker. Nothing should have gaps you can see through.
- [ ] **Wrong colours:** the weapons, grenades and charges were still tinted like the old placeholders. Each one should match its icon.
- [ ] **Laser Sword:** the hand held the guard, the sword was too tall in first person, and the blade was solid orange. The hand should be on the leather grip, and the blade should be pale with an orange edge.
- [ ] **Power Scythe:** the hand held the foot of the pole, and the scythe was a little tall. The hand should be on the cloth grip above the lower handle, and the bottom of the pole should not clip the body or the ground.
- [ ] **Gyro Bat:** it was too short. It should be about 20% longer, with all the extra length above the gyro.
- [ ] **Arc Baton, Overload Rod and Skullbreaker:** the hand was at the top of the grip. It should be in the middle.
- [ ] **Hydraulic and Reactive Gauntlets:** they were on back to front, blocked the view in first person, and the left hand wore vanilla steel knuckles. There should be one on each hand, covering the fist, with the forearm coming out of the cuff. Check both views, punches, power attacks, switching weapon and switching between first and third person. The left one should disappear when another weapon is held.
- [ ] **Gauntlet size:** made slimmer, because they filled too much of the screen in first person. Check the player's gloves don't poke through much with different armor on.
- [ ] **Left gauntlet and camera view:** it vanished when switching to third person, and floated when switching back. Switch both ways with armor on and with none, as a male and a female character. There should always be exactly one on the left hand.
- [ ] **Arc Baton:** 11 cm shorter, with a small dark red power button instead of a glowing red block. In first person the ceramic stack should be in view. Check it still looks right in third person.
- [ ] **Flechette SMG and Burst Carbine sights:** the glass was solid blue and the sights were too low to aim through. Both should now be see-through with a small red dot on the crosshair. Check at night that the glass doesn't glow.
- [ ] **Flechette SMG top:** it was plain. It should have spare flechettes beside the rail, three indicator lamps behind the sight, copper fins ahead of it, and a steel cover and orange band at the back.
- [ ] **Scorcher:** the hands held the receiver and the bare barrel. The right hand should be on the grip and the left on the new wooden forend, with the fuel tank ahead of it.
- [ ] **Grips on the other guns:** the Flechette SMG, Burst Carbine, Spool Gun, Judgement, Farsight and Volley Crossbow were moved so the right hand holds the grip. Check both views and reloading.
- [ ] **Aiming view:** the gun itself blocked the view when aiming these four. Aim with each one, and check the sight is on the crosshair and the shots land there.
  - **Spool Gun and Judgement:** the carry handle is folded to the side, and there's a rear ring and a front post.
  - **Farsight:** the scope is hollow, with a red dot. It doesn't magnify, like the T3 sniper rifle without a scope mod.
  - **Farsight flicker:** the inside of the scope flickered behind the eyepiece, where two walls overlapped. Hold it without aiming, move about, and check the inside of the scope stays steady.
  - **FBI Tactical Shotgun:** the receiver and rail are lower, with a new ghost ring and front post.
- [ ] **Flickering surfaces:** a scan found overlapping surfaces on nine more models, now separated. Turn slowly and check these stay steady: Power Scythe blade spine, Tankbuster tube ends, FBI Tactical Shotgun lower muzzle, Scorcher and Flechette SMG bolts, Volley Crossbow riser, Spool Gun front clamp, Judgement muzzle and tape, Prototype Bench solder spool.
- [ ] **FBI Tactical Shotgun grip:** it's now behind the receiver, in the right hand.
- [ ] **Hailstorm and Tankbuster:** rebuilt to match how the vanilla rocket launcher is held. One hand is on the trigger grip, the other on the ribbed wrap, and the sight is up on the left. Check both views, aiming and reloading, and that rockets leave from the front.

**Weapon changes from playtesting (12 December 2026)**

The C# was checked in a headless copy of the game: both guns load it, the Spool Gun fires after its spin-up (1 second then, 1.5 now), the grenade arcs and kills, and the Stasis dome slows zombies right out to its edge, including one that arrives late. It couldn't check how things look, sound or feel, or grenades hitting the ground. Turn EAC off first.

- [ ] **Hailstorm:** one rocket a second, with the contact grenade's explosion effect. The rocket's was too big and the timed charge's was too small.
- [ ] **Spool Gun spin-up:** hold fire. The bar fills over 1.5 seconds with a wind-up sound, then it shoots. Let go early, switch weapon, or reload part way, and the bar disappears. Tap again soon after firing, and there's no wait.
- [ ] **Spool Gun accuracy:** hip fire spreads noticeably wider. Aiming is as accurate as before.
- [ ] **FBI Tactical Shotgun:** the grenade shell flies in an arc with a short trail, and explodes on the ground, walls and zombies. A direct hit does about 700, so it takes off half to three quarters of a normal irradiated zombie's health. There's no power bar. Normal shells and slugs still work, and so does switching between them.
- [ ] **Stasis Grenade:** the dome appears on impact, can be seen from inside and outside, by day and at night, and lasts 6 seconds. Lightning crackles inside it, between the dome and the ground, without hurting anyone. Zombies that walk in late are slowed too. The hum stops with the dome.
- [ ] **Caustic Charge:** it's held in one hand and thrown like a grenade, and still sticks. There's no beep, red lamp or fiery blast, only a rolling yellow-green cloud for 10 seconds that thins out at the end. Check it by day, at night and from inside, where you should still be able to see. Check the game stays smooth with a few clouds at once.
- [ ] **Punch Mine:** it goes off as soon as a zombie steps on it. A group crossing it can't hold it off.
- [ ] **Mines in the hand:** hold the Punch Mine and Arc Mine. Each shows in the right hand, held by its rim, in first and third person. Place one, place the last one in a stack, switch to another item and switch view: there's never a leftover or missing mine.
- [ ] **Spool Gun and Judgement tops:** both looked plain in first person. The Spool Gun has a feed cover, a tilted gauge with lamps, copper windings and wiring. The Judgement has a gauge and two green core windows on its rear slope, enamel armor, copper fins and a rack of four spare slugs on the left. Check the sights are still clear when aiming, that the green isn't too bright at night, and that the left hand doesn't go through the slugs when reloading.
- [ ] **Multiplayer:** other players see the grenade, the dome and the cloud.

- [ ] Every item and block shows its custom model in the world, in first and third person, and when dropped. Nothing still uses a tinted vanilla model, except the Trinitite ore.
- [ ] Weapons line up with the vanilla animations for attacking, reloading, aiming and inspecting, with no floating or clipping hands.
- [ ] Muzzle flashes and shots come from each gun's barrel, and from the FBI Tactical Shotgun's top barrel for both kinds of shell. Arrows and bolts leave the bows, and rockets leave the launchers, from the front.
- [ ] Scopes, lights and other weapon mods still fit and work on the custom guns. The models have attachment points but no mod models of their own.
- [ ] Melee weapons strike with their head, blade or tip facing forward. The sledgehammers are held part way up the shaft, like the vanilla one.
- [ ] Grenades and charges show in the hand, fly and land correctly. The Breaching Charge lights its armed lamp.
- [ ] The Trinitite boulder fits its block without hiding neighbouring blocks, and the mines sit flat on the ground.
- [ ] Glowing parts, such as Power Cores and the Laser Sword's blade, glow without looking blown out.
- [ ] The bench shows each add-on when it's in its slot, and hides it when it's removed.
- [ ] Every item has its custom icon in the inventory, crafting list and item info, with no tint left over. The Prototype Engineering magazine has its own cover.
- [ ] On a dedicated server, clients with the mod installed see the models. Note what happens to a client without it.

**Full playthrough**

- [ ] Starting in a new world, go from finding Trinitite and magazines to crafting each weapon without using spawned items.
- [ ] Unlock the bench, then find a weapon and Slugs through normal loot.
- [ ] Record how long each step takes, and adjust materials, costs and magazine chances if needed. You can use faster leveling and testing commands first, but also do a normal playthrough.
- [ ] There are no console errors in single-player or multiplayer, or on a dedicated server.
- [ ] Test removing the mod from a copy of a save before saying whether it's safe.

## After testing

Add the results here, in the [spec](spec.md) and in its [technical findings](spec.md#technical-findings). Tick off finished tasks in the [roadmap](../roadmap.md). If something doesn't work, change its design before building more on it. Stage 6 of the spec covers balance, random stats and mod restrictions once the path works.
