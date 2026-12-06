// Poster text and layout. Edit this file to change what the posters say.
//
// Each poster has rows of cards. A card's art is loaded from art/<slug>.png
// (or .jpg or .webp), where the slug is its name in lower case with dashes,
// e.g. "FBI Tactical Shotgun" -> art/fbi-tactical-shotgun.png. Set `art` on a card
// to use a different file name.
//
// Card fields:
//   name      the weapon's name
//   relic     true for a Wasteland Relic (yellow border)
//   core      true if it uses a Power Core
//   accent    the colour of the card's edge and tag (High Tech cards only)
//   desc      what it's best at
//   drawback  its trade-off (optional)
//   art       optional file name inside art/
//   model     the weapon's internal name, used for its render on the overview poster
//   short     a one-line summary for the overview poster

// Shown on every Wasteland Relic card. Set it to "" to hide it once the
// Wasteland Relics add-on is released.
const RELIC_NOTE = "Coming in the Wasteland Relics add-on";

const POSTERS = [
  {
    id: "clubs", title: "Clubs",
    rows: [[
      { name: "Skullbreaker", accent: "#c0573f",
        model: "meleeWpnClubT4Skullbreaker", short: "150% more headshot damage",
        desc: "Built for headshots, with 150% more headshot damage.",
        drawback: "Body hits are weak." },
      { name: "Gyro Bat", core: true, accent: "#4fa3a0",
        model: "meleeWpnClubT4GyroBat", short: "Hit streaks speed up your swings",
        desc: "Every hit in a row speeds up your swings and gives stamina back.",
        drawback: "Low damage, and a miss resets the spin." },
    ], [
      { name: "Lights Out", relic: true,
        desc: "A headshot kill stuns every zombie around it." },
    ]],
  },
  {
    id: "sledgehammers", title: "Sledgehammers",
    rows: [[
      { name: "Seismic Hammer", accent: "#7aa6c2",
        model: "meleeWpnSledgeT4SeismicHammer", short: "Knocks down zombies within 3 m",
        desc: "Power attacks knock down and Crack every zombie within 3 metres.",
        drawback: "Weak against single targets, and heavy on stamina." },
      { name: "Rocket Hammer", core: true, accent: "#e07b39",
        model: "meleeWpnSledgeT4RocketHammer", short: "Rocket blows smash armour",
        desc: "A rocket-boosted power attack that smashes through armour and Cracks its target.",
        drawback: "Each power attack leaves you slowed." },
    ], [
      { name: "Aftershock", relic: true,
        desc: "Every shockwave hits again a second later." },
    ]],
  },
  {
    id: "spears", title: "Spears",
    rows: [[
      { name: "Rail Lance", core: true, accent: "#c98b5a",
        model: "meleeWpnSpearT4RailLance", short: "Skewers three zombies in a line",
        desc: "Power attacks drive through up to three zombies in a line.",
        drawback: "Narrow, and heavy on stamina." },
      { name: "Stasis Pike", accent: "#8fc3e0",
        model: "meleeWpnSpearT4StasisPike", short: "Long reach that Anchors zombies",
        desc: "Extra reach. Hits slow zombies and Anchor them in place.",
        drawback: "Low damage, and only one target at a time." },
    ], [
      { name: "Opening Statement", relic: true,
        desc: "The first hit on every zombie does massive damage.",
        drawback: "Later hits on it do less." },
    ]],
  },
  {
    id: "knuckles", title: "Knuckles",
    rows: [[
      { name: "Hydraulic Gauntlets", accent: "#c9893f",
        model: "meleeWpnKnucklesT4HydraulicGauntlets", short: "Stuns, then hits 60% harder",
        desc: "Power attacks stun. Stunned zombies take 60% more damage from your hits.",
        drawback: "Weak until the stun lands." },
      { name: "Reactive Gauntlets", core: true, accent: "#6fb7e8",
        model: "meleeWpnKnucklesT4ReactiveGauntlets", short: "Damage taken powers a knockback",
        desc: "Damage you take charges them up. Release it as a power attack that knocks back the zombies around you.",
        drawback: "Weak without a charge." },
    ], [
      { name: "Glass Jaw", relic: true,
        desc: "The more hurt you are, the harder you hit.",
        drawback: "Healing is weaker while they're equipped." },
    ]],
  },
  {
    id: "batons", title: "Batons",
    rows: [[
      { name: "Arc Baton", accent: "#6fb7e8",
        model: "meleeWpnBatonT4ArcBaton", short: "Charged hits shock a 3 m area",
        desc: "Charged hits shock and Disrupt every zombie within 3 metres.",
        drawback: "Lower damage, and it needs charging." },
      { name: "Overload Rod", core: true, accent: "#e08a3a",
        model: "meleeWpnBatonT4OverloadRod", short: "Every fifth hit does 4× damage",
        desc: "Every fifth hit on the same zombie does four times the damage.",
        drawback: "Poor against groups." },
    ], [
      { name: "Dead Circuit", relic: true,
        desc: "Kill a shocked zombie and the shock jumps to the zombies around it." },
    ]],
  },
  {
    id: "blades", title: "Blades",
    rows: [[
      { name: "Power Scythe", accent: "#a3b16a",
        model: "meleeWpnBladeT4PowerScythe", short: "Wide sweeps through whole groups",
        desc: "Wide, sweeping swings that hit several zombies at once.",
        drawback: "Slow, and heavy on stamina." },
      { name: "Laser Sword", core: true, accent: "#ef8f5a",
        model: "meleeWpnBladeT4LaserSword", short: "Burns, and cuts through some armour",
        desc: "Burns zombies, cuts through some armour, and stops radiated zombies healing.",
        drawback: "No bleeding, it wears out fast, and its light makes you easier to spot." },
    ], [
      { name: "Grave Tithe", relic: true,
        desc: "Every kill heals you.",
        drawback: "Your maximum stamina is lower while it's held." },
    ]],
  },
  {
    id: "bows", title: "Bows & Crossbows",
    rows: [[
      { name: "Torsion Bow", accent: "#7c9a8a",
        model: "gunBowT4TorsionBow", short: "Full draws ignore 40% of armour",
        desc: "A full draw hits very hard and ignores 40% of armour.",
        drawback: "Takes twice as long to draw." },
      { name: "Volley Crossbow", accent: "#9aa35a",
        model: "gunBowT4VolleyCrossbow", short: "Fires three bolts at once",
        desc: "Fires three bolts at once in a spread.",
        drawback: "Uses three bolts per shot, and it's poor at range." },
    ], [
      { name: "Hush", relic: true,
        desc: "A kill while crouched makes your next shot do double damage.",
        drawback: "Standing up loses the bonus." },
      { name: "The Redeemer", relic: true,
        desc: "Drop below 25% health and your next shot does massive damage. If it kills, you get some health back.",
        drawback: "Long cooldown." },
    ]],
  },
  {
    id: "handguns", title: "Handguns",
    rows: [[
      { name: "Coil Pistol", core: true, accent: "#d38b5d",
        model: "gunHandgunT4CoilPistol", short: "Quiet, with 150% headshot damage",
        desc: "70% quieter, and headshots do 150% more damage.",
        drawback: "Slow, six rounds, and weak body shots." },
      { name: "Flechette SMG", accent: "#c0483f",
        model: "gunHandgunT4FlechetteSMG", short: "Every hit makes zombies bleed",
        desc: "Every hit makes zombies bleed.",
        drawback: "Low damage upfront, and it eats ammo." },
    ], [
      { name: "Dead Man's Hand", relic: true,
        desc: "Land five headshots in a row and your next shot is devastating.",
        drawback: "A miss resets the count." },
    ]],
  },
  {
    id: "machine-guns", title: "Machine Guns",
    rows: [[
      { name: "Spool Gun", core: true, accent: "#e07b39",
        model: "gunMGT4SpoolGun", short: "Damage builds during sustained fire",
        desc: "Damage builds up to 60% during sustained fire.",
        drawback: "Starts weak, slows you down and reloads slowly." },
      { name: "Burst Carbine", accent: "#7d9cc0",
        model: "gunMGT4BurstCarbine", short: "Every third burst shot hits double",
        desc: "Stays accurate on the move, and every third shot of a burst does double damage.",
        drawback: "24 rounds, and lower sustained damage." },
    ], [
      { name: "Last Stand", relic: true,
        desc: "Stand your ground: firing while standing still builds damage resistance.",
        drawback: "Moving removes it." },
    ]],
  },
  {
    id: "rifles", title: "Rifles",
    rows: [[
      { name: "Farsight", accent: "#8a9a5b",
        model: "gunRifleT4Farsight", short: "Hits harder the further away",
        desc: "The further away the target, the harder it hits.",
        drawback: "Weak up close." },
      { name: "Judgement", core: true, accent: "#e8dcc0",
        model: "gunRifleT4Judgement", short: "One Trinitite Slug, about 450 damage",
        desc: "One shot of about 450 damage. It only loads Trinitite Slugs.",
        drawback: "One round, and a 4-second reload." },
    ], [
      { name: "The Penetrator", relic: true,
        desc: "Shots go through several zombies and some blocks, with extra headshot damage." },
    ]],
  },
  {
    id: "shotguns", title: "Shotguns",
    rows: [[
      { name: "Scorcher", accent: "#e0673a",
        model: "gunShotgunT4Scorcher", short: "Sets zombies on fire",
        desc: "Sets zombies on fire and stops radiated zombies healing.",
        drawback: "Low impact damage." },
      { name: "FBI Tactical Shotgun", core: true, accent: "#8cc4dc",
        model: "gunShotgunT4FBITacticalShotgun", short: "Knockdowns, plus a grenade barrel",
        desc: "Four shells that knock down zombies within 8 metres, and a grenade barrel for Trinitite Grenade Shells.",
        drawback: "Short range, a slow reload, and grenade shells load one at a time." },
    ], [
      { name: "One Man Army", relic: true,
        desc: "A bigger magazine, a faster reload, and a kill streak that builds a bonus." },
    ]],
  },
  {
    id: "launchers", title: "Launchers",
    rows: [[
      { name: "Hailstorm", core: true, accent: "#7d9cc0",
        model: "gunExplosivesT4Hailstorm", short: "Four small rockets for clearing groups",
        desc: "Holds four small rockets for clearing groups.",
        drawback: "Weak single hits, and it uses lots of ammo." },
      { name: "Tankbuster", core: true, accent: "#9aa35a",
        model: "gunExplosivesT4Tankbuster", short: "One rocket of about 2,000 damage",
        desc: "One rocket of about 2,000 damage.",
        drawback: "Tiny blast, and poor against groups." },
    ], [
      { name: "Final Notice", relic: true,
        desc: "Zombies killed by its rockets explode too.",
        drawback: "You take more blast damage while holding it." },
    ]],
  },
  {
    id: "explosives", title: "Explosives",
    subtitle: "Grenades, mines and charges, crafted in batches at the Prototype Bench",
    rows: [[
      { name: "Nova Grenade", accent: "#d28c3a",
        desc: "About twice the damage of a Contact Grenade, in a 6-metre blast." },
      { name: "Stasis Grenade", accent: "#8cc4dc",
        desc: "Slows everything within 6 metres by 70% for 6 seconds, and Anchors zombies.",
        drawback: "Including you, if you're close." },
      { name: "Siren Grenade", accent: "#e07b39",
        desc: "Lures zombies that haven't noticed you, then explodes." },
    ], [
      { name: "Arc Mine", accent: "#5f86d6",
        desc: "Shocks, slows and Disrupts everything within 5 metres." },
      { name: "Punch Mine", accent: "#bdb6a6",
        desc: "About 2,000 damage to whatever steps on it.",
        drawback: "A tiny 1.5-metre blast." },
      { name: "Caustic Charge", accent: "#7fbf5a",
        desc: "Sticks, then poisons everything within 4 metres for 10 seconds and stops radiated healing." },
      { name: "Breaching Charge", accent: "#d29a3a",
        desc: "Breaks through walls, doors and safes in a small area." },
    ]],
  },  {
    // The overview poster: every High Tech weapon, grouped by type, with renders
    // of its in-game model. It's built from the type posters above (their High
    // Tech cards, without the Wasteland Relics), using each card's `model` and
    // `short`. The renders come from the model drafts' previews.
    id: "weapons", overview: true, heading: "High Tech Weapons",
    artDir: "../drafts/high-tech-models/previews",
    subtitle: "24 prototypes  ·  two for every weapon type",
    footer: ["Craft High Tech weapons at the Prototype Bench", "⚡ Core weapons run on Power Cores"],
  },
];
