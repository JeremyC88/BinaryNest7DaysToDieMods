# Survivor Trophies

**Status:** Idea

## Summary

Adds small collectable trophies that players earn in game and can show off in their base. Every trophy shares the same look: a solid, gold-looking base with a name plate, topped by a small design that shows what it was earned for. The first set matches the rows in the vanilla **Challenges** window, so finishing a row such as Farmer, Hunter or Zombie Slayer gives you its trophy as well as the vanilla reward. Two new pieces of furniture hold them: a **trophy cabinet** with glass doors and several shelves, and a **single display shelf** that mounts on a wall.

## Goals

- Give players a lasting, visible reminder of what they've done in a world.
- Make a base feel personal, with a trophy wall that grows over a playthrough.
- Keep every trophy instantly recognisable as part of one set, so a full cabinet looks tidy and complete.
- Give the Challenges window a reward that lasts, after the vanilla XP and books are spent.
- Leave room for later trophies from other mods, such as bosses or Wasteland Relics.

## How it fits with vanilla

Checked against the V3 game files.

- **Challenges are grouped into rows.** `challenges.xml` has four categories: Basics, Advanced, Biome Progression and Twitch. Each category has groups of about ten challenges, and each group is a row in the Challenges window, such as Farmer or Zombie Slayer. Finishing a row runs its `reward_event`.
- **Row rewards are quests.** Each `reward_event` in `gameevents.xml` adds a hidden quest, such as `challengegroup_reward_farmer` in `quests.xml`, which gives XP and a choice of loot. A trophy can be added to each of these quests as an extra `<reward type="Item">`, with an XPath patch and no code.
- **Vanilla already has a trophy.** `trophy` and `trophyOffset` in `blocks.xml` are a brass decoration found in POIs, which scraps into brass. Our trophies should look clearly different, so they aren't mistaken for it.
- **Vanilla shelves don't show their contents.** The store shelves (`cntStoreShelf...`) are loot containers with goods baked into the model, like the gun racks. A cabinet that shows the trophies placed in it needs C#, the same problem as [Armour and Weapon Stands](../display-stands/idea.md).

## Trophies

### The shared look

- **Base:** the same solid, gold-looking base on every trophy: a stepped plinth with a polished finish.
- **Name plate:** a small plate on the front of the base. Maybe engraved with the row's name, or just a symbol if text is too small to read.
- **Design on top:** a small figure or symbol for what it represents, sitting on the base. The same size on every trophy, so they line up on a shelf.
- **Small:** a trophy is about the size of a vanilla trophy or smaller, so several fit on one shelf.
- **Icons:** each trophy's inventory icon is a render of the trophy, so the set looks consistent in the backpack too.

### First set: the Challenges rows

One trophy for each row in the Basics, Advanced and Biome Progression categories: 16 trophies. Designs are first ideas.

| Category | Row | Design idea |
| --- | --- | --- |
| Basics | Basics of Survival | A stone axe crossed with a wooden club |
| | Homesteading | A small cabin, or a land claim block |
| | Advanced Survival | A campfire with a cooking pot |
| | Crafting | A workbench with an anvil |
| | Traders / Quests | A trader's coin or handshake |
| | Harvesting | A wrench and pipe |
| Advanced | Gathering | A pickaxe on a pile of ore |
| | Farmer | A corn cob, or a sprouting plant |
| | Healer | A medical cross or first aid kit |
| | Survivor | A blood moon |
| | Hunter | A bear or deer head |
| | Zombie Slayer | A zombie hand, or a skull |
| Biome Progression | Burnt Survival | A charred tree |
| | Desert Survival | A cactus |
| | Snow Survival | A snowflake or pine tree |
| | Wasteland Survival | A radiation symbol |

The Twitch rows and the Weekly challenges don't get trophies.

### Later sets

Not planned yet, just ideas for what else could be a trophy:

