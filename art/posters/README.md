# BinaryNest posters

A page that lays out marketing posters for the weapon and zombie mods. Every poster is 1600 × 2000.

- **Weapon posters:** one for each weapon type, like "New High Tech Shotguns", plus one for explosives. Each shows the two High Tech weapons, and the Wasteland Relic in a card with a yellow border. The art comes from [weapon-poster-prompts.md](../drafts/wasteland-concepts/weapon-poster-prompts.md).
- **The overview poster,** "New High Tech Weapons" (`weapons`): all 24 High Tech weapons on one poster, grouped by type, with renders of their in-game models instead of concept art. It has no Wasteland Relics. It's built from the type posters' High Tech cards, so it needs no art of its own: each card's `model` picks its render from [the model previews](../drafts/high-tech-models/previews/), and its `short` is the one-line summary.
- **Zombie posters:** for [New Zombie Types](../../docs/mods/new-zombies/idea.md). Each card has the zombie's art and a short description. Bosses have a red border. The art comes from [zombie-prompts.md](../drafts/wasteland-concepts/zombie-prompts.md).

| Zombie poster | Id | Zombies |
| --- | --- | --- |
| New Fused Zombies | `zombies-fused` | The four Fused builds: Slim, Normal, Strong and Tough |
| New Special Zombies | `zombies-specials` | Glassback, Knitter, Skitters, Bulwark, Lunger and Lobber |
| More Special Zombies | `zombies-specials-2` | Shepherd, Livewire, Powderkeg, Hollow and Listener |
| New Boss Zombies | `zombies-bosses` | The Monolith, The Matriarch and The Warden |
| Future Zombie Ideas | `zombies-later` | Splitter, Shieldbearer and Burrower |

## Making a poster

1. **Generate the art** from the prompts. Generated images don't need text, because the poster adds it.
2. **Save it** with its name in lower case with dashes:
   - **Weapons** go in `art`, such as `art/fbi-tactical-shotgun.png` or `art/dead-mans-hand.png`.
   - **Zombies** go in `art/zombies`, such as `art/zombies/glassback.png` or `art/zombies/the-monolith.png`. The Fused builds are `fused-slim`, `fused-normal`, `fused-strong` and `fused-tough`.

   PNG, JPG and WebP all work. Until a card has art, it shows the file name it's looking for.
3. **Check it:** open `index.html` in Edge or Chrome to see every poster. Click one to see it at full size.
4. **Save the PNGs:** run the export script. It saves each poster to the `out` folder. Weapon posters are named `high-tech-<id>.png`, and zombie posters `<id>.png`.

```powershell
.\export-posters.ps1
```

To save only some posters, or at double size (3200 × 4000):

```powershell
.\export-posters.ps1 -Poster shotguns, zombies-bosses -Scale 2
```

## Changing the posters

| File | What to change |
| --- | --- |
| `posters.js` | Weapon names, descriptions, trade-offs, card colours and which weapons use Power Cores. The overview poster's summaries are each card's `short`, and its renders are picked by `model`. Set `RELIC_NOTE` to `""` to remove "Coming in the Wasteland Relics add-on" once that add-on is out |
| `zombies.js` | Zombie names, descriptions, card colours, titles and footers. Change `ZOMBIE_FOOTER` once New Zombie Types is released |
| `posters.css` | The look: colours, fonts and sizes. The Wasteland Relic yellow is `--relic`, and the boss red is in `.card.boss` |
| `render.js` | How the posters are built. You shouldn't need to change it |

Art of any shape fits: it's shown whole, with a blurred copy of itself filling the space around it. Zombie art should be portrait. A zombie card that has a row to itself, like the bosses, puts its art beside the text. Titles that are too long for one line shrink to fit.

The fonts are Bahnschrift, which comes with Windows 10 and 11. On another system the posters use Arial Narrow or Segoe UI instead, and won't look quite the same.
