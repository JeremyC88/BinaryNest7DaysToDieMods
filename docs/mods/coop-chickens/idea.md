# Visible Coop Chickens

**Status:** Built, being tested (v0.1). See the [roadmap](roadmap.md)

## Summary

A small mod that shows the chickens in your chicken coop. Each chicken in the coop's chicken slots appears outside the coop. The chickens are animated: they stand about and peck at the ground now and then. Most stand in front of the coop, inside the Chicken Run when it's installed, which is rebuilt wider so they have room. With the Nesting Box, two of them sit up on the roofs. A pile of spilled feed by the coop's feeder shows roughly how much feed is left. When the feed runs out, the chickens get stressed and squawk now and then.

## Goals

- Make the coop feel like a living part of the base, not a box with slots.
- Show at a glance how many chickens a coop has, and whether it needs feed, without opening it.
- Change nothing about how the coop works: the same slots, feed, outputs and mods.
- Make the Chicken Run look like somewhere chickens actually live.
- Work on coops that are already placed in a world.

## How it should work

### Chickens

- **One chicken per slot:** the number of chickens shown matches the number of chickens in the coop's chicken slots. Taking one out or putting one in updates the coop straight away.
- **Up to 6:** the coop has 3 chicken slots, or 6 with the Nesting Box, so it can show up to 6 chickens.
- **Always shown:** chickens show with or without the Chicken Run, and with or without feed.
- **Where they stand:** each chicken has its own spot inside the coop's footprint. See the [layout](#layout). Up to four are on the ground at the front of the coop, and with the Nesting Box two more sit on the roofs: one on the playhouse roof and one on the Nesting Box. The spots are the same with or without the run; the run just fences in the ground ones.
- **Animated:** the chickens on the ground stand in their idle animation and peck at the ground now and then. They don't walk about: in the first in-game test, walking on the spot and flapping looked wrong. The roof chickens just sit.
- **A bit smaller than vanilla chickens:** the vanilla chicken prefab scales its model up by 1.4, so a chicken is about 0.65 m long. The coop's chickens are shown smaller, closer to a real hen, so the run and the roofs feel less crowded. Not previewed yet: the previews still use the vanilla size.
- **Part of the coop, not real animals:** they can't be killed, picked up or harvested, and zombies ignore them.
- **Multiplayer:** everyone sees the same number of chickens.

### Feed

- **Feed marker:** a pile of spilled feed at the foot of the coop's feeder barrel, sized by how much feed is in the coop: a full pile, a thin scattering when it's running low, and nothing when it's empty. The player can see it without opening the coop.
- **Stressed chickens:** when the coop is out of feed, the chickens stop pecking, as there's nothing to eat. Now and then one squawks, using the vanilla chicken stress sounds.
- **Squawks stay quiet in gameplay terms:** they're only heard nearby, with a long random gap between them, and never attract zombies or count as noise for stealth.

## Layout

Worked out from the vanilla coop model and chicken. Both were taken from the V3 game files and placed in Blender at their real sizes, with the coop's footprint marked. The previews, and the scripts that make them, are in [art/drafts/coop-chickens](../../../art/drafts/coop-chickens/).

### What's there now

- **The coop takes 3 × 2 × 2 blocks** (3 wide, 2 high, 2 deep). The model doesn't fill it: the playhouse is in the middle, with a slatted lean-to on its left and the Nesting Box on its right.
- **The front of the coop has a ramp up to the door, and a feeder barrel.** These are part of the coop itself, not a mod.
- **The vanilla Chicken Run is a wire box about 1.5 m wide, 1 m deep and 1.3 m tall,** fencing in just the ramp and the feeder. It's in the middle of the front, so the front corners of the footprint are empty.
- **A vanilla chicken is about 0.65 m long, 0.32 m wide and 0.65 m tall.** Six of them don't fit in the vanilla run next to the ramp and feeder: they overlap each other and poke through the wire.

| The problem: six chickens in the vanilla run | |
| --- | --- |
| ![Six chickens in the vanilla run](../../../art/drafts/coop-chickens/previews/01-vanilla-run-6-chickens.png) | ![Six chickens in the vanilla run, from above](../../../art/drafts/coop-chickens/previews/01-vanilla-run-6-chickens-top.png) |

### Chosen: option A, a wider run in the same footprint

The run is rebuilt to use the whole front of the footprint: about **2.9 m wide and 1 m deep**, from one side of the coop to the other, and about 1 m tall. It still fences in the ramp and the feeder, and it fits next to the slatted lean-to and the Nesting Box. That's roughly twice the floor space. Six chickens could just about fit on the ground, but it looked cramped, so the run holds four and the other two sit on the roofs.

- **The footprint doesn't change,** so coops already placed in a world just get the new run. Option B, a bigger footprint, isn't needed.
- **Options C (a run hanging outside the footprint) and D (a separate run block) are dropped.**

| Wide run, six chickens | From the left |
| --- | --- |
| ![Wide run with six chickens](../../../art/drafts/coop-chickens/previews/04-wide-run-6-chickens.png) | ![Wide run from the left](../../../art/drafts/coop-chickens/previews/04-wide-run-6-chickens-left.png) |

