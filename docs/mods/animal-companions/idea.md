# Animal Companions

**Status:** Idea

## Summary

Buy an animal from a trader and take it with you. The first companion is a dog that follows you or stays put, and helps in fights you've already started. It's paid for with **Old Cash**, the paper money that's nearly worthless in vanilla, not Duke's Casino Tokens. If the dog falls in battle it isn't gone for good: you get it back at your bedroll.

## Goals

- Give solo players some company, and groups a bit more personality.
- Add a companion that helps in a fight without doing the fighting for you.
- Never punish the player for bringing it. It doesn't wake zombies, start fights or ruin a stealth run.
- Give Old Cash a proper use, so it's worth picking up.
- Build a companion system that more animals can be added to later.

## How it should work

### Buying a companion

- You buy the dog by talking to a trader, as a new option in the conversation.
- The price is in Old Cash only. It should take some saving up, but be within reach in the early to mid game.
- You can have one companion at a time.

### Commands

Two basic commands to start with:

| Command | What the dog does |
| --- | --- |
| **Follow** | Keeps close to you, and catches up if it gets stuck or left behind |
| **Stay** | Waits where it is until you tell it to follow |

### Fighting

- **It only attacks zombies that you've woken.** Sleeping zombies are ignored, even when the dog walks right past them.
- **It never wakes zombies itself.** Its footsteps, barks and bites don't disturb sleepers.
- **Damage is small and grows with your player level.** The dog should finish off a weakened zombie or keep one busy, not clear a POI.
- It can't hurt you, other players or their companions, and you can't hurt it by accident.

### Health and falling in battle

- The dog has its own health, separate from yours.
- When its health runs out it falls, and you can **respawn it at your bedroll**. You never need to buy the same dog twice.

## Versions

Rough plan until there's a [roadmap](../README.md#document-types):

1. **v0.1.0, the companion system and one dog:** buying it with Old Cash, follow and stay, fighting by the rules above, damage that scales with player level, its own health, and respawning at the bedroll. One dog, with no choice of breed.
2. **Later, more animals:** other dogs and other kinds of animal, each with something different to offer.
3. **Later, more to do with them:** see [Ideas for later](#ideas-for-later).

## Out of scope for v0.1.0

- More than one kind of companion, or more than one at a time.
- Commands beyond follow and stay.
- Feeding, training, breeding, armour and carrying items.

## Ideas for later

Not planned, just worth remembering:

- Naming your companion, and choosing its coat or collar.
- More commands, such as attack this, or come back.
- Feeding it to heal it, which could tie in with [Expanded Cooking](../expanded-cooking/idea.md).
- Companions that carry items, sniff out loot or warn you about nearby zombies.
- Skills or a perk that improve companions.

## How it fits with vanilla

Checked against the V3 game files and code.

- **Old Cash** (`oldCash`) is already a common find in loot and stacks to 10,000. Vanilla describes it as mostly valued for being made of paper.
- **Traders use one currency for everything.** It's set once for the whole game (`currency_item` in `traders.xml`), so the dog can't simply be a normal item in the trader's window with an Old Cash price. A dialog option that takes the cash and gives the dog avoids that.
- **The Junk Drone is the closest match.** It's an owned companion that already has Follow and Stay orders, shows up in the companion list on screen and is saved with its owner. It flies and has its own inventory and weapons, so the dog would borrow the approach, not the whole class.
- **Vanilla dogs are zombie dogs.** There are also wolves and coyotes, but no healthy, friendly dog. A wolf can stand in while the system is built.
- **Wolves attack anything nearby.** The normal animal targeting looks for the nearest enemy, which would break the "only zombies you've woken" rule. The dog needs its own targeting.
- **The game knows which zombies are asleep,** so the dog can check that before it picks a target.

## Game systems involved

- **Code (C#, Harmony):** this mod can't be XML only. It needs a companion entity, its targeting rules, the trader purchase and the bedroll respawn, so EAC must be off, like our other code mods.
- `entityclasses.xml`: the dog's model, health, sounds and movement.
- `dialogs.xml`: the trader option. The game lets mods add their own dialog actions and requirements in code.
- `items.xml`: its bite, and maybe an item or whistle to call it.
- `progression.xml` or code: damage that scales with player level.
- **XUi:** the commands, and its health on screen.
- **Saving and multiplayer:** who owns the dog, its orders, its health and whether it's down.
- `Localization.csv`: names, commands and trader lines.
- **Assets:** a dog model with walk, run, sit, attack, hurt and death animations. This is the biggest art job of any mod so far, because our other models aren't animated characters.

## Open questions

**Buying**

- Do all five traders sell the dog, only one of them, or a new animal trader?
- What should it cost, and does it need a trader quest tier or player level first?

**Fighting**

- What counts as "woken by the player"? Wandering zombies, screamers and blood moon hordes were never asleep. The simplest rule is that the dog attacks any awake zombie that's hunting you or that you've hit.
- In a group, does it help with zombies that a teammate has woken?
- Do zombies attack the dog, or ignore it and go for the player? If they attack it, it can pull them off you, which is a strong effect.
- Does it fight hostile animals and bandits too?
- How does it heal: over time, with food, or only by respawning?

**Falling and respawning**

- Does it come back by itself after a wait, or do you call it back at the bedroll? Is there a cost or a cooldown?
- What happens if you don't have a bedroll placed?
- What happens to the dog when the player dies?

**Everything else**

- How are commands given: pressing E on the dog, a radial menu, a key or a whistle item?
- What does it do when you get on a vehicle, climb a ladder or log out?
- Can it open doors, or does it catch up by teleporting when you're not looking?
- Where does the dog model come from: made from scratch, or a licensed asset with animations included?
