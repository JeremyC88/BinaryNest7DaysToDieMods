"""Turn generated icon images (a weapon on a plain white background) into 160 x 160 game icons.

Removes the white background connected to the image border, softens the edge, crops to the
weapon, centres it in a square and resizes it. Needs only Pillow and numpy (ComfyUI's Python has both):

    python cutout_icons.py <out dir> <image> [<image> ...]        # writes <out dir>/<itemName>.png
    python cutout_icons.py --sheet <sheet.png> <icon> [<icon> ...]  # contact sheet on the game's grey

The item name is the image's file name up to the first underscore, so itemName_1003.png becomes itemName.png.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SIZE = 160
MARGIN = 4          # pixels left around the weapon in the final icon
NEAR_WHITE = 236    # every channel at least this bright counts as background
EDGE = 3            # width of the softened edge band, in source pixels
HOLE_WHITE = 247    # an enclosed hole must be this white ...
MIN_HOLE = 300      # ... and at least this many source pixels to count as background


def cutout(path):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    h, w, _ = rgb.shape
    low = rgb.min(axis=2)
    spread = rgb.max(axis=2) - low
    white = ((low >= NEAR_WHITE) & (spread < 18)).astype(np.uint8) * 255

    # Background = near-white pixels connected to the border, so pale parts inside the weapon stay.
    mask = Image.fromarray(white).copy()  # a copy, because an image sharing numpy memory ignores floodfill
    for x, y in [(x, 0) for x in range(0, w, 4)] + [(x, h - 1) for x in range(0, w, 4)] + \
                [(0, y) for y in range(0, h, 4)] + [(w - 1, y) for y in range(0, h, 4)]:
        if mask.getpixel((x, y)) == 255:
            ImageDraw.floodfill(mask, (x, y), 128)
    # Holes enclosed by the weapon (inside a carry handle, a skeleton stock or a trigger guard) don't
    # touch the border. Remove those too when they're large and pure white, so small highlights stay.
    strict = (low >= HOLE_WHITE) & (spread < 8) & (np.asarray(mask) != 128)
    holes = Image.fromarray(strict.astype(np.uint8) * 255).copy()
    for y in range(0, h, 6):
        for x in range(0, w, 6):
            if holes.getpixel((x, y)) == 255:
                ImageDraw.floodfill(holes, (x, y), 100)
                region = np.asarray(holes) == 100
                ImageDraw.floodfill(holes, (x, y), 128 if region.sum() >= MIN_HOLE else 50)
    background = (np.asarray(mask) == 128) | (np.asarray(holes) == 128)

    # Soft edge: in a thin band next to the background, alpha follows how far the pixel is from white,
    # and the white is taken back out of its colour.
    near = np.asarray(Image.fromarray(background.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(EDGE * 2 + 1))) > 0
    band = near & ~background
    alpha = np.ones((h, w), np.float32)
    alpha[background] = 0
    alpha[band] = np.clip((252 - low[band]) / 60.0, 0, 1)
    a = alpha[..., None]
    colour = np.where(a > 0.01, (rgb - (1 - a) * 255) / np.maximum(a, 0.01), 0)
    rgba = np.dstack([np.clip(colour, 0, 255), alpha * 255]).astype(np.uint8)
    image = Image.fromarray(rgba, "RGBA")

    # Crop to the weapon and centre it in a square.
    ys, xs = np.nonzero(alpha > 0.1)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    image = image.crop(box)
    side = max(image.size)
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.paste(image, ((side - image.width) // 2, (side - image.height) // 2))
    inner = SIZE - 2 * MARGIN
    icon = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    icon.paste(square.resize((inner, inner), Image.LANCZOS), (MARGIN, MARGIN))
    return icon


def sheet(target, paths, columns=6, scale=1):
    cell = SIZE * scale + 8
    rows = (len(paths) + columns - 1) // columns
    out = Image.new("RGB", (columns * cell, rows * (cell + 14)), (52, 52, 52))
    draw = ImageDraw.Draw(out)
    for i, p in enumerate(paths):
        x, y = (i % columns) * cell, (i // columns) * (cell + 14)
        tile = Image.open(p).convert("RGBA").resize((SIZE * scale, SIZE * scale), Image.LANCZOS)
        out.paste(tile, (x + 4, y + 4), tile)
        draw.text((x + 4, y + cell - 2), os.path.splitext(os.path.basename(p))[0][:30], fill=(220, 220, 220))
    out.save(target)


if __name__ == "__main__":
    if sys.argv[1] == "--sheet":
        sheet(sys.argv[2], sys.argv[3:])
    else:
        os.makedirs(sys.argv[1], exist_ok=True)
        for p in sys.argv[2:]:
            name = os.path.basename(p).split("_")[0].split(".")[0]
            cutout(p).save(os.path.join(sys.argv[1], name + ".png"))
            print("wrote", name)
