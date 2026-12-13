# Visible Coop Chickens v0.1: Testing

How to test [Visible Coop Chickens](../idea.md) v0.1, and the results so far. The [spec](spec.md) has the details, and the [roadmap](../roadmap.md) has the task checklist. The mod is in [`Mods/BinaryNest_CoopChickens`](../../../../Mods/BinaryNest_CoopChickens/README.md).

**Results so far (13 December 2026):**

- **First run in game:** the wide run showed, but no chickens. The distance check compared the player's game position with the coop's Unity position, which the game shifts by `Origin.position`, so the chickens counted as more than 60 m away. Fixed (squawks had the same bug).
- **Second run:** the chickens showed, but walking on the spot and flapping (the vanilla attack animation, used as a peck) looked weird. Changed to standing in the idle animation and pecking now and then, with the peck made in code.
- **Third run:** the pecking worked, but every chicken pecked at the same moment, and pecking on the ramp made little sense. The timings now use the mod's own random numbers, each chicken pecks at its own speed and depth, and the ramp chicken just stands.
- **Fourth run:** the chickens were even more in step. The idle animation has head movements of its own, and starting each chicken at a different point with `Animator.Update` before its first frame did nothing. Each now starts the idle with `Animator.Play` at a random point, at its own speed. Not yet rerun.

Checked outside the game:

- The DLL builds against V3.4.0 (b10) with no errors or warnings.
- The `blocks.xml` XPath finds `ModTransformEnableNames` on `cntChickenCoop` (vanilla value `2,3,1`), and the `sounds.xml` append targets `/Sounds`.
- The spot positions, run size and feed pile position are converted from the Blender previews, which were measured against the real coop and chicken models.

Things most likely to need fixing in game, because they can only be checked there:

- Whether the stripped vanilla chicken animates with no errors in the log.
- The chickens' heights, especially on the ramp and the two roofs.
- Whether the wide run's texture regions (plank, corrugated sheet) and the feed pile's straw land on the right part of the coop's textures.
- Whether the wire looks the same as vanilla's.

## Setup

1. Close the game, then run the deploy script from the repo root:

   ```powershell
   powershell -NoProfile -File tools/deploy-mods.ps1
   ```

2. Start the game with **EAC off**, and make a new creative world, or load a test save.
3. Give yourself a chicken coop, a Chicken Run, a Nesting Box, chicken feed and domesticated chickens from the creative menu.
4. Open the console (`F1`) and check there are no `BinaryNest.CoopChickens` warnings or errors after loading.

## A. Chickens appear (phase 1)

- [ ] Place a coop. No chickens show.
- [ ] Put in 1, 2, then 3 chickens. One more appears each time, within half a second, at spots 1, 2 and 3 (ramp, feed pile, front right).
- [ ] Install the Nesting Box and put in chickens 4 to 6. They appear on the playhouse roof ridge, front left, and the Nesting Box roof.
- [ ] Take chickens out. The last ones disappear first.
- [ ] Chickens are smaller than wild chickens, about knee height.
- [ ] Feet touch the ground and the ramp, and nothing floats or sinks.
- [ ] Rotate the coop when placing it (all four ways). The chickens stay in the same places relative to the coop.
- [ ] Walk more than 60 m away. The chickens disappear, and come back when you return.
- [ ] Wild chickens count too.

## B. Animation (phase 2)

- [ ] The chickens at the feed pile, front right and front left stand still and peck now and then, each at different times and speeds. They don't walk or flap.
- [ ] The chicken on the ramp just stands, and never pecks.
- [ ] A peck looks like a peck: the body and head dip down and come back up, and the feet stay put.
- [ ] Roof chickens sit, with no legs showing, and turn now and then.
- [ ] No "AnimationEvent has no receiver" messages in the log.
- [ ] You can't hit, pick up or harvest the chickens, and they don't block you.

## C. The wide run and the feed pile (phase 3)

- [ ] Without the Chicken Run, there's no run.
- [ ] Install the Chicken Run. The wide run appears and the vanilla run doesn't.
- [ ] The run fits the footprint: it doesn't poke through blocks placed next to the coop.
- [ ] The wire looks like vanilla's chicken wire, from both sides and from above.
- [ ] The posts and rails look like weathered planks, and the skirt like corrugated sheet. Note any wrong-looking texture.
- [ ] Remove the run. It disappears.
- [ ] From far away, the run fades out with the coop rather than floating on its own.
- [ ] Put in 20 or more feed. A full feed pile shows in front of the feeder, looking like straw.
- [ ] Take the feed down to 1 to 19. The pile gets smaller.
- [ ] Take all the feed out. The pile disappears.

## D. Stress and squawks (phase 4)

- [ ] With chickens and no feed, the chickens stop pecking and just stand.
- [ ] Standing within 16 m, you hear a squawk every 25 to 60 seconds. Further away, none.
- [ ] Nearby sleeping zombies don't wake from the squawks.
- [ ] Add feed. The chickens calm down and the squawks stop.

## E. Multiplayer, many coops, and saves (phase 5)

### Dedicated server

- [ ] On a dedicated server with a client connected, the client sees the right number of chickens, the run and the pile, and changes show within a second or two.
- [ ] The server log has no errors from the mod.

### Many coops

- [ ] Place 10 coops with 6 chickens each. The frame rate doesn't drop noticeably.

### Adding to an existing save

- [ ] Load a save with coops in it. Their chickens, run and pile appear.

### Removing from a save

- [ ] Remove the mod and load the save. The vanilla run is back and nothing is broken.

## Acceptance checklist

- [ ] Tests A to E pass
- [ ] No errors or warnings from the mod in the log
- [ ] The open questions in the spec are answered
