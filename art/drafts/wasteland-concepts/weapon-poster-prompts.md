# High Tech weapon poster prompts

These prompts are for local image models in ComfyUI, such as Z-Image Turbo or Chroma. They make one poster for each weapon type. Each poster has a title, the two High Tech weapons and the Wasteland Relic, which has a yellow border.

## How to make each poster

Local models can draw a weapon well, but they can't reliably lay out a title, several cards and paragraphs of text in one image. So make each poster in two steps:

1. **Generate the art.** Make one image per weapon from its prompt below. Keep the best one.
2. **Lay out the poster.** Save each image in [the poster template](../../posters/README.md)'s `art` folder, then export the posters as PNGs. The template already has every name, tag and description, and gives the Wasteland Relic the yellow border. The text below each prompt is the same copy. If you change it, change `posters.js` too.

If you want to try a whole poster in one image, there's an example prompt for Qwen-Image at the end. Expect to fix the text by hand.

### Settings

| Model | Steps | CFG | Weapon size | Notes |
| --- | --- | --- | --- | --- |
| **Z-Image Turbo** | 8–9 | 1.0 | 1536 × 640 | Ignores negative prompts, so the "Avoid" lines are already in each prompt |
| **Chroma** | 26–40 | 3.5–4.5 | 1536 × 640 | Paste the negative prompt below into the negative box |

Use 1536 × 640 for long weapons and 1024 × 1024 for grenades, mines, charges and gauntlets. Generate four to eight images per weapon with different seeds and keep the best.

**Negative prompt (Chroma only):**

```text
photo, photograph, 3d render, CGI, glossy plastic, blurry, low detail, text, letters, words, watermark, signature, logo, hands, person, character, multiple weapons, cropped, cut off, modern real-world firearm, toy, cartoon, anime, sci-fi laser gun, neon
```

### Shared style

Every weapon prompt starts with this block. It matches the zombie concept sheets, so all the art looks like it comes from the same game.

```text
Hand-painted 2D concept art of one original weapon prop for a gritty post-apocalyptic zombie survival game. The whole weapon is shown in a clean side profile facing right, centred, fully in frame with wide margins. Pencil contour lines and textured matte gouache with dry-brush edges and visible brushwork. It looks like a salvaged, improvised pre-war industrial prototype: worn enamel paint, oxidised steel, scuffed rubber, frayed cloth wrap, chipped ceramic and dull glass, with parts made from dark green-black Trinitite alloy that has a faint glassy sheen. Soft even studio light, a plain pale warm grey paper background and a soft shadow underneath. No people, no hands, no text, no logos, no background scene.
```

Then add one of these, depending on the weapon:

- **Power Core weapons (⚡):** `It has a small recessed window of glowing pale green Power Core glass.`
- **Wasteland Relics:** `This is a legendary relic weapon: more refined and more menacing than a prototype, with hand-etched brass inlay and one strong signature glow colour. It still looks hand-built and battle-worn.`

Finally, add the weapon's own description from below.

### Poster layout

- **Title:** "New High Tech Clubs", and so on. Above it, a small line: "BINARYNEST MODS / 7 DAYS TO DIE".
- **Two High Tech cards:** a small "HIGH TECH" tag, the weapon's name, its art and its text. Add "⚡ POWER CORE" to the tag if it uses one.
- **The Wasteland Relic card:** a thick yellow border, a "WASTELAND RELIC" tag, its name, its art and its text. Make it larger than the others, or put it last as the finale.
- **Footer:** "Craft them at the Prototype Bench" for High Tech weapons, and "Built from relic fragments" for Wasteland Relics.
- **Colours:** a dark charcoal background, cream text, a different accent colour for each High Tech card, and a bright yellow, around #F2C230, for the Wasteland Relic. Grey paper art sits well on charcoal.

The Wasteland Relics aren't built yet, and their names are working names. Don't publish a poster that shows one as if it's in the mod until it is.

---

## New High Tech Clubs

### Skullbreaker — HIGH TECH

```text
[shared style] A heavy two-handed club. A long ribbed steel shaft with a worn brown leather grip, and a dense, top-heavy head made from a solid block of dark Trinitite alloy, with rows of blunt pyramid studs on the striking face. Faded red enamel bands around the neck of the head. The weight is clearly all at the end.
```

**Text:** Built for headshots, with 150% more headshot damage. Body hits are weak.

### Gyro Bat ⚡ — HIGH TECH