- Surviving a blood moon at milestones, such as day 7, 28 and 70.
- Killing each boss from [New Zombie Types](../new-zombies/idea.md), or clearing a [Boss POI](../boss-pois/idea.md).
- Crafting your first [Wasteland Relic](../wasteland-relics/idea.md).
- Reaching the top tier of a skill.
- A trophy for completing a whole category in the Challenges window, such as every Basics row.

## Display furniture

### Trophy cabinet

- A free-standing cabinet with glass doors and a few shelves, roughly two blocks tall.
- Holds a fixed number of trophies, one slot per spot on the shelves. Maybe 12 to 16, so one cabinet can hold the whole first set.
- Each trophy placed in it shows on its shelf, through the glass. Empty spots show nothing.
- Maybe a soft light inside, like a museum case.

### Single display shelf

- A small shelf that mounts on a wall, holding a few trophies, maybe 3 or 4.
- For players who want trophies around the base rather than all in one place.
- Shows the trophies placed on it, the same as the cabinet.

### How they're used

- Open the cabinet or shelf to put trophies in and take them out, like a small box. Only trophies fit.
- Trophies can probably also be placed on their own as blocks, on any surface, like the vanilla trophy.

## Balance rules

- **Decoration only.** Trophies give no buffs, XP or stats. They're a reminder, not a reward to chase for power.
- **One of each per player.** You get a trophy once, when you finish its row. They can't be crafted, and traders don't sell them.
- **Can't be scrapped for gold.** They're gold-looking, not gold, so they can't be turned into a valuable resource. Scrapping gives a little brass at most, or nothing.
- **The furniture is cheap,** from wood, glass and a little scrap metal, like other decoration.

## Out of scope

- Changing the vanilla challenges, their rows or their vanilla rewards.
- Achievements outside the game, such as Steam achievements.
- Trophies for Twitch integration.
- Changing the vanilla `trophy` decoration in POIs.

## Inspiration

- Trophy cabinets in sports clubs and school halls.
- Collectable figurines and trophies in other survival and life-sim games.
- The vanilla Challenges window, which already sorts what a player has done into neat rows.

## Mod structure

- **`BinaryNest_Trophies`:** the trophies, the cabinet and shelf, recipes, models and the C# (Harmony) code that shows trophies in the furniture. EAC must be off. Follow the [C# modding guide](../../guides/csharp-modding.md).
- `blocks.xml`: each trophy as a placeable block, and the cabinet and shelf.
- `quests.xml`: an extra item reward on each `challengegroup_reward_...` quest.
- `recipes.xml`: recipes for the cabinet and shelf only.
- `Localization.txt`: trophy names and descriptions, such as "Awarded for completing the Farmer challenges".
- **Code:** places each trophy's model at its spot in the cabinet or on the shelf. This is close to what [Armour and Weapon Stands](../display-stands/idea.md) needs for weapons, so the two mods could share the approach, or the code.
- **Assets:** one shared base model, one top design per trophy, the cabinet and shelf models with named mount points, and an icon per trophy. Follow the [art guide](../../guides/art-guide.md).

## Open questions

- Is the design on top gold too, so the whole trophy is one colour, or a different finish, such as silver or painted, so the designs stand out?
- Should each category have a small mark of its own, such as a coloured plate, or should every trophy match exactly?
- Is engraved text on the name plate readable at that size, or should the plate show a symbol?
- In multiplayer, does each player get their own trophy for a row? Can trophies be traded or given to other players?
- What happens to a row that a player finished before the mod was installed? Could a console command or a check on load hand out the missing trophies?
- Should the cabinet and shelf be containers you open, or should trophies go on with a single press?
- Should trophies also be placeable as blocks on their own, or only inside the furniture?
- How many trophies does the cabinet hold, and how many does the shelf hold?
- Should this be part of [Armour and Weapon Stands](../display-stands/idea.md), since both show items on furniture, or stay its own mod?
