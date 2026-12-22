#!/usr/bin/env python3
"""Draw the LearnEasy home-screen icons from the logo shapes.

Run this when the logo changes:  python scripts/generate-pwa-icons.py
Uses only Pillow. Draws at 4x then scales down, so edges stay smooth.
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "img" / "icons"
GREEN = "#0d6e5c"
WHITE = "#ffffff"
YELLOW = "#ffd166"
S = 4  # supersampling factor


def logo(size: int, maskable: bool = False) -> Image.Image:
    """Render the logo. Maskable icons keep the mark inside the safe circle."""
    scale = size * S
    image = Image.new("RGBA", (scale, scale), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    if maskable:
        # Full-bleed background: the OS may crop up to 10% around the edge.
        draw.rectangle((0, 0, scale - 1, scale - 1), fill=GREEN)
        inset = int(scale * 0.2)
        box = (inset, inset, scale - 1 - inset, scale - 1 - inset)
        radius = int((box[2] - box[0]) * 0.25)
    else:
        radius = int(scale * 0.25)
        box = (0, 0, scale - 1, scale - 1)

    x0, y0, x1, y1 = box
    width = x1 - x0
    if not maskable:
        draw.rounded_rectangle(box, radius=radius, fill=GREEN)

    # Original logo is 64x64: L from (19,15) to (44,49), dot at (45,21) r=5.
    def px(v: float) -> float:
        return x0 + width * v / 64

    draw.polygon(
        [
            (px(19), px(15)),
            (px(27), px(15)),
            (px(27), px(41)),
            (px(44), px(41)),
            (px(44), px(49)),
            (px(19), px(49)),
        ],
        fill=WHITE,
    )
    r = width * 5 / 64
    cx, cy = px(45), px(21)
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YELLOW)

    return image.resize((size, size), Image.Resampling.LANCZOS)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, size, maskable in [
        ("icon-192.png", 192, False),
        ("icon-512.png", 512, False),
        ("icon-maskable-512.png", 512, True),
        ("apple-touch-icon.png", 180, False),
    ]:
        logo(size, maskable).save(OUT / name, optimize=True)
        print(f"wrote {OUT / name}")


if __name__ == "__main__":
    main()
