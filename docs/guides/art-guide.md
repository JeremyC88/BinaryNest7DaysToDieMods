# Art Guide: Icons and Models

Rules for the inventory icons and 3D models we make, so new assets match the game and each other. These come from what worked in game and from review feedback: the carrot for crops, and the High Tech drafts for weapons, stations and ore.

Reference implementations for models:

- **Crops:** [build_carrot.py](../../art/farming/carrot/build_carrot.py) and [build_wheat.py](../../art/farming/wheat/build_wheat.py) (Blender), and [FarmingBundleBuilder.cs](../../unity/BinaryNestModAssets/Assets/Editor/FarmingBundleBuilder.cs) (Unity).
- **Weapons, stations, tools and ore:** the High Tech drafts in [art/drafts/high-tech-models](../../art/drafts/high-tech-models/). The shared kit is [ht_kit.py](../../art/drafts/high-tech-models/ht_kit.py) (section 3).

Icons are made with ChatGPT (section 1).

---

## 1. Icons

Icons are shown small: inventory slots, the creative menu, crafting skill rows and recipe lists. **The test for every icon is whether a player can tell what it is at a glance, at slot size, next to the vanilla icons.**

### Format

| Rule | Value |
| --- | --- |
| Size | **160 × 160** PNG, RGBA, **transparent background** |
| File name | Exactly the item or block name, e.g. `foodCropCarrot.png`, `plantedCarrot1.png` |
| Location | `Mods/BinaryNest_Farming/UIAtlases/ItemIconAtlas/` |
| XML | No `CustomIcon` on the item itself. Remove any placeholder `CustomIcon` / `CustomIconTint` lines once the PNG exists. If the item `Extends` a vanilla item that sets `CustomIcon` (e.g. wheat extends cotton), add `param1="CustomIcon"` to the `Extends` property so the icon isn't inherited. |
| Growing and grown blocks | Point at the seed icon with `CustomIcon` (e.g. `plantedCarrot1`), the same way vanilla does |

### Made with ChatGPT

**Inventory and menu icons are made with ChatGPT image generation, not rendered in Blender.** We tried rendered icons (including photo-realistic Cycles renders), and they never looked as natural as the vanilla icons, especially seed heaps. ChatGPT's images matched the game's realistic icon style far better.

Workflow:

1. **Generate** a square, photo-realistic image of the item in ChatGPT, using the composition rules below. Ask for a **transparent background** (or a plain white one to cut out).
2. **Make it a game icon:** crop so the subject fills the square, remove any background, and resize to **160 × 160** RGBA PNG.
3. **Name and place it** exactly as the Format table says, then remove any placeholder `CustomIcon` lines from the XML.
4. **Check it at slot size** (about 56 px) next to the vanilla icons in game, or with a scaled-down copy. If you can't tell what it is at that size, regenerate with a simpler composition.
5. **Licence:** OpenAI's terms currently give you the rights to images you generate, but check the current terms before a release. Don't use stock photos or images from other sites.

**Weapons:** ChatGPT won't generate weapon images, so weapon icons are made locally with Krea 2 in ComfyUI. The prompts, settings and cleanup steps for the High Tech weapons are in [icon-prompts.md](../../art/drafts/high-tech-models/icon-prompts.md), with scripts that generate and cut out every icon through ComfyUI's API. Each prompt describes the weapon as it looks in its model render, so the icon matches the model.

Example prompt (Wheat Seeds):

> Photo-realistic game inventory icon, square: a small heap of reddish-brown wheat grains with a golden ear of wheat lying in front, soft even studio lighting, sharp detail, transparent background, no text, no shadow on the background.

### Composition

These apply to whatever prompt you write.

1. **One clear subject that fills the square,** with only a small margin.
2. **Produce: a single item on a diagonal,** like the vanilla corn icon: one end at the bottom left, the top at the upper right. Show **one** item, not a group, and make it big. Keep leafy tops short so the produce itself dominates.
3. **Seeds: a heap of seeds plus the crop,** like the vanilla seed icons:
   - The seeds are the main shape and fill most of the frame.
   - Seeds use a **colour and shape specific to the crop**, so they don't look like other seeds.
   - **The seeds and the crop must contrast in colour,** or they blur into one blob at slot size (e.g. reddish-brown wheat grains with a golden ear).
   - Show the crop side-on, not pointing at the viewer, and clearly visible, not tucked in a corner.