```text
[shared style] [Power Core] A baseball-bat-shaped club made from a machined steel tube, with a thick spinning gyroscope ring of brass rotor blades wrapped around the barrel end. Faded teal enamel with chipped edges, black rubber tape on the handle, and the Power Core window set into the handle just above the grip.
```

**Text:** Every hit in a row speeds up your swings and gives stamina back. Low damage, and a miss resets the spin.

### Lights Out — WASTELAND RELIC

```text
[shared style] [Relic] A heavy club whose head is a salvaged cast-iron street lamp housing, with cracked, dead bulb glass inside. A blackened steel shaft wrapped in old electrical cable. Brass inlay along the shaft, and a dim amber glow deep inside the broken lamp.
```

**Text:** A headshot kill stuns every zombie around it.

---

## New High Tech Sledgehammers

### Seismic Hammer — HIGH TECH

```text
[shared style] A two-handed sledgehammer whose head is a wide, flat, square ground-tamping plate, like part of a road compactor, mounted on heavy coil springs. Faded yellow and black hazard paint, worn to bare metal on the striking face. Thick steel shaft with a rubber grip.
```

**Text:** Power attacks knock down and Crack every zombie within 3 metres. Weak against single targets, and heavy on stamina.

### Rocket Hammer ⚡ — HIGH TECH

```text
[shared style] [Power Core] A two-handed industrial demolition sledgehammer. A huge square head with a blunt steel striking face, and a short, heat-stained booster nozzle on the back of the head, pointing away from the striking face. Chipped yellow machine paint, scorch marks around the nozzle, and the Power Core window on the side of the head.
```

**Text:** A rocket-boosted power attack that smashes through armour and Cracks its target. Each power attack leaves you slowed.

### Aftershock — WASTELAND RELIC

```text
[shared style] [Relic] A massive sledgehammer whose head is built from layered slabs of dark Trinitite alloy, split by jagged fault-line cracks that glow a deep orange. Brass bands around the head, etched with wavy seismograph lines. A long blackened steel shaft.
```

**Text:** Every shockwave hits again a second later.

---

## New High Tech Spears

### Rail Lance ⚡ — HIGH TECH

```text
[shared style] [Power Core] A long, elegant polearm. The point is two straight, narrow, parallel rails of dark Trinitite alloy, with copper coil bands wrapped around the front third of the shaft. Worn graphite enamel, and the Power Core window just behind the coils. Show the whole shaft.
```

**Text:** Power attacks drive through up to three zombies in a line. Narrow, and heavy on stamina.

### Stasis Pike — HIGH TECH

```text
[shared style] A tall, thin polearm with a narrow, open, two-pronged fork head. A frosted, pale blue ceramic insert sits between the prongs, with a cold sheen. A taped steel pole with a faded orange patrol stripe. Show the whole shaft.
```

**Text:** Extra reach. Hits slow zombies and Anchor them in place. Low damage, and only one target at a time.

### Opening Statement — WASTELAND RELIC

```text
[shared style] [Relic] A long, formal spear with a polished single leaf-shaped blade, an engraved brass collar and a deep crimson ribbon tied below the blade. A dark lacquered wooden shaft with brass rings, and a heavy brass pommel cap. A thin crimson glow along the blade's edge.
```

**Text:** The first hit on every zombie does massive damage. Later hits on it do less.

---

## New High Tech Knuckles

Use 1024 × 1024 and show the pair from the back, side by side, instead of a side profile.

### Hydraulic Gauntlets — HIGH TECH

```text
[shared style, but show a pair of gloves side by side from the back] A pair of bulky industrial gauntlets in faded ochre paint, with small hydraulic pistons running along the back of each finger, square steel knuckle guards and oil-dark leather cuffs.
```

**Text:** Power attacks stun. Stunned zombies take 60% more damage from your hits. Weak until the stun lands.

### Reactive Gauntlets ⚡ — HIGH TECH

```text
[shared style, but show a pair of gloves side by side from the back] [Power Core] A pair of battered factory handling gloves in heavy grey canvas, with overlapping dark metal plates on the fingers, pale ceramic plates on the backs of the hands, and short blue-white charge marks painted across the plates. The Power Core window is on the wrist.
```

**Text:** Damage you take charges them up. Release the charge as a power attack that knocks back the zombies around you. Weak without a charge.

### Glass Jaw — WASTELAND RELIC

```text
[shared style, but show a pair of gloves side by side from the back] [Relic] A pair of brass knuckle gauntlets with cracked plates of green Trinitite glass over the knuckles, wrapped in old bandages stained dark red. Engraved brass backs and a dull green glow inside the cracks.
```

