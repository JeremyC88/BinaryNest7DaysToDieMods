# Visible Coop Chickens v0.1: Spec

Exact requirements for v0.1 of [Visible Coop Chickens](../idea.md). The [roadmap](../roadmap.md) has the task checklist, and the [testing doc](testing.md) has the tests. The mod is in [`Mods/BinaryNest_CoopChickens`](../../../../Mods/BinaryNest_CoopChickens/README.md).

The layout comes from the Blender previews in [art/drafts/coop-chickens](../../../../art/drafts/coop-chickens/). See the idea's [layout](../idea.md#layout) section.

## Scope

### What's in v0.1

- Chickens at every chicken coop, one for each chicken in its chicken slots, up to 6.
- The wide Chicken Run, in place of the vanilla run.
- The feed pile by the feeder.
- Stressed chickens and squawks when the coop is out of feed.

### Out of scope for v0.1

- Chickens inside the coop at night, chicks, and different-looking wild chickens. See the roadmap's [backlog](../roadmap.md#later-versions).
- Any change to what the coop makes, its feed or its mods.

## How it works

### Which coops

Every block whose `CollectorType` is `ChickenCoop`: the vanilla `cntChickenCoop`, and any modded coop that copies it. Coops in POIs count too: they show their chickens like any other coop.

### Chickens

- **How many:** the coop's chicken count, as the game counts it for production (`TileEntityCollector.getCatalystCount()`): every wild or domesticated chicken in the chicken slots. Up to 3, or 6 with the Nesting Box.
- **Which spots:** chickens fill the spots in order, so 1 chicken uses spot 1, 4 chickens use spots 1 to 4, and so on.
- **Size:** the vanilla chicken prefab scales its model up by 1.4. The coop's chickens are scaled by 1 / 1.4 (0.714), so they're the model's own size: about 0.46 m long and 0.46 m tall.
- **When they update:** each coop checks its slots twice a second, and adds or removes chickens to match.
- **Distance:** chickens are only shown while the player is within 60 m of the coop. Further away, they're hidden and stop animating.

### Spots

Positions are in the coop prefab's own space, in metres: x increases to the left as you face the front of the coop, y is up (the ground is −0.5), and z increases towards the front. Yaw is in degrees, clockwise seen from above, with 0 facing the front.

| Spot | Where | x | y | z | Yaw | Doing |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | On the ramp | 0.19 | −0.411 | 0.92 | −10 | Standing |
| 2 | Front of the feeder, at the feed pile | −0.52 | −0.5 | 1.24 | 132 | Pecking |
| 3 | Front right | −1.12 | −0.5 | 0.92 | 95 | Pecking |
| 4 | Ridge of the playhouse roof | −0.30 | 0.961 | −0.05 | −90 | Sitting |
| 5 | Front left | 1.04 | −0.5 | 0.95 | 70 | Pecking |
| 6 | Nesting Box roof | −1.02 | 0.473 | 0.06 | −20 | Sitting |

The x axis is mirrored compared with the Blender previews: the previews' left is the prefab's +x. Spot 6 is on the Nesting Box, which is always installed when there are more than 3 chickens.

### Animation

The chickens stand still in the vanilla chicken's idle animation, which has head movements of its own. Each chicken starts it at a random point (`Animator.Play` on the `Move` state) and plays it at 0.85–1.15 times normal speed, so a coop's chickens, which all appear in the same frame, never move in step. They don't walk, turn or flap: the first in-game test showed that walking on the spot and the vanilla attack animation (a flapping lunge) looked wrong.

