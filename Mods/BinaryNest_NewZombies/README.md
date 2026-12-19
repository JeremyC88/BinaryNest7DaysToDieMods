# Glassback playtest

Built against the NestPack installation of 7 Days to Die V3.4.0 (b10). This is a DLL mod. Start the game with Easy Anti-Cheat off. Use a single-player test world.

Press F1 and enter `se 0 zombieBNGlassback 1` to spawn one near you. Alternatively, enter `dm`, close the console and open F6. Search for Glassback. Spawn a Janitor with `se 0 zombieJanitor 1` for comparison.

Glassback inherits the Janitor's health, AI, attack controller and outgoing damage. He is absent from natural spawn groups. The custom mesh has a single detail level and no separate severed sleeve models.

## Shell test

1. Fire a low-damage pistol at the torso. The intact shell has 60 physical armour on all body parts. Vanilla armour penetration still applies. Compare against a Janitor using the same weapon and ammunition.
2. Land a damaging hit with a wooden club. A weapon with the `blunt` tag bypasses the armour on the first hit. The glass briefly flashes, then shows pale fractures. The six-second opening applies to all attackers. Shoot the torso again during that window.
3. Hit again with the club before the six seconds are up. The timer should restart. Once the final opening expires, the plates return to dark green and armour returns. A broken shell stays broken on a corpse.
4. With High Tech Weapons installed, check the Seismic Hammer's area Crack (10 seconds) and Rocket Hammer's direct Crack (15 seconds). A shorter overlapping opening should never cancel a longer one. High Tech Weapons is optional.

The check uses item tags, so vanilla bare hands and some tools also qualify. Armour applies to physical damage handled by the game's armour calculation. The shell does not add elemental resistance.

Look for `[BinaryNest.NewZombies]` in the game log to confirm loading and attachment. The animation test uses Unity Editor with the game bundles. Live damage, ragdolls, dismemberment and multiplayer need playtesting.

## Development

- The XML selects a subclass of EntityZombie. Its PostInit attaches a skinned mesh to the Mechanic skeleton and dyes the workwear on that instance. The animation component applies the spine offset after the controller and restores it before the next evaluation.
- The host applies `buffBNGlassbackFracture` after a damaging blunt hit. Keep the three buff names in `Config/entityclasses.xml` and `EntityGlassback.ShellCracked` in sync. Change the normal window in `Config/buffs.xml`. The two hammer durations belong to High Tech Weapons.
- The DLL embeds only the procedural accessories, their skin binding, a colour palette and the workwear selection mask. The game supplies its own body, textures, materials and animation clips.
- See the [Blender build and animation checks](../../art/drafts/new-zombies/README.md) to rebuild the attachments. Rebuild the DLL with `dotnet build src/BinaryNest.NewZombies -c Release` from the repository root.