**Text:** The more hurt you are, the harder you hit. Healing is weaker while they're equipped.

---

## New High Tech Batons

### Arc Baton — HIGH TECH

```text
[shared style] A short, dented steel rod with a black rubber handle, ending in two broad, curved ceramic prongs. A tiny blue-white electrical flicker between the prongs.
```

**Text:** Charged hits shock and Disrupt every zombie within 3 metres. Lower damage, and it needs charging.

### Overload Rod ⚡ — HIGH TECH

```text
[shared style] [Power Core] A short, thick baton in worn graphite enamel, with five amber charge marks in a row along its length, the fifth one larger than the rest. The Power Core window is just above the grip.
```

**Text:** Every fifth hit on the same zombie does four times the damage. Poor against groups.

### Dead Circuit — WASTELAND RELIC

```text
[shared style] [Relic] A blackened baton wrapped in salvaged copper coil windings, with cracked ceramic insulators along its length, like a piece of a burnt-out power line. Brass inlay on the grip, and violet-white arcs jumping between the insulators.
```

**Text:** Kill a shocked zombie and the shock jumps to the zombies around it.

---

## New High Tech Blades

### Power Scythe — HIGH TECH

```text
[shared style] A long-handled salvaged farm scythe with a very broad, continuous crescent blade of sharpened dull steel. A dark ribbed shaft with a worn cloth wrap and a faded yellow repair plate where the blade meets the shaft. Show the whole shaft, angled slightly to fit.
```

**Text:** Wide, sweeping swings that hit several zombies at once. Slow, and heavy on stamina.

### Laser Sword ⚡ — HIGH TECH

```text
[shared style] [Power Core] A compact industrial laser cutter turned into a sword. The hilt is a boxy housing in chipped yellow machine enamel, with an oversized guard and a ceramic front. The blade is a short, broad, flat ribbon of amber-white light with a squared end. The Power Core window is on the side of the housing.
```

**Text:** Burns zombies, cuts through some armour, and stops radiated zombies healing. No bleeding, it wears out fast, and its light makes you easier to spot.

### Grave Tithe — WASTELAND RELIC

```text
[shared style] [Relic] A long, curved, single-edged blade like a reaper's sickle stretched into a sword. Blackened steel with brass inlay along the spine, a bone-white wrapped grip, and a faint, sickly pale green glow along the cutting edge.
```

**Text:** Every kill heals you. Your maximum stamina is lower while it's held.

---

## New High Tech Bows & Crossbows

This poster has two Wasteland Relics, one bow and one crossbow, so it has four cards.

### Torsion Bow — HIGH TECH

```text
[shared style] A heavy compound bow, shown upright in side view. Instead of pulleys, each limb tip has a thick coiled torsion spring in a steel housing. Dark Trinitite alloy limbs, a wound steel cable string, and a grip wrapped in worn leather.
```

**Text:** A full draw hits very hard and ignores 40% of armour. Takes twice as long to draw.

### Volley Crossbow — HIGH TECH

```text
[shared style] A wide, heavy crossbow with three parallel bolt rails side by side, splayed slightly outwards at the front, and three bolts loaded. Olive drab paint, a salvaged steel stock and a thick bow arm.
```

**Text:** Fires three bolts at once in a spread. Uses three bolts per shot, and it's poor at range.

### Hush — WASTELAND RELIC

```text
[shared style] [Relic] A slim matte black recurve bow, shown upright in side view, with dark felt wrapped along the limbs and soft fur string silencers. Fine brass inlay on the riser, and a muted moonlight-blue glow along the string.
```

**Text:** A kill while crouched makes your next shot do double damage. Standing up loses the bonus.

### The Redeemer — WASTELAND RELIC

```text
[shared style] [Relic] A heavy, salvaged crossbow built from thick riveted steel plates, with a shot-out but repaired stock. Raw, jagged Trinitite crystals are set into the stock and along the bow arms, glowing bright green. Brass inlay and one bolt loaded. It's an ordinary crossbow shape that fires bolts, not a launcher.
```

**Text:** Drop below 25% health and your next shot does massive damage. If it kills, you get some health back. Long cooldown.

The design says The Redeemer must stay an original salvaged crossbow, so keep "not a launcher" in its prompt, and don't mention any other game in its art or text.

---

## New High Tech Handguns

### Coil Pistol ⚡ — HIGH TECH

```text
[shared style] [Power Core] A long, slim pistol with a row of stacked copper coil rings around the barrel, an ivory enamel frame and a dark grip. The Power Core window is above the grip.
```

