// Zombie poster text and layout, for New Zombie Types. Edit this file to
// change what the zombie posters say.
//
// Art is loaded from art/zombies/<slug>.png (or .jpg or .webp), where the slug
// is the zombie's name in lower case with dashes, e.g. "The Monolith" ->
// art/zombies/the-monolith.png. Set `art` on a card to use a different name.
// The art is expected to be portrait, like the zombie concept prompts make.
//
// Poster fields:
//   accentWord  the yellow first word of the title
//   heading     the rest of the title
//   tag         the small label on each card, unless a card has its own
//   footer      the two lines at the bottom
//
// Card fields:
//   name, desc, accent and art work like the weapon posters.
//   boss    true for a boss (red border)

const ZOMBIE_FOOTER = ["New Zombie Types is still being designed", "Names and abilities may change"];

const ZOMBIE_POSTERS = [
  {
    id: "zombies-fused", accentWord: "New", heading: "Fused Zombies", tag: "Fused",
    subtitle: "A tier above Infernal, with Trinitite fused into their bodies and 35% more health",
    footer: ZOMBIE_FOOTER,
    rows: [[
      { name: "Slim", art: "fused-slim", accent: "#5fbf8f",
        desc: "The lightest build, with about 2,200 health." },
      { name: "Normal", art: "fused-normal", accent: "#5fbf8f",
        desc: "An average build, with about 2,300 health." },
    ], [
      { name: "Strong", art: "fused-strong", accent: "#5fbf8f",
        desc: "A heavy build, with about 3,400 health." },
      { name: "Tough", art: "fused-tough", accent: "#5fbf8f",
        desc: "The biggest build, with about 4,000 health." },
    ]],
  },
  {
    id: "zombies-specials", accentWord: "New", heading: "Special Zombies", tag: "Special",
    subtitle: "Each one needs a different answer, so pick the right weapon",
    footer: ZOMBIE_FOOTER,
    rows: [[
      { name: "Glassback", accent: "#7f9a52",
        desc: "A shell of fused Trinitite resists everything but blunt weapons. Crack it and everyone does full damage." },
      { name: "Knitter", accent: "#e3a6b4",
        desc: "Stitches its own wounds closed. Block its healing before it recovers." },
      { name: "Skitters", accent: "#a8a49c",
        desc: "A small, fast pack. Weak alone, dangerous together." },
    ], [
      { name: "Bulwark", accent: "#c8662f",
        desc: "About 5,000 health, and hard to knock down, stun or slow." },
      { name: "Lunger", accent: "#cfe3ea",
        desc: "Leaps at you from a distance. Pin it down before it jumps." },
      { name: "Lobber", accent: "#c3d43a",
        desc: "Slow, but throws pools of radiation from up to 40 metres away." },
    ]],
  },
  {
    id: "zombies-specials-2", accentWord: "More", heading: "Special Zombies", tag: "Special",
    subtitle: "Five more specials, each with its own weakness",
    footer: ZOMBIE_FOOTER,
    rows: [[
      { name: "Shepherd", accent: "#b59ce0",
        desc: "Frail, but makes the zombies around it stronger. Take it out first." },
      { name: "Livewire", accent: "#8fd0ff",
        desc: "Shocks anyone who hits it with a melee weapon." },
      { name: "Powderkeg", accent: "#f0812e",
        desc: "Explodes when it's badly hurt, and takes double damage from explosions." },
    ], [
      { name: "Hollow", accent: "#9a8f86",
        desc: "There's nothing left inside its head, so headshots do less damage." },
      { name: "Listener", accent: "#e6e1d3",
        desc: "Nearly blind, but it hears everything. Stay quiet." },
    ]],
  },
  {
    id: "zombies-bosses", accentWord: "New", heading: "Boss Zombies", tag: "Boss",
    subtitle: "Rare, tough fights with guaranteed loot, and relic fragments with Wasteland Relics",
    footer: ZOMBIE_FOOTER,
    rows: [
      [{ name: "The Monolith", boss: true,
        desc: "A huge Glassback whose shell grows back as it takes damage. Crack it again each time, or use armour piercing." }],
      [{ name: "The Matriarch", boss: true,
        desc: "Calls wave after wave of Skitters. Clear them while you keep damaging her." }],
      [{ name: "The Warden", boss: true,
        desc: "Makes nearby zombies stronger and shocks anyone who hits it in melee. Disrupt it, or fight from range." }],
    ],
  },
  {
    id: "zombies-later", accentWord: "Future", heading: "Zombie Ideas", tag: "Idea",
    subtitle: "Planned for later. They need new models, animations or code",
    footer: ZOMBIE_FOOTER,
    rows: [
      [{ name: "Splitter", accent: "#a8a49c",
        desc: "Bursts into a pack of Skitters when it dies." }],
      [{ name: "Shieldbearer", accent: "#7d9cc0",
        desc: "Blocks attacks from the front. Flank it or knock it off balance." }],
      [{ name: "Burrower", accent: "#a5845c",
        desc: "Digs under your defences and comes up beside you." }],
    ],
  },
];
