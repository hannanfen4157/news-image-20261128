#!/usr/bin/env python3
"""Draw the front page for Saturday 28 November 2026.

Reads nothing and writes entry.png (1024x1024) next to this file.
All artwork is simple PIL shapes and text; no external images.
Stories verified against Reuters / Associated Press / CNA / TVBS
reporting of 28 November 2026 (see README.md).
"""

import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RULE = (17, 17, 17)
MUTED = (90, 85, 75)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

title_font = ImageFont.truetype(SERIF_B, 62)
date_font = ImageFont.truetype(SANS_B, 34)
kicker_font = ImageFont.truetype(SANS_B, 19)
head_font = ImageFont.truetype(SANS_B, 25)
body_font = ImageFont.truetype(SANS, 17)
foot_font = ImageFont.truetype(SANS, 15)
tag_font = ImageFont.truetype(SANS_B, 22)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def centre(y, text, font, fill=INK):
    """Draw text centred horizontally at the given top y."""
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)


def wrap(text, font, width):
    """Greedy word wrap to the given pixel width."""
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if d.textlength(trial, font=font) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


# ---------------------------------------------------------------- masthead
centre(26, "THE WORLD IN ONE PAGE", title_font)
centre(104, "SATURDAY 28 NOVEMBER 2026", date_font, fill=(150, 30, 30))
d.line([(30, 152), (994, 152)], fill=RULE, width=3)
d.line([(30, 158), (994, 158)], fill=RULE, width=1)
centre(166, "SIX STORIES FROM AROUND THE WORLD", kicker_font, fill=MUTED)

# ---------------------------------------------------------------- grid
MARGIN = 30
GUTTER = 20
CELL_W = (W - 2 * MARGIN - GUTTER) // 2
GRID_TOP = 196
ROW_H = 258
ROW_GAP = 12
PANEL_H = 104


def panel_vote(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 245))
    cx = x + w // 2
    # ballot paper sticking out of the box, tilted
    d.polygon([(cx - 28, y + 18), (cx + 8, y + 8), (cx + 26, y + 40),
               (cx - 6, y + 50)], fill=(255, 255, 255),
              outline=(60, 60, 60))
    # green check mark on the paper
    d.line([(cx - 16, y + 32), (cx - 4, y + 44), (cx + 16, y + 18)],
           fill=(30, 140, 60), width=5)
    # ballot box
    d.rectangle([cx - 62, y + 46, cx + 62, y + h - 12], fill=(35, 70, 130))
    d.rectangle([cx - 62, y + 46, cx + 62, y + 58], fill=(25, 50, 95))
    d.rectangle([cx - 26, y + 50, cx + 26, y + 55], fill=(223, 232, 245))
    d.text((cx - 46, y + 66), "VOTE", font=tag_font, fill=(255, 255, 255))


def panel_shopping(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(253, 238, 218))
    cx = x + w // 2
    # shopping bag
    d.rounded_rectangle([cx - 55, y + 28, cx + 55, y + h - 10],
                        radius=8, fill=(230, 120, 30))
    d.arc([cx - 30, y + 6, cx + 30, y + 46], 180, 360,
          fill=(120, 60, 10), width=5)
    d.text((cx - 16, y + 52), "%", font=ImageFont.truetype(SANS_B, 40),
           fill=(255, 255, 255))
    # coins
    for i, (ox, oy) in enumerate([(-95, 62), (95, 30), (88, 70)]):
        d.ellipse([cx + ox - 11, y + oy - 11, cx + ox + 11, y + oy + 11],
                  fill=(240, 200, 60), outline=(170, 130, 20), width=2)
        d.text((cx + ox - 4, y + oy - 9), "$", font=tag_font,
               fill=(120, 90, 10))


def panel_boat(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(223, 238, 247))
    # pale sun
    d.ellipse([x + w - 66, y + 12, x + w - 26, y + 52],
              fill=(250, 220, 130))
    cx = x + w // 2
    # boat hull and sail
    d.polygon([(cx - 70, y + 58), (cx + 70, y + 58), (cx + 48, y + 82),
               (cx - 48, y + 82)], fill=(60, 60, 70))
    d.line([(cx, y + 58), (cx, y + 18)], fill=(60, 60, 70), width=4)
    d.polygon([(cx + 4, y + 20), (cx + 4, y + 56), (cx + 44, y + 56)],
              fill=(200, 60, 50))
    # waves
    for wy in (y + h - 22, y + h - 10):
        for k in range(5):
            sx = x + 12 + k * 92
            d.arc([sx, wy - 8, sx + 46, wy + 12], 180, 360,
                  fill=(40, 110, 180), width=4)


def panel_march(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(243, 232, 226))
    cx = x + w // 2
    # placard held high
    d.line([(cx + 96, y + 26), (cx + 96, y + h - 6)], fill=(80, 60, 50),
           width=4)
    d.rectangle([cx + 56, y + 8, cx + 136, y + 44], fill=(255, 255, 255),
                outline=(80, 60, 50), width=2)
    d.line([(cx + 64, y + 18), (cx + 128, y + 18)], fill=(150, 30, 30),
           width=3)
    d.line([(cx + 64, y + 28), (cx + 128, y + 28)], fill=(150, 30, 30),
           width=3)
    d.line([(cx + 64, y + 38), (cx + 108, y + 38)], fill=(150, 30, 30),
           width=3)
    # crowd: heads and shoulders (all inside the panel, clear of the placard)
    for i, ox in enumerate([-170, -90, -10, 70, 140]):
        hx = cx + ox
        d.ellipse([hx - 16, y + 46, hx + 16, y + 78], fill=(200, 150, 110),
                  outline=(90, 60, 40), width=2)
        d.pieslice([hx - 26, y + 76, hx + 26, y + h - 2], 180, 360,
                   fill=(70 + i * 18, 90, 130 + i * 8))


