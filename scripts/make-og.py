#!/usr/bin/env python3
"""Regenerate public/og-default.png (1200x630, the og:image / twitter:image).

The previous card was an orphan binary with no source in the repository, and
its headline was the retired "Arabic applications" positioning. This script
is the source now: edit the strings here and rerun it, then publish:root.

Needs Pillow with libraqm for Arabic shaping (PIL.features.check('raqm')),
plus DejaVu Sans / DejaVu Sans Mono and Noto Sans Arabic system fonts.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "og-default.png"

FONT_DIRS = [Path("/usr/share/fonts/truetype/dejavu"),
             Path("/usr/share/fonts/truetype/noto")]


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    for directory in FONT_DIRS:
        path = directory / name
        if path.exists():
            return ImageFont.truetype(str(path), size)
    raise SystemExit(f"font not found: {name} (looked in {FONT_DIRS})")


BG = (5, 8, 15)          # the RAMY hero's near-black blue
INK = (242, 237, 228)
MUTED = (167, 162, 154)
TEAL = (94, 234, 212)

img = Image.new("RGB", (1200, 630), BG)
draw = ImageDraw.Draw(img)
x = 84

# Accent rule above the name.
draw.rectangle([x, 108, x + 72, 116], fill=TEAL)

draw.text((x, 148), "Ramy Mohamed",
          font=font("DejaVuSans-Bold.ttf", 92), fill=INK)
draw.text((x, 268), "Backend / Full Stack Developer",
          font=font("DejaVuSans-Bold.ttf", 50), fill=TEAL)
draw.text((x, 348), "Systems from database to screen.",
          font=font("DejaVuSans.ttf", 34), fill=MUTED)
# Arabic line, shaped by libraqm; right-aligned to the card's end edge.
draw.text((1200 - x, 400), "أنظمة من قاعدة البيانات للشاشة.",
          font=font("NotoSansArabic-SemiBold.ttf", 36), fill=MUTED,
          anchor="ra", direction="rtl", language="ar")

mono = font("DejaVuSansMono.ttf", 24)
draw.text((x, 548), "Node.js · TypeScript · PostgreSQL", font=mono, fill=MUTED)
draw.text((1200 - x, 548), "ramymohamed1.github.io", font=mono, fill=MUTED,
          anchor="ra")

img.save(OUT, optimize=True)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")