4. **Realistic, evenly lit, no background, no text, no drop shadow,** to match the vanilla icons on the game's dark grey UI.

### Telling seeds apart

Check new seed colours against vanilla and our existing seeds:

| Seeds | Colour / shape |
| --- | --- |
| Blueberry (vanilla) | Mid brown, small |
| Goldenrod (vanilla) | Black, tiny |
| Cotton (vanilla) | White fluff with dark seeds |
| Coffee (vanilla) | Dark brown beans |
| Corn (vanilla) | Bright yellow kernels, large |
| **Carrot (ours)** | Small seeds with a carrot |
| **Wheat (ours)** | **Reddish-brown grains with a golden ear** |

---

## 2. Crop models

### Scale and layout

| Rule | Value |
| --- | --- |
| Units | 1 Blender unit = 1 metre = 1 game block |
| Origin | Where the plant meets the soil (centre of the block's bottom face). The Unity builder moves the mesh down 0.5 m to match the game's block origin. |
| Footprint | Stay inside the 1 × 1 m block. The grown carrot is about 0.8 × 0.9 m wide. |
| Stages | Three: `<Crop>Seedling`, `<Crop>Growth`, `<Crop>Harvest`. |
| Wild model | If the wild plant is hard to spot in the landscape, give the wild block (`...3Harvest`) its own bigger `<Crop>Wild` model with something eye-catching, like the wild carrot's white flower heads. The player block (`...3HarvestPlayer`) then sets its own `Model` back to `<Crop>Harvest`. |
| Determinism | Fixed random seed per stage, so rebuilding gives the same plant |

### Look

- **Leaves are cut-out cards, like vanilla.** The vanilla potato and blueberry leaves are flat cards with a leaf texture whose transparent areas cut out the leaf's outline. That's what makes them look thin and detailed. Modelling every leaflet as solid geometry looked chunky and blocky next to them. The carrot uses one flat, slightly cupped card per frond with a feathery frond texture (`CarrotFrond.png`, RGBA). Mark the material as `cutout` in the builder's `MaterialDefs`. The shader then alpha-tests it and draws both sides, and the texture import keeps leaf coverage in distant mipmaps.
- **Wheat is cards throughout:** thin crossed cards for each stem (a real wheat stem is only ~3-4 mm across; solid tubes looked far too thick), crossed cards for each ear with the spikelets and bristles in the texture, and single cards for the leaves. Everything shares one RGBA atlas (`WheatPlant.png`) with green and gold versions. Draw ear details in metres so the card's aspect doesn't stretch them.
- **Solid parts** (carrot stalks and roots) are normal geometry. Give visible solid parts a texture with some real detail (the carrot root has ring lines, darker marks and a crown), not a flat colour. Model any thin solid parts on both sides, because non-cut-out materials hide back faces.
- **Muted colours:** the game's lighting makes the Unity Standard shader look brighter and more saturated than Blender. Choose darker, less saturated colours than looks right in Blender. Carrot leaf greens are around sRGB `(0.12–0.19, 0.26–0.32, 0.07–0.10)`.
- **Variation:** generated textures with several colour variants (the carrot frond texture has two greens), picked per frond. Avoid one flat colour.
- **Don't overcrowd or regularise:** too many leaves fanned evenly around the centre, all facing up, looks computer-made. Use fewer, narrower leaves, irregular spacing, a random roll per leaf, and mirror some textures. Leave small gaps in the texture (a few missing leaflets) and vary angles.
- **Colours are sRGB values** (what Unity uses). In Blender, convert them to linear for the material (`srgb_to_linear`) so the previews match the game.

### Triangle budget and LODs

Every stage has **3 LODs** (`<Stage>_LOD0`, `_LOD1`, `_LOD2` in one FBX). Use the same random seed for each so the silhouette doesn't jump. Aim for roughly 55% of LOD0's triangles at LOD1 and 15–20% at LOD2.

Budget for the grown stage's LOD0 against vanilla crops:

| Crop | Grown LOD0 triangles |
| --- | --- |
| Potato (vanilla) | 396 (no LODs) |
| Blueberry (vanilla) | 2,000 |
| **Carrot (ours)** | **710** (LOD1 374, LOD2 186), leaf cards. Wild: 1,018 |
| **Wheat (ours)** | **1,056** (LOD1 704, LOD2 264), all cards |
| Cotton (vanilla) | 5,602 |
| Pumpkin (vanilla) | 12,538 |
| Yucca / Hops (vanilla) | 14,090 / 15,188 |

Stay at or under cotton for a low, leafy crop. Wheat is tall and dense, so expect it to sit between cotton and yucca. Lean on LODs rather than cutting LOD0 detail.

---

## 3. Hard-surface models: weapons, stations, tools and ore

Lessons from the High Tech drafts. The first pass was called "blocky, shiny and basic". The second pass, built with the rules below, was "much better". Use [ht_kit.py](../../art/drafts/high-tech-models/ht_kit.py) for new props: it has the materials and helpers this section describes.

> **Not yet tested in game.** These rules come from Blender previews. The materials use Cycles-only nodes, so they have to be baked to textures for Unity (see [Baking](#baking-for-unity)). Check the look again once the first High Tech models are in game, and update this section.

### Start from vanilla references

**Before modelling, put the vanilla items you're matching side by side.** The game's item icons in `7 Days To Die/Data/ItemIcons/` are rendered from its own models, so they're the best quick reference. For example, use `gunRifleT3SniperRifle`, `gunBowT3CompoundCrossbow`, `workbench` and `oreIronBoulder`. Make a contact sheet of them with the PowerShell approach in [make_sheets.ps1](../../art/drafts/high-tech-models/make_sheets.ps1).

What the vanilla look has, and our first pass didn't:

| Vanilla | Our first pass (avoid) |
| --- | --- |
| Paint worn through to bare metal on edges, plus rust, grime, dust and scratches | Clean, flat colour |
| Matte. Only glass and fresh metal edges shine | Shiny, plastic-looking surfaces |
| Real mechanical anatomy: receivers, rails, ports, screws, magazines, wraps | A few boxes per weapon |
| Rounded, cast or machined shapes with holes and cut-outs | Sharp-edged, flat extruded slabs |
| Improvised repairs: tape, wire, cloth, odd bolts | Nothing added after "manufacture" |
| Stations covered in clutter | Tidy stations with a few big parts |
| Dark, rounded ore boulders | Pale, faceted lumps |

### Materials

Build every surface in layers. `weathered()` in the kit does this, with a parameter for each layer:

1. **Colour variation at three scales:** broad blotches, mid-scale mottling and fine speckle. One flat colour always looks fake.
2. **Paint over an under-layer:** painted parts chip through to bare steel (`BARE`) or primer (`PRIMER`) along edges. Chipped areas switch to the under-layer's metallic and roughness values. The edge mask comes from a Bevel node compared with the true normal.
3. **Few random chip patches.** Too many make painted parts look camouflaged. Keep most wear on the edges.
4. **Rust** in chips and corners, **oily grime** in crevices (Ambient Occlusion node, about 6 cm), and **dust** on surfaces that face up.
5. **Scratches:** thin lines from stretched noise, showing the bare metal.
6. **Roughness:** paint 0.6–0.75, worn metal 0.45–0.55, rubber and cloth 0.8–0.95. Only glass, lenses and the glowing parts go below 0.2.
7. **Height:** chipped paint sits lower than intact paint, and scratches cut in. Feed both into the bump so the wear catches the light.

Avoid:

- **Rust flecks on rock.** They read as spots of orange paint.
- **Noise bump on glass.** At high distortion it looks like worms.
- **Bright, saturated green Trinitite.** It looks like slime or jelly. Keep it dark olive or bottle green, mostly opaque (transmission about 0.15), and dull where it has weathered.

### Shapes

- **Smooth shading, sharp edges marked by angle (about 35°), then a Bevel modifier** with 2–3 segments and hardened normals, plus a Weighted Normal modifier. The kit's `mesh()` and `bevel()` do this. Flat-shaded hard edges are what made the first pass look blocky.
- **Large parts need large bevels.** Stocks, receivers and shrouds use 8–12 mm bevels with 3–4 segments, so they look moulded rather than cut from sheet. Small parts use 1–4 mm.
- **Round the outline corners too.** Use `fillet()` or `slab(..., round_corners=...)`.
- **Don't build big parts as one flat extrusion.** Even with good materials, a large flat slab reads as basic. Use one of these instead:
  - a sweep with a rounded section (`sweep()`, `rect_section()`)
  - tubes and braces (the Judgement's skeleton stock)
  - a sculpted profile: an underside that sweeps into a rest, a rising comb, a lightening hole (the Volley Crossbow's stock)
- **Cut real detail with booleans:** holes, slots, vents, ports, grooves and recessed pockets (`cut()`, `stadium()`). These give the most definition for the least work. Rules:
  - The kit adds the cut first in the modifier stack, so the bevel rounds the cut edges as well.
  - Use the Manifold solver. Only cut closed meshes.
  - Keep the cutters in the non-rendered `Boolean cutters` collection, never in an asset's collection.
  - Anything that's cut needs a Weighted Normal modifier, or the smooth shading smears into star shapes (this happened on the grenade grille). `cut()` adds one.
- **Don't use arc mitres on the Bevel modifier.** They can spike vertices to huge distances: one forend blew up to billions of metres and blanked the render.
- **Thin parts:** use `tube()` for barrels and pipes, so the muzzle and ends are open.

### Breaking up surfaces

**Any flat area bigger than a palm needs something on it.** This was the feedback on the Judgement and crossbow ("the solid metal parts look too basic"). Use several of these:

- **Two-tone construction:** different finishes for neighbouring parts, such as ivory enamel shroud between gunmetal collars, a scratched anodised deck on an olive body, or heat-blued tubes (`BLUED`, `ANODISED`).
- **Panel grooves and recessed pockets,** cut with booleans.
- **Fasteners in rows:** screws, bolts and rivets (`screw()`, `bolt()`, `rivet()`).
- **Repairs and add-ons:** tape (`tape()`), hose clamps, zip ties, cable runs, wire wraps and accessory rails (`rail()`).
- **Stencils and labels** (`stencil()`, `label()`):
  - **Size:** about 1–1.6 cm text on a rifle's side, so it reads in the previews. Smaller text disappears.
  - **Placement:** only on flat areas, not on chamfers or curves, and not inside a recess, where it gets lost.
  - **Check the side view:** make sure nothing in front covers the text, such as cams, levers or the bowstring.
  - **Export:** text geometry is very expensive. The stencils took the Judgement from about 14,500 to 31,000 triangles. Use text objects for previews only, and bake the lettering into the base colour and normal maps for the game.

### Stations and tools

**What worked on the Prototype Bench** (approved in review, so start new stations from it):

- **A pegboard with tools hung on it:** wrenches, a hammer, screwdrivers, calipers, coiled leads and pinned notes.
- **Mixed materials:** a painted angle-iron frame with a plywood worktop and shelves.
- **An engineering look:** a yellow and black hazard strip along the front edge, a warning plate, dials, lamps and toggles.
- **Lots of small, interesting things to look at,** rather than a few big parts.

- **Vanilla stations are cluttered,** and that clutter is most of their character. Put 10–20 small props on and around a station: tools on the pegboard, cans of bolts, rags, notebooks, notes, parts bins, spray cans, a multimeter, cables with zip ties.
- **Build frames from real sections:** angle iron, cross braces, foot plates and bolts, rather than square boxes.
- **Fine repeated holes,** like pegboard, go in the texture, not the geometry. See `pegboard_material()` in [assets_workshop.py](../../art/drafts/high-tech-models/assets_workshop.py).
- **Give machine parts machine details:** spoked handwheels, cooling fins, vents and louvres, threaded rods, terminal posts, carry handles, dials with tick marks and glass.

### Ore and minerals

- **Rock:** dark and rounded. Use multi-octave noise, smooth shading, a flattened base so it sits on the ground, and a strong bump.
- **Glass or crystal on rock:** separate faceted (flat-shaded) crusts and clusters of six-sided crystals. Don't paint glass onto the rock's own faces.

### Glow

Keep emission moderate in models: Power Core glass about 1–9, indicator lamps 2–3. At 22, the laser blade rendered as a flat white slab. Bright glows, beams and pulses are effects (particles or animated shaders), added later.

### Orientation

| Asset | Orientation and origin |
| --- | --- |
| Hand weapons | Point along +X (muzzle or tip). Up is +Z. The side view looks at the -Y side. The origin is at the main grip. |
| Clubs, sledgehammers, spears, batons, gauntlets | Like hand weapons: lie along +X with the striking end at +X. They read better in side views than standing up |
| Poles (scythe) | Stand along +Z, with the origin at the lower hand |
| Stations and add-ons | Origin at the bottom centre, front facing -Y. Add-on anchor positions are shared with the Unity builder. |
| Items, ore | Origin at the bottom centre |

### Previews and review

- **Render a 3/4 view and a side view for each weapon, then make contact sheets.** Use [make_sheets.ps1](../../art/drafts/high-tech-models/make_sheets.ps1). Review every image before sending previews.
- **Studio:** dark grey, like the game's UI. Use AgX with the Medium High Contrast look and mostly matte materials, so the previews don't flatter the models.
- **Frame from the evaluated mesh's vertices.** Curve objects report a placeholder 2 m bounding box, which made the first side views tiny.
- **A blank render** means broken bounds or exploded geometry. Find the object with a huge extent.

### Triangle budget

Booleans and rounded bevels add triangles fast. In the second pass:

| Asset | Triangles |
| --- | --- |
| Prototype Bench | about 30,000 |
| Farsight | about 18,500 |
| Lathe | about 16,500 |
| Judgement | about 14,500 before stencils, 31,000 with them |
| Volley Crossbow | about 9,500 before stencils, 25,500 with them |
| Other weapons | 9,000–12,500 |

The third batch (the other 26 weapons, explosives and rockets) came in at:

| Asset | Triangles |
| --- | --- |
| Guns and launchers | 12,000–18,000 |
| Melee weapons | 7,000–14,500 |
| Grenades, mines and charges | 3,800–5,600 |
| Rockets | 1,000–1,900 |

These haven't been compared with vanilla weapon and station counts yet. Before going in game:

- Measure a few vanilla models.
- Simplify flat areas (decimate planar regions) and drop the segment count on small bevels.
- Make 3 LODs, like the crops.

Bake the detail into normal maps rather than cutting it from LOD0.

### Baking for Unity

The Bevel and Ambient Occlusion nodes only work in Cycles, so the worn materials must be baked to texture sets (base colour, metallic and roughness, normal) before export. [export_cooking_assets.py](../../art/cooking/export_cooking_assets.py) does this for the cooking props and is the pattern to follow. [export_high_tech_assets.py](../../art/drafts/high-tech-models/export_high_tech_assets.py) does the same for the High Tech models, adds a glow (emission) map, and bakes on the GPU: about 15 seconds an asset, against 5 minutes on the CPU. Bake with enough samples that the edge wear and grime don't speckle.

**Split every face into triangles before export.** Cutting holes and slots leaves large faces with many corners. Unity splits those itself and gets some wrong, covering holes or dropping whole faces. The Torsion Bow lost 16% of its surface this way. `export_high_tech_assets.py` does this for every model.

**Transparent materials turn solid.** The High Tech shader is opaque, so a see-through glow or glass in Blender hides whatever is behind it in the game. Model it so it looks right solid.

### Held weapons in Unity

The game holds a weapon by its prefab's origin, so a custom weapon must copy the layout of the vanilla prefab its item extends. `VanillaPrefabInspector.cs` in the Unity project writes any vanilla prefab's hierarchy, transforms and bounds to a text file. `HighTechBundleBuilder.cs` builds prefabs to these rules:

| Vanilla prefab | Layout |
| --- | --- |
| Guns, bows and launchers | Point along +Z with up +Y, and the grip at the origin. A `Handle` at the origin holds `Muzzle` (`Muzzle_L` and `Muzzle_R` under `Barrel` on the double barrel), `ProjectileJoint` on bows and launchers, and `Attachments` with `Side`, `Barrel` and `Scope` |
| Clubs, batons, blades and spears | Plain meshes with no `Animator`, along +Y from the grip, with the striking side towards +Z |
| Machete | The middle of the grip is at the origin, and the tip is 0.42 m above the hand |
| Sledgehammers | Held mid-shaft: the top of the head is about 0.46 m above the hand |
| Knuckles | The fist sits at an angle to the weapon bone, so nothing lines up with an axis. `HighTechBundleBuilder.cs` has the knuckle position and punch direction for each hand, read from the game's animations. The wrist bends up to 25°, so keep cuffs short and wide. The left hand is a separate prefab with no collider, added to the `LeftWeapon` bone with an `AddPart` effect |
| Grenades and timed charges | Tagged `GameTag0`. A `Handle` holds `Pin` and `Release` (grenades) or an `Armed` light (charges) |
| Blocks (mines, boulders, stations) | Root tagged `T_Block` on layer 16, with the model's floor at y −0.5. Ore boulders are about 1.1 m across |

- **Axes:** Blender's FBX export lands Blender (x, y, z) at Unity (−x, z, −y). A weapon modelled along +X with up +Z therefore needs a 90° turn about Y, and its side view (the −Y side) becomes the weapon's right side.
- **Tint:** set the item's `TintColor` to `255,255,255`. Otherwise it inherits the vanilla weapon's tint, which colours the model's own textures.
- **Animators:** vanilla guns and some melee weapons have a `WeaponController` animator that moves magazines and bolts. The custom prefabs don't have one yet, so moving parts stay still.
- **Materials and resources** keep the vanilla held sack (`Meshfile`) and use the custom model only when dropped (`DropMeshfile`), like vanilla resources.
- **Rockets** keep the vanilla rocket as the projectile, which carries the smoke trail and light, and use the custom model when dropped.

---

## 4. Unity and in-game rules for crops (handled by the builder)

These are already automated in `FarmingBundleBuilder.cs`. A new crop only needs adding to its `Models` list, a new `MaterialDefs["<Crop>"]` entry and a `SwayDefs["<Crop>"]` entry.

- **Prefab root tag `T_Block`**, at custom tag **position 4** in the project's tag list. Without it the plant can't be aimed at or harvested. The builder checks this against the game's own plants on every build.
- **Root object** on layer 16, with a `SphereCollider` around the base of the plant.
- **`LODGroup` on the prefab root.** That's where the game reads it.
- **Wind sway:** every crop material uses our shader `BinaryNest/CropWind` ([CropWind.shader](../../unity/BinaryNestModAssets/Assets/Farming/Shaders/CropWind.shader)). It's Standard lighting plus a vertex sway driven by the game's global `_Wind` value (wind speed with gusts, and a wind clock, set every frame by the weather), so our crops move with the same weather as vanilla plants. Roots stay still and tips move most. Tune per crop in the builder's `SwayDefs` (sway height, distance, leaf flutter). The build log's `Shader check` line confirms every prefab uses it.
- **Cut-out leaf cards:** materials marked `cutout` get `_Cutoff` 0.5, `_Cull` Off and the alpha-test queue. Their textures keep alpha with coverage-preserving mipmaps.
- Textured materials use a white colour so the texture shows.
- All prefabs go into `Resources/BinaryNestFarming.unity3d`.

## 5. XML and naming rules

| What | Rule | Carrot example |
| --- | --- | --- |
| Produce name | Just the crop | Carrot |
| Seed name | `<Crop> Seeds` | Carrot Seeds |
| Grown plant label (`...3HarvestDesc`) | Just the crop, like vanilla "Chrysanthemum" | Carrot |
| Localization file | Must be `Config/Localization.csv`. The game ignores `.txt`. | |
| Wild block (`...3Harvest`) | Set `CreativeMode` to `None`. It's never inherited, and the default shows it in the creative menu. | `plantedCarrot3Harvest` |
| Items that `Extends` a vanilla item | `Extends` copies properties but **not** `effect_group`s. Repeat food, water, health and buff effects in our own item, or they'll be 0. | `foodCropCarrot` repeats the potato's `$foodAmountAdd` 2 |

---

## 6. Pipeline per crop

1. Copy `art/farming/carrot/build_carrot.py` to `art/farming/<crop>/build_<crop>.py` and change the geometry and colours.
2. Run it: `blender --background --factory-startup --python art/farming/<crop>/build_<crop>.py`. It writes the FBX files and texture into the Unity project, and previews to `art/farming/<crop>/previews/`.
3. Review the previews.
4. Make the icons with ChatGPT (section 1) and add them to `UIAtlases/ItemIconAtlas/`.
5. Add the crop's models and materials to `FarmingBundleBuilder.cs`, then run the bundle build. Check the log for `Tag check passed` and `3 LODs`.
6. Point `blocks.xml` at `#@modfolder:Resources/BinaryNestFarming.unity3d?<Stage>` and remove placeholder lines.
7. Test in game: aim, harvest, names, icons, LOD fade at distance.
