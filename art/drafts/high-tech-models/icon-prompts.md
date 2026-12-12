# High Tech icon prompts (Krea 2)

These prompts make the inventory icons for the 24 High Tech weapons, and for the ammo, parts, bench add-ons and explosives that ChatGPT didn't make, in ComfyUI with **Krea 2**. ChatGPT won't generate weapon images, so use these instead. Each prompt describes the weapon as it looks in its model render in [previews](previews/): its colours, parts and stencilled labels. That way the icon matches the model the player holds.

The finished icons should sit with the ones already in `Mods/BinaryNest_Weapons/UIAtlases/ItemIconAtlas/`, such as the Stasis grenade, Caustic charge and Arc mine. They have the same worn cream and steel finish, coloured glow glass and small stencilled labels.

## Settings

| Setting | Value |
| --- | --- |
| Model | Krea 2 Turbo (`krea2_turbo_fp8_scaled.safetensors`) |
| Steps / CFG | 8 / 1.0 |
| Sampler / scheduler | euler / simple |
| Size | 1024 × 1024 (1:1). Turbo works from 1024 to 2048 px per side |
| Prompt enhancer | **Off.** It rewrites the prompt and loses the details that match the render |
| Negative prompt | None. The "no ..." lines are already in each prompt |
| Seeds | 4–8 per weapon. Keep the best |

**Style reference:** ComfyUI also has a "Krea-2 Int8: Image Style Reference" template. It takes one or two images and copies their look, but not their shape. If the plain prompts drift from the existing icons, use that template. Load two finished icons, such as `thrownGrenadeT4Stasis.png` and `mineT4Arc.png`, as the style images, and keep the prompt the same. It can't copy a weapon's shape from its render, so the prompt still has to describe the weapon.

## Generating them all with the scripts

[generate_icons.py](generate_icons.py) queues every prompt in this file on a running ComfyUI server, using the same graph as the `image_krea2_turbo_t2i` template with the settings above. [cutout_icons.py](cutout_icons.py) then does steps 1 and 2 below: it removes the white background, including large white gaps inside the weapon such as a carry handle, then crops and resizes to 160 × 160. Run both with ComfyUI's own Python, because it already has Pillow and numpy:

```powershell
python generate_icons.py <out dir> --seeds 4 [--names gunRifleT4Judgement,...]
python cutout_icons.py <icon dir> <out dir>/gunRifleT4Judgement_1001.png ...
python cutout_icons.py --sheet sheet.png <icon dir>/*.png
```

If ComfyUI Desktop is open but its server is not, start `main.py` from its install with `--extra-model-paths-config` pointing at the shared models folder.

On a laptop RTX 4080, each image takes about 35 seconds. The current icons came from seeds 1001 to 1004, and the best of the four was kept for each one. The Trinitite Alloy, Trinitite Slug and Tankbuster Rocket came from later seeds, after their prompts were reworded. If an image misses something, such as the two pistols one seed drew, rerun that weapon with `--names` and `--first-seed`.

## After generating

