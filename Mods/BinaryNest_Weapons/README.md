# High Tech Weapons (BinaryNest_Weapons)

**The full High Tech weapon set, for testing only.** This builds Phases 2–7 of the [High Tech Weapons design](../../docs/ideas/high-tech-weapons.md): find materials in the wasteland, unlock and build the Prototype Bench, then craft or find 24 weapons, plus grenades, mines and charges. The [Phase 2 spec](../../docs/roadmap/high-tech-weapons-roadmap.md) has the plan and starting values. Nothing is balanced yet, and everything uses vanilla models and icons, mostly tinted.

**Version:** 0.2.0 (Phases 2–7, not yet tested in game)
**Requires:** nothing
**Built against:** V3.4.0 (b10)
**Code:** XML only, so it doesn't need EAC turned off

Use a **new test world**, not a save you want to keep:

- Trinitite only appears in newly generated areas.
- Worlds made with version 0.0.2 have temporary test items in trash cans and rolling trash bins. Those items no longer exist, so the game may show errors or empty slots for them.
- We haven't tested removing the mod from a save yet. The save will still contain the new skills, items and blocks.

Nothing is in traders or quests.

## What's in it

### The path to High Tech weapons

| Part | Internal names | What it does |
| --- | --- | --- |
| **Trinitite** | `resourceTrinitite`, `oreTrinititeBoulder`, `terrOreTrinitite` | Mined from boulders and ore in one type of wasteland area. Also repairs every High Tech weapon |
| **Prototype Components** | `resourcePrototypeComponents` | Found in wasteland military containers, army trucks and T4/T5 hardened chests |
| **Trinitite Alloy** and **Power Cores** | `resourceTrinititeAlloy`, `resourcePowerCore` | Crafted at the Prototype Bench |
| **Prototype Bench** | `prototypeBench` | A new workstation without fuel. Crafted at a workbench |
| **Add-ons** | `toolInductionCoil`, `toolPrecisionLathe`, `toolCoreCalibrator` | The Coil makes melee weapons. The Lathe makes guns, bows, launchers, ammo and explosives. The Calibrator makes Power Cores |
| **Prototype Engineering** | `craftingPrototype`, `prototypeSkillMagazine` | Unlocks the bench (10), Coil (15), Lathe, Slugs and rockets (20), and Calibrator and Power Cores (25). Magazines are only in wasteland loot |
| **12 High Tech weapon skills** | `craftingHighTech...` | Each uses its vanilla skill's books, and starts once the vanilla skill is full: 75 for melee weapons and bows, 100 for guns and explosives, and Robotics 50 for batons. Q1–Q6 unlock at 1, 8, 16, 24, 32 and 40 |
| **High Tech loot** | `groupBNHighTechWeapons`, `groupBNHighTechAmmo`, `groupBNHighTechExplosives` | Weapons, special ammo, grenades and mines in tough wasteland loot, once you have Prototype Engineering 10 and loot stage 185 |

### Weapons

⚡ = uses a Power Core, so it needs Prototype Engineering 25. Melee weapons need the Induction Coil, and everything else needs the Precision Lathe.