def panel_ukraine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(29, 43, 74))
    cx = x + w // 2
    # skyline with lit windows
    for i, (bx, bw, bh) in enumerate([(-210, 60, 46), (-140, 48, 62),
                                      (-84, 66, 38), (-8, 54, 56),
                                      (56, 62, 42), (128, 50, 58)]):
        bx0 = cx + bx
        d.rectangle([bx0, y + h - bh, bx0 + bw, y + h], fill=(12, 20, 38))
        for wy in range(y + h - bh + 8, y + h - 8, 14):
            for wx in range(bx0 + 8, bx0 + bw - 6, 14):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 5, wy + 6],
                                fill=(250, 210, 90))
    # explosion starburst
    ex, ey = cx + 150, y + 30
    for ang in range(0, 360, 30):
        r = 26 if ang % 60 == 0 else 14
        a = math.radians(ang)
        d.line([(ex, ey), (ex + r * math.cos(a), ey + r * math.sin(a))],
               fill=(255, 170, 40), width=4)
    d.ellipse([ex - 9, ey - 9, ex + 9, ey + 9], fill=(255, 220, 90))
    # drone silhouette
    dx, dy = cx - 120, y + 26
    d.line([(dx - 22, dy), (dx + 22, dy)], fill=(220, 220, 220), width=3)
    d.line([(dx, dy - 10), (dx, dy + 10)], fill=(220, 220, 220), width=3)
    for px, py in [(-22, 0), (22, 0), (0, -10), (0, 10)]:
        d.ellipse([dx + px - 5, dy + py - 5, dx + px + 5, dy + py + 5],
                  outline=(220, 220, 220), width=2)


def panel_election(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(230, 240, 228))
    cx = x + w // 2
    # ballot paper with a star
    d.rectangle([cx - 90, y + 14, cx + 10, y + h - 14], fill=(255, 255, 255),
                outline=(60, 60, 60), width=2)
    for i, ly in enumerate((y + 30, y + 48, y + 66)):
        d.line([(cx - 78, ly), (cx - 18, ly)], fill=(120, 120, 120),
               width=3)
        d.rectangle([cx - 6, ly - 6, cx + 2, ly + 2], fill=(30, 140, 60))
    # olive branch
    d.arc([cx + 10, y + 16, cx + 110, y + h - 10], 200, 20,
          fill=(60, 130, 60), width=4)
    for lx, ly in [(cx + 62, y + 22), (cx + 82, y + 40), (cx + 92, y + 62)]:
        d.ellipse([lx - 4, ly - 12, lx + 10, ly + 6], fill=(70, 150, 70))
    # year label on a clean patch so the branch never covers it
    d.rectangle([cx + 26, y + h - 32, cx + 96, y + h - 6],
                fill=(230, 240, 228))
    d.text((cx + 30, y + h - 32), "2027", font=tag_font, fill=(40, 90, 50))


STORIES = [
    ("TAIWAN VOTES",
     "KMT keeps Taipei, DPP gains Taichung",
     "Local elections split 22 mayoral seats: KMT 11, DPP 10, independent 1.",
     panel_vote),
    ("BLACK FRIDAY",
     "AI helps bargain-hunting shoppers",
     "US shoppers lean on AI tools and essentials as holiday spending begins.",
     panel_shopping),
    ("CANARY ISLANDS",
     "14 dead on migrant boat off Spain",
     "Fourteen people found dead on a boat; migration in focus before Spain's vote.",
     panel_boat),
    ("FRANCE MARCHES",
     "44,500 protest over cost of living",
     "Marches across France are largely peaceful; turnout down on last week.",
     panel_march),
    ("UKRAINE",
     "Nine killed as drones fill the sky",
     "Russia downs a near-record number of drones; attacks kill at least nine.",
     panel_ukraine),
    ("PALESTINE",
     "Eight nations urge elections by 2027",
     "Ministers press the Palestinian Authority to vote after Abbas postponed polls.",
     panel_election),
]

for i, (tag, head, body, painter) in enumerate(STORIES):
    col = i % 2
    row = i // 2
    x = MARGIN + col * (CELL_W + GUTTER)
    y = GRID_TOP + row * (ROW_H + ROW_GAP)
    # cell frame
    d.rectangle([x - 6, y - 6, x + CELL_W + 6, y + ROW_H + 6],
                outline=(200, 192, 172), width=1)
    painter(x, y, CELL_W, PANEL_H)
    ty = y + PANEL_H + 10
    d.text((x, ty), tag, font=tag_font, fill=(150, 30, 30))
    ty += 30
    for line in wrap(head, head_font, CELL_W):
        d.text((x, ty), line, font=head_font, fill=INK)
        ty += 29
    ty += 4
    for line in wrap(body, body_font, CELL_W):
        d.text((x, ty), line, font=body_font, fill=(40, 38, 32))
        ty += 21

# ---------------------------------------------------------------- footer
d.line([(30, 994), (994, 994)], fill=RULE, width=1)
centre(1002, "Sources: Reuters, Associated Press, CNA, TVBS  |  28 November 2026",
       foot_font, fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