1. **Remove the background.** Use a background removal node such as BiRefNet, or any other cutout tool. The prompts ask for a plain white background to make this easy.
2. **Crop and resize:** crop so the weapon fills the square with a small margin, then resize to a **160 × 160** RGBA PNG.
3. **Save it** as `Mods/BinaryNest_Weapons/UIAtlases/ItemIconAtlas/<item name>.png`. The item name is in each heading below.
4. **Remove the placeholder** `CustomIcon` and `CustomIconTint` lines from that item in `Config/items.xml`. If the item `Extends` a vanilla item that sets `CustomIcon`, add `param1="CustomIcon"` to the `Extends` line. See [the art guide](../../../docs/guides/art-guide.md#1-icons).
5. **Check it at slot size** (about 56 px) next to the vanilla icons. If you can't tell what it is, try another seed or simplify the prompt.

## Shared style

Start every prompt with this block, then add the weapon's own description.

```text
Photo-realistic 3D render of a single weapon as a video game inventory icon for a gritty post-apocalyptic zombie survival game. The whole weapon lies on a diagonal across a square frame, with the grip, stock or handle at the lower left and the muzzle, blade or head at the upper right. It is seen in three-quarter view from slightly above and fills most of the frame, with every part fully visible and an empty white margin around it, so nothing touches the edges of the image. It looks like a salvaged pre-war industrial prototype: chipped and faded enamel paint, bare steel worn through at the edges, oxidised dark metal, scuffed rubber and tape, and small stencilled labels. Soft even studio lighting, crisp detail, realistic materials. Isolated on a plain pure white background, no shadow, no people, no hands, no other objects, no border.
```

For the gauntlets, change the second sentence to: `One single gauntlet is shown in three-quarter view, with the forearm end at the lower left and the knuckle plate at the upper right.`

For the Torsion Bow, change it to: `The bow stands on a diagonal, with the bottom limb at the lower left and the top limb at the upper right, seen from the side.`

For parts, add-ons and explosives, change it to: `The whole object stands in the middle of a square frame.`

For ammo, change it to: `The whole round lies on a diagonal across a square frame, with its base at the lower left and its nose at the upper right.`

In those two, "a single weapon" also becomes "a single object". The Trinitite Slug's plain version is the ammo one without the "It looks like a salvaged ..." sentence, which painted its brass case.

---

## Guns

### Coil Pistol: `gunHandgunT4CoilPistol`

```text
[shared style] A long, slim pistol. The slide is dark navy-black enamel with "COIL-9" stencilled in white, and a row of small windows along its side showing copper coil windings. The lower frame is worn grey steel, and the chunky black grip is angled back. A long barrel extension ends in a fat stack of dark green ribbed coil rings at the muzzle, with a small teal tube running under the barrel.
```

### Flechette SMG: `gunHandgunT4FlechetteSMG`

```text
[shared style] A compact submachine gun with a boxy, faded olive-green receiver stencilled "FLECHETTE". It has a folding black wire skeleton stock, a ribbed rail along the top with a small round sight that has a blue lens, a short barrel shroud with rows of round holes, a long, slim, straight magazine below, and a black grip.
```

### Spool Gun: `gunMGT4SpoolGun`

```text
[shared style] A heavy machine gun with a faded blue-grey receiver stencilled "SPOOL GUN", and a carry handle on top wrapped in tan tape. A big round orange drum spool hangs on the side below the receiver. At the front is a rotating cluster of six slim steel barrels held by ring brackets. Black skeleton stock, black pistol grip and black front grip.
```

### Burst Carbine: `gunMGT4BurstCarbine`

```text
[shared style] A long, well-balanced carbine with a worn teal-and-gunmetal receiver, a long ribbed rail along the top and a small red-dot sight with a blue lens. A slotted handguard leads to a short muzzle brake with a green tip. A boxy black stock, a black pistol grip and a black vertical foregrip.
```

### Scorcher: `gunShotgunT4Scorcher`

```text
[shared style] A long pump-action shotgun with a faded rust-brown wooden stock and a black receiver stencilled "SCORCHER", with a row of red shells visible in a side window. A long black barrel inside a perforated heat shield. Under the barrel runs a red-brown fuel cylinder with a white label band, and a small brass igniter nozzle sits at the muzzle.
```

### FBI Tactical Shotgun: `gunShotgunT4FBITacticalShotgun`

```text
[shared style] An all-black modern tactical pump-action shotgun made of round tubes. A matte black receiver with a rounded top and a short accessory rail runs back through a rounded neck into a round buffer tube with a black skeleton M4-style collapsible stock and a rubber butt pad. It has a raked black pistol grip. A narrow round black shotgun barrel runs along the top, and directly under it a much wider round black grenade barrel with a ribbed black pump slide around it, joined at the front by black ring clamps. The wide lower muzzle has a thin glowing green ring inside it. Four red shotgun shells sit in a holder on the side of the receiver, beside a small glowing green glass tube.
```

### Hailstorm: `gunExplosivesT4Hailstorm`

```text
[shared style] A long shoulder-fired launcher made from four long olive-green tubes bundled in a two-by-two square, held together by three bare steel clamp bands. The front is a flat square plate showing four round muzzles with rocket noses inside. "HAILSTORM" is stencilled on the side. It has a small row of amber indicator lights, a carry handle, a black pistol grip and a black front grip.
```

### Tankbuster: `gunExplosivesT4Tankbuster`

```text
[shared style] A single fat-tube rocket launcher. The dark gunmetal tube has yellow-and-black diagonal hazard stripe bands and "TANKBUSTER" stencilled on it. A wide black flared blast cone is at the back. At the front, a salmon-orange rocket warhead sticks out with a thin probe on its nose. A small sight, a black pistol grip and a black front grip.
```

### Farsight: `gunRifleT4Farsight`

```text
[shared style] A long sniper rifle. The stock and handguard are mottled olive-green camouflage paint with oval cut-outs. A long olive-green scope with brass rings, a brass turret and a flared rubber eyecup sits on a black receiver. A short straight magazine, a terracotta cloth wrap on the handguard, a dark green coil spring around the barrel and a green-tipped muzzle.
```

### Judgement: `gunRifleT4Judgement`

```text
[shared style] A compact, deliberately boxy single-shot rifle. The middle is a large black steel breech box with a carry handle on top and a side window showing a bright glowing green glass tube. Small labels read "POWER CORE - DO NOT OPEN" and "DANGER". In front is a chipped cream-ivory enamel handguard stencilled "JUDGEMENT", with oval slots. A short, thick dark barrel ends in a dark green ribbed muzzle cage. A cream skeleton stock with a rusty brown cheek rest, a black pistol grip and a black foregrip.
```

### Torsion Bow: `gunBowT4TorsionBow`

```text
[shared style, bow version] A compound bow with a black riser and black limbs whose paint is worn to bare steel at the edges. Instead of pulleys, each limb tip has a round brass torsion drum. A thin steel cable string, and a grip wrapped in copper-brown cord. No arrow.
```

### Volley Crossbow: `gunBowT4VolleyCrossbow`

```text
[shared style] A wide, heavy crossbow. The stock is olive-green paint stencilled "V-3". The black body has three parallel bolt rails side by side, with three bolts loaded that have green fletching. A mustard-yellow box magazine sits on top. Dark green bow arms with small pulley wheels and a thin cable, and a black pistol grip.
```

## Melee

### Skullbreaker: `meleeWpnClubT4Skullbreaker`

```text
[shared style] A long club. The handle is a worn black-and-grey steel tube with a leather wrist loop at the end, a teal-green sleeve halfway along and a small red switch. The head is a fat, oxblood-red painted steel cylinder stencilled "KO", with flat triangular steel fins around it and a small steel cap on the nose.
```

### Gyro Bat: `meleeWpnClubT4GyroBat`

```text
[shared style] A baseball-bat-shaped club. A black taped handle with a flared knob leads to a steel gyroscope cage of nested rings with a brass hub around the middle. The thick barrel is chipped teal-green paint stencilled "GYRO", with a worn black end cap.
```

### Seismic Hammer: `meleeWpnSledgeT4SeismicHammer`

```text
[shared style] A long two-handed hammer. The shaft is pale tan-yellow, with tape bands and a black grip at the end. The head sits at the side of the shaft's top end: a short, round brass drum wound with copper coils, with a ring of copper studs on top, mounted on a wide, flat, round grey steel ground plate with radial ribs underneath.
```

### Rocket Hammer: `meleeWpnSledgeT4RocketHammer`

```text
[shared style] A long two-handed sledgehammer. The black shaft has a red-orange striped grip, a salmon-coloured sleeve and grey tape bands. The head is a square dark olive-green steel block with a round fan grille on its top face and a small yellow-and-black hazard label. A flared dark blue-black rocket nozzle points out of the back of the head.
```

### Rail Lance: `meleeWpnSpearT4RailLance`

```text
[shared style] A long, thin spear. The black shaft has worn silver scuffs along its length. Near the tip is a short section wrapped in copper coil springs, with a small orange-banded collar. The point is two narrow, parallel steel rails side by side. Show the whole shaft.
```

### Stasis Pike: `meleeWpnSpearT4StasisPike`

```text
[shared style] A long, thin pike. The dark steel pole has white tape bands and a small pale blue capsule just behind the head. The head is a small two-pronged steel fork with a thin centre spike and a glowing pale blue ring between the prongs. Show the whole shaft.
```

### Hydraulic Gauntlets: `meleeWpnKnucklesT4HydraulicGauntlets`

```text
[shared style, gauntlet version] A bulky industrial forearm gauntlet. The forearm sleeve is a faded ochre-yellow steel cylinder, with dark purple-black hydraulic pistons running along it between grey camouflage-painted steel side frames. The front is a square black knuckle block with four round steel studs. A small black box gauge stencilled "3000 PSI" sits on top.
```

### Reactive Gauntlets: `meleeWpnKnucklesT4ReactiveGauntlets`

```text
[shared style, gauntlet version] A bulky forearm gauntlet. The forearm sleeve is a cylinder tightly wound with copper coils, with a row of white and pale blue ceramic insulator beads along the top and a small panel of glowing white charge lights stencilled "CHARGE". Grey camouflage-painted steel side frames lead to a copper striking plate at the front with three round studs. A loose copper cable hangs from the wrist end.
```

### Arc Baton: `meleeWpnBatonT4ArcBaton`

```text
[shared style] A short baton. A worn black rubber grip with a flared end leads to a coral-pink painted body stencilled "ARC", with a small glowing green window in its side. A brass collar holds the tip: an open loop of steel wire with a small copper coil spring inside it.
```

### Overload Rod: `meleeWpnBatonT4OverloadRod`

```text
[shared style] A short, thick baton made from a rusty red-brown steel rod with a black grip at one end and a brass collar. Five white ceramic insulator rings are spaced along the shaft. It ends in a chunky steel end cap with a copper tip.
```

### Power Scythe: `meleeWpnBladeT4PowerScythe`

```text
[shared style] A long scythe. A straight black pole with two short wooden side grips, a copper cord wrap at the bottom and a silver tape band in the middle. Near the top, a mustard-orange box with a small green glowing screen is clamped to the pole with a cable. A long, curved, weathered steel blade sweeps out from the top, with a thin glowing green line along its spine.
```

### Laser Sword: `meleeWpnBladeT4LaserSword`

```text
[shared style] A sword built from an industrial laser cutter. A leather-wrapped grip with a round pommel and a curved steel crossguard. The hilt is a boxy mustard-tan housing with black cooling fins on top, vent slots, a small glowing green window and a looping cable. The blade is a flat, straight slab of glowing pale salmon-white light, with a thin dark steel spine along one edge and an angled, squared-off tip.
```

## Components and materials

### Prototype Components: `resourcePrototypeComponents`

```text
[shared style, object version] A small electronic circuit board assembly: a worn green circuit board with copper tracks, bolted on a dark steel base plate. On it stand one tall glass vacuum tube with a warm orange glow, a fat little coil of copper wire in the middle, a dull red capacitor, a blue-grey capacitor, a cream ceramic block and a small glowing green indicator. Two short loose wires stick out at the ends.
```

### Trinitite Alloy: `resourceTrinititeAlloy`

```text
[shared style, object version] One single cast metal ingot, a smooth trapezoid bar with sloped sides. It is solid polished deep emerald-green metal with a glassy sheen, lighter bright green along its worn edges, with glowing green crystal veins running through the surface and a shallow rectangular recess in its top. Bare metal only: no paint, no labels, no stickers, no tape, no text.
```

### Power Core: `resourcePowerCore`

```text
[shared style, object version] One upright cylindrical energy cell. A thick glass tube filled with brightly glowing green light stands between two heavy ribbed grey steel end caps, held by thin steel rods down the sides. A round copper contact knob sits on top, and a small brass label plate is on the bottom cap.
```

## Bench add-ons

### Induction Coil: `toolInductionCoil`

```text
[shared style, object version] A heavy laboratory induction coil. A thick horizontal coil of shiny copper tubing is wound around a white ceramic core, held up at both ends by white ribbed ceramic insulators on a black steel base plate. A small cream-coloured switch box with a black knob, a short black cable, two brass terminals and a small glowing green lamp.
```

### Precision Lathe: `toolPrecisionLathe`

```text
[shared style, object version] A small benchtop metalworking lathe, seen from the side. A chipped cream enamel motor housing with vent slots and a small glowing green screen on the left, a steel chuck holding a dark green metal rod, a cream tool carriage with a hand wheel in the middle and a cream tailstock with a hand wheel on the right, all on a long black cast-iron bed with two feet.
```

### Core Calibrator: `toolCoreCalibrator`

```text
[shared style, object version] A piece of bench test equipment. A worn olive-green steel box with a black front panel, two round white dial gauges, small knobs and three green lamps, standing on a black ribbed base. On top, a glass tube glowing bright green stands upright between two thin copper rods under a round copper disc, with a cable looping down to the box.
```

## Ammo

### Trinitite Slug: `ammoTrinititeSlug`

```text
[shared style, plain version] One single large rifle cartridge with a bullet made of green crystal. The whole bullet, from the case mouth to the point, is one solid piece of translucent emerald-green glass that glows faintly from inside. There is no copper anywhere on the bullet. The whole case is bare, unpainted, shiny golden brass from the rim to the mouth, only lightly scuffed. Nothing on this cartridge is painted, and it has no enamel, rust, labels, stickers or tape.
```

### Trinitite Grenade Shell: `ammoTrinititeGrenadeShell`

```text
[shared style, round version] One single short, fat 40 mm grenade round. A wide brass base rim, a stubby grey steel body and a blunt, rounded, glossy dark green nose. It is only about twice as long as it is wide.
```

### Hailstorm Rocket: `ammoRocketT4Hailstorm`

```text
[shared style, round version] One single slim unguided rocket. A long, narrow olive-green tube with a white painted band, a pointed salmon-orange nose cone with a small green tip, and four small square black steel fins at the tail.
```

### Tankbuster Rocket: `ammoRocketT4Tankbuster`

```text
[shared style, round version] One single anti-tank rocket flying up towards the upper right corner. In the lower left corner is the tail, with four square black steel fins on a narrow cream-white tube with a yellow-and-black hazard stripe band. In the upper right is the very fat, bulbous salmon-orange warhead, joined to the tube by a dark green ring, with a long thin steel probe on its nose pointing at the upper right corner.
```

## Explosives and mines

### Nova Grenade: `thrownGrenadeT4Nova`

```text
[shared style, object version] One single heavy, round hand grenade shaped like a spinning top. The upper half is a grey steel dome with raised steel ribs, the middle is a thick band of dark green glassy metal glowing faintly green, and the narrow base has yellow-and-black hazard stripes. A brass fuse on top with a red button and a round steel pull ring.
```

### Breaching Charge: `thrownChargeT4Breaching`

```text
[shared style, object version] One single demolition charge. A long block of mustard-yellow explosive with two black straps, sitting in a dark green steel tray. A cream label stencilled "BREACH" on the front, and yellow-and-black hazard stripes at one end. On top is a small black radio detonator with a keypad, a glowing green display and a thin antenna with a red tip.
```

### Punch Mine: `mineT4Punch`

```text
[shared style, object version] One single round, flat anti-tank mine. A wide, low disc of worn olive-green steel with a ring of bolts, a yellow-and-black hazard stripe band around its edge and "PUNCH" stencilled on the side. In the middle of the top stands a thick steel plunger with a dark green cap, with two bent steel arms reaching out to the rim.
```