**Text:** 70% quieter, and headshots do 150% more damage. Slow, six rounds, and weak body shots.

### Flechette SMG — HIGH TECH

```text
[shared style] A compact submachine gun with a perforated barrel shroud and a flat, top-mounted magazine full of fine steel darts. Dark red enamel, a folding wire stock and taped grips.
```

**Text:** Every hit makes zombies bleed. Low damage upfront, and it eats ammo.

### Dead Man's Hand — WASTELAND RELIC

```text
[shared style] [Relic] An ornate heavy revolver with an engraved brass frame. The bone grips are inlaid with black playing-card spade and club symbols, and five small brass studs sit in a row along the frame. A cold white glow in the cylinder.
```

**Text:** Land five headshots in a row and your next shot is devastating. A miss resets the count.

---

## New High Tech Machine Guns

### Spool Gun ⚡ — HIGH TECH

```text
[shared style] [Power Core] A heavy machine gun with a rotating cluster of short barrels at the front, driven by a large flywheel spool housing in the middle. Gunmetal grey with worn orange warning stripes, an ammo belt feeding in from below, and the Power Core window on the spool housing.
```

**Text:** Damage builds up to 60% during sustained fire. Starts weak, slows you down and reloads slowly.

### Burst Carbine — HIGH TECH

```text
[shared style] A compact, well-balanced carbine with a short barrel, a skeleton stock and a short curved magazine. Blue-grey enamel, with three small painted marks on the side of the receiver.
```

**Text:** Stays accurate on the move, and every third shot of a burst does double damage. 24 rounds, and lower sustained damage.

### Last Stand — WASTELAND RELIC

```text
[shared style] [Relic] A heavy belt-fed machine gun with its bipod folded down, ready to deploy, and a small riveted armour plate fixed in front of the receiver. Brass inlay, and a deep red glow along the barrel.
```

**Text:** Stand your ground: firing while standing still builds damage resistance. Moving removes it.

---

## New High Tech Rifles

### Farsight — HIGH TECH

```text
[shared style] A long, slim rifle with an oversized salvaged surveying optic, like an old theodolite telescope, mounted on top with a dull blue lens. Weathered olive paint and a dusty terracotta cloth wrap around the stock.
```

**Text:** The further away the target, the harder it hits. Weak up close.

### Judgement ⚡ — HIGH TECH

```text
[shared style] [Power Core] A compact, deliberately boxy single-shot rifle with a huge breech block and a short, thick barrel. Dark steel and chipped ivory industrial enamel, with the Power Core window on the side of the breech.
```

**Text:** One shot of about 450 damage. It only loads Trinitite Slugs. One round, and a 4-second reload.

### The Penetrator — WASTELAND RELIC

```text
[shared style] [Relic] A very long, heavy rifle with a fluted barrel ending in a narrow, pointed muzzle spike. Blackened steel with brass inlay along the barrel, and a white-hot glow inside the vents near the muzzle.
```

**Text:** Shots go through several zombies and some blocks, with extra headshot damage.

---

## New High Tech Shotguns

### Scorcher — HIGH TECH

```text
[shared style] A long pump-action shotgun in heat-stained dark red enamel, with a scorched ceramic heat shroud around the barrel and a small pilot-light igniter under the muzzle with a tiny blue flame.
```

**Text:** Sets zombies on fire and stops radiated zombies healing. Low impact damage.

### FBI Tactical Shotgun ⚡ — HIGH TECH

```text
[shared style] [Power Core] An all-black tactical pump-action shotgun built from round tubes, with a skeleton stock and a pistol grip. A narrow barrel runs along the top, and a much wider grenade barrel sits under it inside a ribbed pump slide, with a thin glowing green ring in its muzzle. Four red shells ride on the side of the receiver, beside the Power Core window.
```

**Text:** Four shells that knock down zombies within 8 metres, and a grenade barrel for Trinitite Grenade Shells. Short range, a slow reload, and grenade shells load one at a time.

### One Man Army — WASTELAND RELIC

```text
[shared style] [Relic] A drum-fed combat shotgun in battered olive drab, with rows of scratched tally marks across the stock. Brass inlay along the receiver and a bright gold glow in the drum's window.
```

**Text:** A bigger magazine, a faster reload, and a kill streak that builds a bonus.

---

## New High Tech Launchers

### Hailstorm ⚡ — HIGH TECH

```text
[shared style] [Power Core] A shoulder-fired launcher with four short tubes in a square cluster, each with a small rocket nose showing. Grey-blue paint, a padded shoulder rest and the Power Core window above the grip.
```