| Type | Weapon | Internal name | Best at | Drawback |
| --- | --- | --- | --- | --- |
| Club | **Skullbreaker** | `meleeWpnClubT4Skullbreaker` | +150% headshot damage | Weak body hits |
| Club | **Gyro Bat** ⚡ | `meleeWpnClubT4GyroBat` | Hits in a row add attack speed and restore stamina | Low damage. A miss resets it |
| Sledgehammer | **Seismic Hammer** | `meleeWpnSledgeT4SeismicHammer` | Power attack knocks down and Cracks enemies within 3 m | Low single-target damage, high stamina cost |
| Sledgehammer | **Rocket Hammer** ⚡ | `meleeWpnSledgeT4RocketHammer` | Huge power attack that ignores some armour and Cracks the target | Slows you after each power attack |
| Spear | **Rail Lance** ⚡ | `meleeWpnSpearT4RailLance` | Power attack pierces up to 3 enemies | Narrow, high stamina cost |
| Spear | **Stasis Pike** | `meleeWpnSpearT4StasisPike` | More reach, and hits slow and Anchor the target | Low damage, one target at a time |
| Knuckles | **Hydraulic Gauntlets** | `meleeWpnKnucklesT4HydraulicGauntlets` | Power attack stuns, and hits do 60% more to stunned enemies | Weak before the stun |
| Knuckles | **Reactive Gauntlets** ⚡ | `meleeWpnKnucklesT4ReactiveGauntlets` | Damage you take charges a knockback power attack | Weak without charge |
| Baton | **Arc Baton** | `meleeWpnBatonT4ArcBaton` | Charged hits shock and Disrupt enemies within 3 m | Lower damage, needs charging |
| Baton | **Overload Rod** ⚡ | `meleeWpnBatonT4OverloadRod` | Every fifth hit on one enemy does four times the damage | Poor against groups |
| Blade | **Power Scythe** | `meleeWpnBladeT4PowerScythe` | Wide swings hit several enemies | Slow, high stamina cost |
| Blade | **Laser Sword** ⚡ | `meleeWpnBladeT4LaserSword` | Stops radiated enemies healing, can burn them, ignores some armour | No bleeding, wears out fast, easier to spot |
| Bow | **Torsion Bow** | `gunBowT4TorsionBow` | A full draw hits very hard and ignores 40% of armour | Twice as long to draw |
| Crossbow | **Volley Crossbow** | `gunBowT4VolleyCrossbow` | Fires three bolts in a spread | Uses three bolts, poor at range |
| Pistol | **Coil Pistol** ⚡ | `gunHandgunT4CoilPistol` | 70% quieter, +150% headshot damage | Slow, 6 rounds, weak body shots |
| SMG | **Flechette SMG** | `gunHandgunT4FlechetteSMG` | Every hit adds bleeding | Low damage upfront, uses lots of ammo |
| Machine gun | **Spool Gun** ⚡ | `gunMGT4SpoolGun` | Up to 60% more damage during sustained fire | Weak start, slows you, long reload |
| Machine gun | **Burst Carbine** | `gunMGT4BurstCarbine` | Accurate while moving, and the third shot of each burst does double damage | 24 rounds, lower sustained damage |
| Rifle | **Judgement** ⚡ | `gunRifleT4Judgement` | One shot of about 450 damage | One round, 4-second reload, Trinitite Slugs only |
| Rifle | **Farsight** | `gunRifleT4Farsight` | Damage rises with distance | Weak up close |
| Shotgun | **Scorcher** | `gunShotgunT4Scorcher` | Sets enemies on fire and stops radiated healing | Low impact damage |
| Shotgun | **Concussion Cannon** ⚡ | `gunShotgunT4ConcussionCannon` | Two blasts that knock down enemies within 8 m | Short range, slow reload |
| Launcher | **Hailstorm** ⚡ | `gunExplosivesT4Hailstorm` | Holds four small rockets for groups | Weak single hits, uses lots of ammo |
| Launcher | **Tankbuster** ⚡ | `gunExplosivesT4Tankbuster` | One rocket of about 2,000 damage | Tiny blast, poor against groups |

Each launcher only fires its own rocket: `ammoRocketT4Hailstorm` or `ammoRocketT4Tankbuster`. Judgement only fires `ammoTrinititeSlug`.

### Grenades, mines and charges

High Tech Explosives unlocks these between its launcher quality levels. They're made in batches without Power Cores. Charges are craft-only.

| Level | Explosive | Internal name | What it does |
| --- | --- | --- | --- |
| 4 | **Nova Grenade** | `thrownGrenadeT4Nova` | About 700 damage in 6 m, twice a Contact Grenade's |
| 4 | **Punch Mine** | `mineT4Punch` | About 2,000 damage in 1.5 m |
| 12 | **Stasis Grenade** | `thrownGrenadeT4Stasis` | Slows everything in 6 m by 70% for 6 seconds, and Anchors enemies |
| 12 | **Arc Mine** | `mineT4Arc` | Shocks, slows and Disrupts everything in 5 m |
| 20 | **Siren Grenade** | `thrownGrenadeT4Siren` | Lures zombies that haven't noticed you, then explodes |
| 28 | **Caustic Charge** | `thrownChargeT4Caustic` | Poisons everything in 4 m for 10 seconds, and stops radiated healing |
| 36 | **Breaching Charge** | `thrownChargeT4Breaching` | 1,500 block damage in 1.5 m |

**Crack, Disrupt and Anchor** don't do anything on their own yet. They're for the special zombies in [New Zombie Types](../../docs/ideas/new-zombies.md), which will check for them by name.

