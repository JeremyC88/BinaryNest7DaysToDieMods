# Visible Coop Chickens

**Status:** Idea

## Summary

A small mod that shows the chickens in your chicken coop. For each chicken in the coop's chicken slots, a chicken appears outside the coop, pecking about. With the Chicken Run installed, they're inside the run. It works like the vanilla workstation mods, which already change the coop's model when you install the lamp, the run or the nesting box.

## Goals

- Make the coop feel like a living part of the base, not a box with slots.
- Show at a glance how many chickens a coop has, without opening it.
- Change nothing about how the coop works: the same slots, feed, outputs and mods.
- Make the Chicken Run look like somewhere chickens actually live.

## How it should work

- **One chicken per slot:** the number of chickens shown matches the number of chickens in the coop's chicken slots. Taking one out or putting one in updates the coop straight away.
- **Up to 6:** the coop has 3 chicken slots, or 6 with the Nesting Box, so it can show up to 6 chickens.
- **Where they stand:**
  - With no Chicken Run, the chickens stand around just outside the coop.
  - With the Chicken Run installed, they're inside the run.
- **Part of the model, not real animals:** the chickens are part of the coop's model, like the vanilla mod parts. They can't wander off, be killed or be picked up, and zombies ignore them. Ideally they have a simple idle animation, such as pecking and turning.
- **Multiplayer:** everyone sees the same number of chickens.

## The Chicken Run problem

The vanilla Chicken Run is too small to hold 6 chickens, so the run needs to change. Some ways to deal with it:

| Option | How it works | Downsides |
| --- | --- | --- |
| **A. A bigger run in the same footprint** | Rebuild the run so it uses more of the coop's space, and fit the chickens in tightly | May still be too small for 6 chickens; needs a new coop model |
| **B. A bigger coop footprint** | Make the whole coop block bigger, so the run has room | Coops already placed in a world could overlap blocks next to them. Probably not safe |
| **C. A run that hangs outside the footprint** | The run model sticks out past the block's edges | Clips into walls and other blocks placed next to the coop |
| **D. A separate run block** | A new placeable run (a small fenced pen) that goes next to the coop. When one is touching the coop, the chickens show in it instead | More work, and a new block to craft. The vanilla Chicken Run mod keeps its feed bonus but loses its model |

Needs checking in the coop model first: how big the run really is, and how much space the coop's 3 × 2 × 2 footprint has spare.

## Out of scope

- Chickens as real animals that walk around, follow paths or can be attacked.
- Changing what the coop makes, its feed costs or its mods.
- Other animals.

## Ideas for later

Not planned, just worth remembering:

- Chickens go inside the coop at night or in the rain.
- Chicks appear while the coop is breeding a new chicken.
- Wild chickens look different from domesticated ones (vanilla turns wild chickens into domesticated ones as you put them in).
- Hungry-looking chickens when the coop is out of feed.
- Ties in with [Animal Companions](../animal-companions/idea.md) if that adds more animals.

## How it fits with vanilla

Checked against the V3 game files and code.

- **The coop is a collector block** (`cntChickenCoop`, `Class="Collector"`). Chickens go in its catalyst slots: one row of 3, plus a second row with the Nesting Box (the Expand mod).
- **Mods already swap parts of the model.** The coop's `ModTransformEnableNames` and `ModTransformDisableNames` turn named parts of the model on and off: the lamp shows part `2`, the run shows part `3`, and the nesting box shows part `1` and hides part `0`. Visible chickens can use the same approach: named chicken parts in the model, turned on by how many chickens are in the slots.
- **That part has to be code.** Vanilla only turns parts on and off for installed mods, not for what's in the slots, so counting chickens and showing the right number needs a small Harmony patch.
- **The chicken count is saved with the coop** and sent to other players, so multiplayer should only need the model updating when the slots change.
- **Vanilla already has a chicken model** (`animalBirdChickenPrefab`), which could be a starting point for the chickens in the coop model.

## Mod structure

- **Code (C#, Harmony):** count the chickens in the slots and show the right number, so EAC must be off, like our other code mods.
- `blocks.xml`: point the coop at the new model, and maybe a new run block if option D is chosen.
- **Assets:** a new coop model with up to 6 chickens in it, for both the plain coop and the coop with the run, and a reworked run.

## Open questions

- Which option for the Chicken Run?
- Should the chickens without a run stand outside the coop at all, or only appear once the run is installed?
- Are the chickens animated, or still?
- Do the chickens show even when the coop has no feed?
- Should it work on coops already placed in a world? It should, as long as the footprint doesn't change.
