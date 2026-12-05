# New zombie concept prompts

These prompts are for local image models in ComfyUI, such as Z-Image Turbo or Chroma. They follow the style of the zombie concept sheets made earlier (`wasteland-specials.png` and `fused-and-first-specials.png`), and cover every zombie and boss in the [New Zombie Types design](../../../docs/mods/new-zombies/idea.md).

## How to use them

- **One zombie per image.** Local models are much better at one figure than a labelled lineup. Put them side by side afterwards if you want a lineup sheet.
- **Posters:** save each image in [the poster template](../../posters/README.md)'s `art/zombies` folder, such as `art/zombies/glassback.png`, and it adds the names and descriptions. The Fused builds are `fused-slim`, `fused-normal`, `fused-strong` and `fused-tough`.
- **Settings:** the same as the [weapon prompts](weapon-poster-prompts.md#settings), but use 832 × 1216 (portrait) for one figure, and 1536 × 1024 for a turnaround.
- **Turnaround:** for a zombie you want to build a model from, replace "One full-body figure" in the shared style with `A character turnaround sheet showing the same zombie three times side by side: front view, side view and back view, all full body and the same size.`
- **Gore:** the shared style asks for grounded, moderate gore. For cleaner art, change it to "no gore". For more, add "graphic gore, exposed muscle".
- **Colour cues:** each zombie has its own colour, like the design's "easy to recognise" rule asks. Keep those colours when you make tints and effects in game.

**Negative prompt (Chroma only):**

```text
photo, photograph, 3d render, CGI, blurry, low detail, text, letters, words, watermark, signature, logo, cropped, cut off feet, cut off head, multiple characters, child, cartoon, anime, superhero, armour suit, sci-fi, glossy, clean skin
```

### Shared style

Every prompt starts with this block:

```text
Hand-painted 2D horror game character concept art of one original zombie for a gritty post-apocalyptic survival game. One full-body figure, head to boots, fully in frame with margins, standing on a plain pale gritty warm grey sketch paper background with a soft shadow under the feet. Pencil contour lines and textured, muted matte gouache with visible brushwork. Naturalistic adult human proportions and a recognisable former job shown by ruined work clothes. Grounded, moderate gore: grey decaying skin, torn flesh, dried blood and dirt. Subdued, believable colours with one small, strong accent colour for its mutation. No background scene, no text, no logos.
```

---

## Fused tier

Fused zombies have Trinitite fused into their bodies. They come in four builds. Use this prompt with each build line:

```text
[shared style] An ordinary dead roadside worker in a rust-brown work shirt and faded denim, with sparse deposits of olive, sea-green and dark jade glass embedded in the skin at the collar, elbows and one cheek, glowing faintly where the glass meets flesh. [build]
```

| Build | Add this line |
| --- | --- |
| **Slim** | `A thin, wiry frame with a fast, forward-leaning stance.` |
| **Normal** | `An average build with a steady, shambling stance.` |
| **Strong** | `A heavyset, broad-shouldered frame with thick arms, and larger glass deposits across the shoulders.` |
| **Tough** | `A huge, barrel-chested frame with a slow, heavy stance, and thick glass plates growing across the chest and forearms.` |

---

## Special zombies

### Glassback

A Trinitite shell that resists everything except blunt weapons until it's cracked. **Colour:** dark olive glass.

```text
[shared style] A large former utility worker in faded sandy yellow coveralls, hunched forward, with a very broad shell of heavy, overlapping, irregular dark olive glass slabs fused to the upper back and shoulders. One pale, fractured plate stands out. Shown from a back three-quarter angle that still shows part of the face.
```

### Knitter

Heals quickly unless its regeneration is blocked. **Colour:** pale pink-white strands.

```text
[shared style] A medium-slim corpse in weathered, faded plum medical scrubs and a frayed grey cardigan, standing tall but off balance. Fine, pale, warm pink-white strands are visibly stitching a tear on its chest closed, and more strands are knitting together a wound on one forearm.
```

### Skitters

A small, fast pack with low health. **Colour:** grey ash.

```text
[shared style, but show two figures] Two smaller but clearly adult, lean zombies in scavenged, shabby clothes, with grey ash-coloured skin. One scrambles on all fours and the other crouches low at a different angle, both ready to sprint. Thin limbs, bared teeth and dust-worn shoes.
```

### Bulwark

About 5,000 health, and resists knockdown, stuns and slows. **Colour:** rust orange.

```text
[shared style] A massive, wide former steelworker with tree-trunk legs and a planted, immovable stance. A heavy leather welding apron, with rust-orange scrap steel plates strapped across the chest and forearms by old belts. Thick neck, small head, and huge scarred hands.
```

### Lunger

Leaps at the player from a distance. **Colour:** frosted pale patches.

```text
[shared style] An adult rail-yard worker in ratty dark denim, in a compact, deep, spring-loaded crouch just before a leap. Long, powerful legs with asymmetrical, tucked limbs, overgrown thigh muscles and frosted pale patches on the knees.
```

### Lobber

Slow, but launches radiation pools from up to about 40 metres. **Colour:** toxic yellow-green.

```text
[shared style] A bloated former chemical plant worker in a torn, stained yellow hazmat suit with the hood pulled back. A grotesquely swollen throat sac and belly glow a sickly toxic yellow-green, and one arm is drawn back, holding a dripping glob of glowing yellow-green sludge ready to throw.
```

### Shepherd

Frail, but makes nearby zombies stronger. **Colour:** lavender.

```text
[shared style] A tall, frail, wiry figure standing upright and slightly slumped, in a faded grey-purple long coat with long, torn fabric tails. Its head is tilted back with its mouth open, as if calling out, and a faint lavender ripple spreads in the air just behind its upper body.
```

### Livewire

Shocks players who hit it with melee weapons. **Colour:** blue-white.

```text
[shared style] A mid-sized adult in stained, faded orange electrician coveralls with a frayed rubber cuff, in a strong, asymmetrical stance. Short blue-white electrical arcs crackle close around one crooked forearm and shoulder, with burn scars spreading from them across the skin.
```

### Powderkeg

Explodes when it's badly hurt. **Colour:** glowing orange.

```text
[shared style] A blistered, swollen former miner in a dented mining helmet with a cracked lamp and torn overalls. Glowing orange cracks spread under the skin of its chest and arms like hot coals, with thin wisps of smoke rising from them. It looks close to bursting.
```

### Hollow

Takes less headshot damage. **Colour:** dark, empty eye sockets.

```text
[shared style] A former office worker in a torn white shirt, loose tie and stained trousers. The top and back of its skull are caved in and hollowed out, leaving an empty cavity where the brain should be, and its face has collapsed inwards. It still moves with an eerie confidence.
```

### Listener

Sees poorly, but hears very well. **Colour:** milky white eyes.

```text
[shared style] A gaunt former radio operator with old headphones hanging around its neck and a torn cardigan. Its eyes are milky white and blind, half-covered by a dirty bandage, and its head is tilted sharply to one side, listening, with enlarged, torn ears.
```

---

## Bosses

Make the bosses look bigger and more important than the specials. Add `Much larger than a normal zombie, filling most of the frame.` to each one.

### The Monolith

A huge Glassback whose shell grows back. **Colour:** near-black crust with green glass.

```text
[shared style] A giant adult hulk in scraps of dark olive industrial workwear. Huge, irregular, fused slag-glass shield plates cover its hunched upper body and reach along one arm, with a thick near-black outer crust and seams of green glass between the plates. One large chalk-white fracture runs across its chest and shoulder. Its human legs are still visible below.
```

### The Matriarch

Calls waves of Skitters. **Colour:** grey ash, like the Skitters.

```text
[shared style] A towering, gaunt, grey-skinned adult woman in a tattered long housecoat, stooped forward with very long arms. Her ash-grey skin matches the Skitters, and three small, lean, ash-grey adult zombies crouch and crawl around her feet as if she's called them.
```

### The Warden

Makes nearby zombies stronger, and shocks melee attackers. **Colour:** lavender and blue-white.

```text
[shared style] A tall, heavyset former prison officer in a ruined dark uniform, with a heavy ring of keys and a broken baton at its belt. Blue-white electrical arcs crackle across its shoulders and arms, and a faint lavender ripple spreads in the air around it.
```

---

## Phase 2 zombies

These are later ideas and may change, but they're useful to sketch early.

### Splitter

Breaks into Skitters when it's killed.

```text
[shared style] A large, lumpy zombie that looks like several small, lean, ash-grey bodies fused together under one stretched skin, with extra arms, hands and faces pushing out from its back and sides. Torn layers of clothing from several different people.
```

### Shieldbearer

Blocks attacks from the front.

```text
[shared style] A broad, heavyset zombie carrying a dented car door, bolted to its forearm, as a shield in front of its body. Its other arm hangs low with a heavy, swollen fist. Ragged mechanic's overalls.
```

### Burrower

Digs under defences and comes up nearby.

```text
[shared style] A low, hunched, dirt-caked zombie with long, overgrown, clawed hands like shovels, half-climbing out of loose earth. Its skin and torn clothes are packed with soil and roots, and its eyes are small and squinting.
```