## Files

| File | What it does |
| --- | --- |
| `Config/items.xml` | Materials, add-ons, magazine, ammo, all the weapons and explosives, plus the book and developer magazine patches. The Phase 3–7 weapons copy their vanilla base weapon's effects, with our changes marked "High Tech:" |
| `Config/blocks.xml` | The Prototype Bench, the Trinitite boulder and ore, and both mines |
| `Config/biomes.xml` | Trinitite in the wasteland |
| `Config/recipes.xml` | Every recipe |
| `Config/progression.xml` | Prototype Engineering, the 12 High Tech weapon skills, the book-finding bonuses, and the fix that stops `bnNoBleed` weapons causing bleeding |
| `Config/loot.xml` | Components, magazines, weapons, ammo, grenades and mines in wasteland loot |
| `Config/buffs.xml` | The Volley Crossbow's timing buff, Crack, Disrupt and Anchor, and the weapon and explosive effects |
| `Config/XUi_InGame/` | The Prototype Bench's window and tool slots |
| `Config/Localization.csv` | Names and descriptions |

## Setup

1. Close the game, then run the [deploy script](../../README.md#deploying-mods-for-testing) from the repo root:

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
| **Concussion Cannon** | It knocks down zombies within 8 m. Damage falls off quickly beyond that | |
| **Hailstorm** | It loads four rockets, fires them one at a time and reloads properly | |
| **Tankbuster** | One rocket does about 2,000 damage in a tiny area | |
| **Stasis Grenade** | It slows everything nearby, including you if you're close | |
| **Punch Mine** | It does huge damage to the zombie that sets it off, and little to others | |
| **Caustic Charge** | It sticks, then poisons everything in the blast for 10 seconds | |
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
- [ ] Prototype Engineering 20 unlocks both rockets as well as Slugs.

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

## What we know from the game code

These come from V3.4.0's code. They **haven't been tested in game unless they say so**:

- **`Extends` doesn't copy `effect_group` or `stats`.** It copies properties, including sections such as `Action0` and `Explosion`, and we can override single values inside them. Every weapon needs its full set of effects.
- **Farsight:** guns set the target before they work out damage. `TargetRange` has no distance limit. **Confirmed in game:** damage changes with distance. The bonus is `perc_add`, so it adds to quality and perk bonuses instead of multiplying them. A player with lots of bonuses sees a smaller relative change, which matters for balance.
- **Power Scythe:** `GrazeDamagePercentage` sets how much damage the other zombies in a sweep take. The default is 10%, and no vanilla weapon changes it. **Confirmed in game:** one swing can do useful damage to several enemies.
- **Volley Crossbow:** launchers use `BurstRoundCount` for the bolts per shot, the bolts taken from the loaded count **and** the burst. They take the bolts before launching them, and don't clear the burst when they reload. A fixed value of 3 leaves a burst running. Aiming (`ItemActionZoom`) doesn't fire the weapon. **Confirmed in game:** the fix works.
- **Siren Grenade:** `EAIApproachDistraction` won't start if a zombie already has a target, and distractions skip sleeping zombies. Luring zombies that are already chasing a player needs C# or a different design. `NotifyNoise` ignores thrown items with `ThrowableDecoy`, so making this grenade noisier won't help. The code doesn't limit `FuseTime` to six seconds. **Confirmed in game:** it lures zombies that aren't chasing the player.
- **Arc Mine:** mines and item explosions read `Buff` with the same code. **Confirmed in game:** the blast shocks a group. The blast code applies the effect to anything it hits that's still alive, including players.
- **Rifle books:** menus show a book as already read once the skill in its `Unlocks` setting is full. Outside `ItemClass`'s own setup code, only menus use this setting, so pointing it at High Tech Rifles only changes the display. The Robotics book needs to keep its vanilla setting, because High Tech Batons can fill up before Robotics. **Confirmed in game:** books still count once Rifles is full.

## After testing

Add the results here, in the [Phase 2 spec](../../docs/roadmap/high-tech-weapons-roadmap.md) and in the [High Tech Weapons technical checks](../../docs/ideas/high-tech-weapons.md#prototypes-and-technical-checks). If something doesn't work, change its design before building more on it. Stage 6 of the spec covers balance, random stats and mod restrictions once the path works.