- **Facing:** each chicken faces its spot's yaw, give or take up to 10°, picked when it appears.
- **Pecking:** the chickens at spots 2, 3 and 5 peck 1 to 3 times every 2.5–10 s. The vanilla chicken has no peck animation, so the code tips the spine (`Spine2`) down by up to 35° and the neck (`Neck1`) by up to 45° on top of the idle: 0.15 s down, a 0.08 s hold, and 0.2 s back up.
- **Variety:** each chicken pecks at its own speed, from 0.8 to 1.25 times as fast as the timings above, and each peck goes 70–110% as deep. The timings use the mod's own random numbers: with Unity's shared ones, which the game reseeds, every chicken pecked at the same moment.
- **Standing:** the chicken on the ramp (spot 1) never pecks, as there's nothing to peck at there.
- **Hungry chickens** don't peck, as there's nothing to eat. They just stand, and squawk (see below).
- **Sitting:** the idle animation with the leg bones shrunk into the body every frame, and the chicken lowered by 0.108 m so its belly rests on the roof. Sitting chickens don't peck.
- Animation events are off, so no animation plays a sound.

### The wide run

- **When it shows:** when the Chicken Run is installed (the coop's Cost mod slot, `HasModCost`). The vanilla run never shows: the mod clears its entry in `ModTransformEnableNames`.
- **Size:** x from −1.44 to 1.44, z from 0.44 (the back, against the coop) to 1.40 (the front), and 1.05 m tall. The back has wire only where the coop doesn't fill it: x from 0.78 to 1.44, and from −1.44 to −0.80.
- **Parts:** posts at the four corners and either side of the playhouse, a top rail all round, a wire roof, wire on the front and sides, a 0.2 m skirt of corrugated sheet along the bottom of the front and sides, and a door frame on the front, left of centre.
- **Materials:** built in code from the coop's own materials, so it matches the vanilla run:
  - **Wire:** the material on the coop's built-in fence (`ChickenCoopFence`), at 8 texture repeats per metre like vanilla, on both sides.
  - **Posts, rails and door:** the coop's mod material (`ChickenCoopMods`), using its weathered plank.
  - **Skirt:** the same material, using its rusty corrugated sheet.
- **No colliders:** the coop's own colliders are unchanged.

### The feed pile

- **Where:** a low mound in front of the feeder, centred at x −0.30, z 1.07, on the ground.
- **Size by feed:** the coop's feed is the total of its feed slots.

| Feed | Pile |
| --- | --- |
| 20 or more | Full: 0.30 m across, 0.05 m high |
| 1 to 19 | Low: 0.18 m across, 0.02 m high |
| 0 | None |

- **Material:** the coop's base material (`ChickenCoop`), using its straw patch.

### Stress and squawks

- **Stressed** while the coop has at least one chicken and no feed.
- **Squawks:** while stressed, the coop squawks every 25–60 s, picked at random each time, if the player is within 16 m. It plays our sound `bnCoopChickenSquawk`, which uses the vanilla chicken stress clips but has no `Noise` entry, so zombies never hear it and it doesn't count as noise for stealth. The sound is local to each player: it's not sent over the network.

### Multiplayer

Every client works out its own chickens from the coop's slots, which the server already sends. Nothing new is saved or sent. A dedicated server runs none of this.

### Adding and removing the mod

Nothing is saved. Adding the mod shows chickens at existing coops straight away, and removing it brings back the vanilla run.

## Code

### Project

`src/BinaryNest.CoopChickens`, built like our other code mods into `Mods/BinaryNest_CoopChickens/BinaryNest.CoopChickens.dll`. Harmony ID `com.binarynest.coopchickens`.

### Components

| Class | What it does |
| --- | --- |
| `ModApi` | Applies the Harmony patch |
| `BlockCollector_OnBlockEntityTransformBeforeActivated_Patch` | When a coop's model is created, adds a `CoopChickens` component to it. Skipped on a dedicated server |
| `CoopChickens` | One per coop model. Checks the coop twice a second, keeps its chickens, run and feed pile up to date, and plays squawks |
| `CoopChicken` | One per chicken. Picks and plays actions, and handles the sitting pose |
| `RunBuilder` | Builds the wide run and the feed pile meshes |
| `MeshKit` | Adds boxes and quads with UVs to a mesh |
| `Rand` | The mod's own random numbers, so the chickens don't share the game's reseeded ones |

### Harmony patches

- `BlockCollector.OnBlockEntityTransformBeforeActivated`, Postfix: adds `CoopChickens` to the new model. It runs after vanilla, so the vanilla mod parts are already set up.

### Performance

- A coop checks its slots twice a second, not every frame. Its chickens only run their logic while shown.
- Animators use `CullCompletely`, so off-screen chickens don't animate.
- The chicken prefab is loaded once and cached.
- The run and pile meshes are built once per coop model.

## Files

| File | What it does |
| --- | --- |
| `Config/blocks.xml` | Clears the Chicken Run's model part on `cntChickenCoop`, so the vanilla run doesn't show |
| `Config/sounds.xml` | Adds `bnCoopChickenSquawk` |
| `BinaryNest.CoopChickens.dll` | The code |
| `ModInfo.xml`, `README.md` | The usual |

## Technical findings

From the V3.4 game files and code.

- **The coop** is `cntChickenCoop`, a `Collector` block with `CollectorType="ChickenCoop"`. Chickens are its catalyst slots (3, or 6 with the Expand mod), and feed is its fuel slots. `TileEntityCollector.getCatalystCount()` counts the chickens, and `HasModCost` and `HasModExpand` say whether the Chicken Run and the Nesting Box are installed. Clients get all of this from the server.
- **Mod parts:** `TileEntityCollector.SetupModMeshes()` finds the transforms named in `ModTransformEnableNames` (`2,3,1`) and `ModTransformDisableNames` (`,,0`), and `HandleModChanged()` turns them on and off. Part `3` is the vanilla run (`FrontMod_LOD0`, `FrontFence_LOD0` and their LODs). An empty name is skipped.
- **When the model appears:** `BlockCollector.OnBlockEntityTransformBeforeActivated` runs when a coop's model is created, and calls `UpdateVisible`.
- **Placement:** `MultiBlockDim="3,2,2"` and `ModelOffset="0,.5,-0.45"` put the footprint at x −1.5 to 1.5 and z −0.55 to 1.45 in the prefab's space, with the ground at y −0.5.
- **The chicken prefab** is `@:Entities/Animals/Bird/animalBirdChickenPrefab.prefab`, loaded with `DataLoader.LoadAsset<GameObject>`. Its `Model` child holds the Animator (`animalBirdChickenController`) and is scaled by 1.4. The bones carry rigidbodies, colliders and character joints for the ragdoll, which the mod removes along with the entity scripts.
- **Animator:** states `Move`, `Attack`, `Pain`, `Death` and others. Parameters include `Forward`, `TurnRate`, `IsMoving`, `IsAlive`, `AttackTrigger` and `PainTrigger`. The clips are idle, walk, run, the walk and run turns, jump, attack, pain and death: there's no peck. The attack clip (1 s) is a flapping lunge, and fires two `PlaySound` events.
- **Bones** used for sitting: `LeftLeg1` and `RightLeg1`, under `Hips`.
- **Textures:** the wire material tiles at 8 repeats per metre. In `ChickenCoopMods`, the weathered plank is at u 0.00–0.56, v 0.22–0.27, and the rusty corrugated sheet at u 0.00–0.65, v 0.12–0.21. In `ChickenCoop`, the straw patch is at u 0.27–0.53, v 0.27–0.40.
- **Sound:** vanilla `chickenstress` has a `Noise` entry, which `Audio.Manager` passes to the AI director. Our copy leaves it out.

## Decisions

- **The run is built in code, not in an asset bundle.** Using the coop's own materials matches the vanilla run exactly, and there's no bundle to build or ship. The catch is that the UV regions above depend on the vanilla textures staying the same.
- **The chickens reuse the vanilla prefab,** so there's no chicken art to make or ship.
- **Polling, not more patches.** One patch and a twice-a-second check survive game updates better than patching every slot change.

## Open questions

- Does the peck made in code look right?
- Do the sitting chickens look right with the legs shrunk, or do they need a real sitting pose?
- Are 20 feed and 1 feed the right steps for the pile?
- Is one squawk every 25–60 s too much?
- Is 60 m the right distance to show chickens?
