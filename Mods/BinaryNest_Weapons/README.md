# High Tech Weapons (BinaryNest_Weapons)

**The full High Tech weapon set, for testing only.** This is v0.1 on the [roadmap](../../docs/mods/high-tech-weapons/roadmap.md), and builds Phases 2–7 of the [High Tech Weapons idea](../../docs/mods/high-tech-weapons/idea.md): find materials in the wasteland, unlock and build the Prototype Bench, then craft or find 24 weapons, plus grenades, mines and charges. The [v0.1 spec](../../docs/mods/high-tech-weapons/v0.1/spec.md) has the plan and starting values. Nothing is balanced yet. All 24 weapons, the Prototype Bench, Prototype Engineering Magazine, Trinitite, ore blocks, Siren Grenade, Stasis Grenade, Arc Mine and Caustic Charge have custom inventory icons. The other items still use tinted vanilla icons.

**Version:** 0.1.0 (Phases 2–7, not yet tested in game)
**Requires:** nothing
**Built against:** V3.4.0 (b10)
**Code:** includes a C# DLL, so EAC must be turned off. With EAC on, the game skips the whole mod. The source is in `src/BinaryNest.Weapons`
**Multiplayer:** the models are in an asset bundle, so every client needs the mod installed, not just the server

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
| **Prototype Engineering** | `craftingPrototype`, `prototypeSkillMagazine` | Unlocks the bench (10), Coil (15), Lathe, Slugs, Grenade Shells and rockets (20), and Calibrator and Power Cores (25). Magazines are only in wasteland loot |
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
| Machine gun | **Spool Gun** ⚡ | `gunMGT4SpoolGun` | Up to 60% more damage during sustained fire | Takes a second to spin up, inaccurate from the hip, slows you, long reload |
| Machine gun | **Burst Carbine** | `gunMGT4BurstCarbine` | Accurate while moving, and the third shot of each burst does double damage | 24 rounds, lower sustained damage |
| Rifle | **Judgement** ⚡ | `gunRifleT4Judgement` | One shot of about 450 damage | One round, 4-second reload, Trinitite Slugs only |
| Rifle | **Farsight** | `gunRifleT4Farsight` | Damage rises with distance | Weak up close |
| Shotgun | **Scorcher** | `gunShotgunT4Scorcher` | Sets enemies on fire and stops radiated healing | Low impact damage |
| Shotgun | **FBI Tactical Shotgun** ⚡ | `gunShotgunT4FBITacticalShotgun` | A pump-action shotgun: 4 shells that knock down enemies within 8 m, plus Trinitite Grenade Shells that arc through the air and explode on whatever they hit | Short range, slow reload. Grenade shells load one at a time, wear it out twice as fast, and don't explode when they miss |
| Launcher | **Hailstorm** ⚡ | `gunExplosivesT4Hailstorm` | Holds four small rockets for groups | Weak single hits, uses lots of ammo |
| Launcher | **Tankbuster** ⚡ | `gunExplosivesT4Tankbuster` | One rocket of about 2,000 damage | Tiny blast, poor against groups |

Each launcher only fires its own rocket: `ammoRocketT4Hailstorm` or `ammoRocketT4Tankbuster`. Judgement only fires `ammoTrinititeSlug`. The FBI Tactical Shotgun also loads `ammoTrinititeGrenadeShell`.

### Grenades, mines and charges

High Tech Explosives unlocks these between its launcher quality levels. They're made in batches without Power Cores. Charges are craft-only.

| Level | Explosive | Internal name | What it does |
| --- | --- | --- | --- |
| 4 | **Nova Grenade** | `thrownGrenadeT4Nova` | About 700 damage in 6 m, twice a Contact Grenade's |
| 4 | **Punch Mine** | `mineT4Punch` | About 2,000 damage in 2 m, as soon as it's stepped on |
| 12 | **Stasis Grenade** | `thrownGrenadeT4Stasis` | A 6 m dome for 6 seconds. Slows everything inside by 70%, and Anchors enemies |
| 12 | **Arc Mine** | `mineT4Arc` | Shocks, slows and Disrupts everything in 5 m |
| 20 | **Siren Grenade** | `thrownGrenadeT4Siren` | Lures zombies that haven't noticed you, then explodes |
| 28 | **Caustic Charge** | `thrownChargeT4Caustic` | Fills 4 m with gas for 10 seconds. Anything that enters is poisoned for 10 seconds, and stops radiated healing |
| 36 | **Breaching Charge** | `thrownChargeT4Breaching` | 1,500 block damage in 1.5 m |

**Crack, Disrupt and Anchor** don't do anything on their own yet. They're for the special zombies in [New Zombie Types](../../docs/mods/new-zombies/idea.md), which will check for them by name.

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
| `Resources/binarynesthightech.unity3d` | The custom models: weapons, explosives, ammo, materials, add-ons, mines, the Trinitite boulder and the Prototype Bench, which shows each add-on in its slot. Built by `HighTechBundleBuilder.cs` in the Unity project |
| `BinaryNest.Weapons.dll` | The C# code: the Spool Gun's spin-up, the FBI Tactical Shotgun's grenades, and the Stasis dome and Caustic cloud |
| `UIAtlases/ItemIconAtlas/` | Custom 160×160 PNG inventory icons |

## Testing

Setup, every test and the results so far are in the [v0.1 testing doc](../../docs/mods/high-tech-weapons/v0.1/testing.md).