**Text:** Holds four small rockets for clearing groups. Weak single hits, and it uses lots of ammo.

### Tankbuster ⚡ — HIGH TECH

```text
[shared style] [Power Core] A shoulder-fired launcher with one long, very wide, thick-walled tube, reinforced with heavy steel bands, and a large rocket nose showing at the front. Olive paint with faded hazard bands and the Power Core window above the grip.
```

**Text:** One rocket of about 2,000 damage. Tiny blast, and poor against groups.

### Final Notice — WASTELAND RELIC

```text
[shared style] [Relic] A shoulder-fired launcher made from a thick salvaged industrial pipe, painted bright warning red, with brass inlay, a caged red warning-light dome on top and an orange glow inside the muzzle.
```

**Text:** Zombies killed by its rockets explode too. You take more blast damage while holding it.

---

## New High Tech Explosives

Grenades, mines and charges don't have Wasteland Relic versions, so this poster has seven cards and no yellow border. Use 1024 × 1024.

### Nova Grenade

```text
[shared style, but show one small object from a three-quarter view] A compact spherical grenade of dark Trinitite alloy, with a burnt gold starburst enamel emblem and a steel pull ring.
```

**Text:** About twice the damage of a Contact Grenade, in a 6-metre blast.

### Stasis Grenade

```text
[shared style, but show one small object from a three-quarter view] A flattened triangular grenade capsule of frosted pale blue ceramic, with a cold sheen and a steel safety lever.
```

**Text:** Slows everything within 6 metres by 70% for 6 seconds, and Anchors zombies. Including you, if you're close.

### Siren Grenade

```text
[shared style, but show one small object from a three-quarter view] A palm-sized grenade in orange enamel with a large vintage speaker grille on one face and a small wind-up key.
```

**Text:** Lures zombies that haven't noticed you, then explodes.

### Arc Mine

```text
[shared style, but show one small object from a three-quarter view] A flat, cobalt blue circular mine with a pale branching lightning pattern on top and three ceramic contact studs.
```

**Text:** Shocks, slows and Disrupts everything within 5 metres.

### Punch Mine

```text
[shared style, but show one small object from a three-quarter view] A squat, heavy, square mine of dark iron with a raised ivory pressure plate in the centre.
```

**Text:** About 2,000 damage in a tiny 1.5-metre blast. Huge damage to whatever steps on it.

### Caustic Charge

```text
[shared style, but show one small object from a three-quarter view] A compact green ceramic lozenge-shaped charge with a cloudy window of tarnished glass, corrosion marks, and a sticky tar pad on the back.
```

**Text:** Sticks where it lands, then poisons everything within 4 metres for 10 seconds and stops radiated zombies healing.

### Breaching Charge

```text
[shared style, but show one small object from a three-quarter view] A broad, flat, oblong charge in chipped industrial amber, with a bold dark chevron and strong magnetic clamps on the back.
```

**Text:** Breaks through walls, doors and safes in a small area.

---

## Trying a whole poster in one image (Qwen-Image)

Qwen-Image is better than most local models at text, so it can attempt a full poster. Use 1024 × 1536, 30–50 steps and CFG 4. The text usually needs fixing afterwards, and the art is usually weaker than generating each weapon separately.

```text
A vertical video game promotional poster on a dark charcoal background. At the top, small cream text "BINARYNEST MODS / 7 DAYS TO DIE", and below it a large bold cream title "New High Tech Shotguns". Below are three stacked horizontal cards with dark grey panels.
Card 1 has a thin orange edge, a small orange tag "HIGH TECH", the name "Scorcher", a hand-painted gouache concept illustration of a long heat-stained dark red pump-action shotgun with a scorched ceramic barrel shroud, and the caption "Sets zombies on fire and stops radiated zombies healing."
Card 2 has a thin pale blue edge, a small blue tag "HIGH TECH", the name "FBI Tactical Shotgun", a hand-painted gouache concept illustration of an all-black tactical pump-action shotgun with a narrow top barrel, a wide grenade barrel underneath and a small glowing green glass window, and the caption "Four shells that knock down zombies within 8 metres, and a grenade barrel."
Card 3 is larger, with a thick bright yellow border, a yellow tag "WASTELAND RELIC", the name "One Man Army", a hand-painted gouache concept illustration of a drum-fed olive drab combat shotgun with scratched tally marks and brass inlay, and the caption "A bigger magazine, a faster reload, and a kill streak that builds a bonus."
Clean modern sans-serif typography, gritty post-apocalyptic survival game style, all text spelled exactly as written.
```