The run in these previews is a stand-in made from boxes, for size only. The real one should look like the vanilla run, scrappy metal and chicken wire, just wider.

### Chicken spots

The yellow lines are the footprint and the block edges. Spots 1 to 3 are used by the 3 basic slots, and spots 4 to 6 are added by the Nesting Box.

![Plan view of the wide run with numbered spots](../../../art/drafts/coop-chickens/previews/05-wide-run-plan.png)

| Spot | Where | Doing |
| --- | --- | --- |
| 1 | On the ramp, coming down from the door | Standing |
| 2 | In front of the feeder | Pecking at spilled feed |
| 3 | Front right | Pecking |
| 4 | On the ridge of the playhouse roof | Sitting |
| 5 | Front left | Pecking |
| 6 | On the Nesting Box roof | Sitting |

- **Spot 6 only exists with the Nesting Box,** which is also what unlocks the slots for spots 4 to 6, so it's always there when it's needed.
- **The ridge chicken just fits under the footprint's 2 block height:** the ridge is about 1.47 m up, and the sitting chicken is about 0.5 m tall.

| No run, 3 chickens | No run, 6 chickens |
| --- | --- |
| ![No run, three chickens](../../../art/drafts/coop-chickens/previews/02-no-run-3-chickens.png) | ![No run, six chickens with the Nesting Box](../../../art/drafts/coop-chickens/previews/03-no-run-6-chickens.png) |

## Out of scope

- Chickens as real animals that walk around, follow paths or can be attacked.
- Changing what the coop makes, its feed costs or its mods.
- Changing the coop's footprint.
- Other animals.

## Ideas for later

Not planned, just worth remembering:

- Chickens go inside the coop at night or in the rain.
- Chicks appear while the coop is breeding a new chicken.
- Wild chickens look different from domesticated ones (vanilla turns wild chickens into domesticated ones as you put them in).
- Ties in with [Animal Companions](../animal-companions/idea.md) if that adds more animals.

## How it fits with vanilla

Checked against the V3 game files and code.

- **The coop is a collector block** (`cntChickenCoop`, `Class="Collector"`). Chickens go in its catalyst slots: one row of 3, plus a second row with the Nesting Box (the Expand mod). Feed goes in its fuel slots, and the coop already tracks when each output is out of feed.
- **The coop model is split into named parts.** The base is always shown. Part `0` is the hanging sign, which the Nesting Box hides. Part `1` is the Nesting Box, part `2` is the lamp, and part `3` is the Chicken Run. The coop's `ModTransformEnableNames` and `ModTransformDisableNames` turn these parts on and off as mods are installed.
- **Placement:** the model sits in a 3 × 2 × 2 multi-block, offset by `ModelOffset="0,.5,-0.45"`, which puts the playhouse towards the back and leaves the front strip for the ramp, the feeder and the run.
- **The vanilla chicken is animated.** Its prefab (`animalBirdChickenPrefab`) has an Animator with idle, walk, turn and attack clips. The attack turned out to be a flapping lunge, not a peck, so the coop's chickens peck by tipping the spine and neck down in code. There's no sitting clip, so the roof chickens need a sitting pose or a short animation of our own. In the previews, the sitting pose just tucks the legs up into the body.
- **Vanilla has chicken stress sounds** (`chickenstress`, `chickenstressmax`) from carrying wild chickens, which the stressed chickens can reuse.
- **The chicken count and feed are saved with the coop** and sent to other players, so multiplayer should only need the visuals updating when the slots change.

## Mod structure

- **Code (C#, Harmony),** so EAC must be off, like our other code mods:
  - When a coop's model is set up or its slots change, add or remove chickens to match the chicken slots, at the spots above. Each one is a copy of the vanilla chicken prefab, with its physics and entity parts stripped off, standing in the idle animation and pecking now and then, or sitting on the roof spots.
  - Show the wide run instead of vanilla part `3` when the Chicken Run is installed.
  - Size the feed pile by the feed in the coop, switch the chickens to stressed when it's empty, and play the occasional squawk.
  - Only animate chickens near the player, so a base with many coops stays cheap.
- `blocks.xml`: stop the vanilla run part showing (the Chicken Run's entry in `ModTransformEnableNames`), so the code can show the wide run instead. The coop keeps its vanilla model.
- **Assets:** the wide run and the feed pile, made in Blender to match the coop's scrappy look, in our asset bundle. The chickens reuse the vanilla model, so there's no new chicken model, just possibly a sitting pose or animation.

## Open questions

- How much smaller should the chickens be? A starting point is the model's own size (scale 1.0), about 0.46 m long. The coop doorway is a free spot if one is still needed.
- Is a still sitting pose enough for the roof chickens, or do they need a small animation of their own?
- Does the wide run look right in game next to the Nesting Box and the lean-to? The previews say it fits, but it needs a check from the player's height.
- ~~How lively should the chickens be?~~ Just standing and pecking now and then.
- How many feed pile sizes, and how much feed counts as "low"?
- How often should a stressed chicken squawk, and how far away can it be heard?
- Can the vanilla chicken prefab be loaded and animated without its entity scripts? This is the first thing to prove in code.
- ~~Is the attack clip a good peck?~~ No, it's a flapping lunge. Pecking is made in code.
