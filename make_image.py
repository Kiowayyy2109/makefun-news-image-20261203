#!/usr/bin/env python3
"""Draw the news-image-20261203 front page (1024x1024 PNG).

One-page newspaper summing up the world news of Thursday 3 December 2026:
hero = tanker explodes on a mine in the Strait of Hormuz; six panels below
(Kyiv strikes, Nepal flood toll, Israel coalition talks, Nvidia Senate
hearing, Epstein files bill, Mauritania boat sinking).

Local build tool only (Pillow). The entry program main.py copies the
finished entry.png to /output/entry.png; the grader never runs this file.
"""
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (22, 22, 22)
RED = (178, 32, 44)
GREY = (105, 105, 100)
RULE = (60, 60, 60)
SEA_DARK = (18, 48, 74)
SEA = (28, 74, 110)
SKY_TOP = (43, 58, 85)
SKY_LOW = (214, 138, 74)
FIRE = (255, 122, 26)
FIRE_Y = (255, 196, 66)
SMOKE = (70, 70, 72)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(BOLD, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def scene_hero(draw):
    """Strait of Hormuz at dusk: burning tanker, mine in the water."""
    x0, y0, x1, y1 = 28, 158, 996, 440
    # dusk sky bands
    bands = 46
    for i in range(bands):
        t = i / (bands - 1)
        r = int(SKY_TOP[0] + (SKY_LOW[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_LOW[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_LOW[2] - SKY_TOP[2]) * t)
        yy = y0 + int((y1 - y0) * 0.62 * i / bands)
        draw.rectangle([x0, yy, x1, yy + 6], fill=(r, g, b))
    # low sun glow, clear of the fireball
    for r, col in ((52, (255, 190, 110)), (34, (255, 214, 150)), (18, (255, 232, 190))):
        draw.ellipse([880 - r, 225 - r, 880 + r, 225 + r], fill=col)
    # sea
    draw.rectangle([x0, 312, x1, y1], fill=SEA_DARK)
    for yy in range(322, y1, 18):
        for xx in range(x0 + 10, x1 - 60, 90):
            draw.arc([xx, yy, xx + 56, yy + 12], 0, 180, fill=(90, 140, 180), width=2)
    # tanker silhouette (left, mid-ground)
    draw.rectangle([120, 322, 560, 374], fill=(12, 12, 14))          # hull
    draw.rectangle([120, 374, 560, 386], fill=(120, 30, 30))          # waterline
    draw.rectangle([430, 278, 500, 322], fill=(16, 16, 18))           # bridge
    draw.rectangle([520, 298, 548, 322], fill=(150, 40, 40))          # funnel
    for xx in range(150, 420, 34):
        draw.rectangle([xx, 334, xx + 16, 348], fill=(210, 210, 200))  # deck lights
    # fireball above the bow (layered circles only, no tongues)
    cx, cy = 610, 308
    for r, col in ((76, (255, 90, 20)), (56, FIRE), (36, FIRE_Y), (18, (255, 240, 180))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # smoke column, capped so it never leaves the scene
    for dx, dy, r in ((-36, -70, 30), (0, -100, 38), (30, -110, 30)):
        draw.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=SMOKE)
    # sea mine in the foreground water
    mx, my = 830, 408
    draw.ellipse([mx - 26, my - 26, mx + 26, my + 26], fill=(30, 30, 32))
    for dx, dy in ((-26, 0), (26, 0), (0, -26), (0, 26), (-18, -18), (18, -18),
                   (-18, 18), (18, 18)):
        draw.line([mx + dx * 0.7, my + dy * 0.7, mx + dx * 1.35, my + dy * 1.35],
                  fill=(30, 30, 32), width=5)
    draw.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(90, 90, 92))
    # caption tag inside the scene
    draw.rectangle([x0 + 14, y1 - 34, x0 + 330, y1 - 10], fill=(0, 0, 0))
    draw.text((x0 + 24, y1 - 31), "THE STRAIT OF HORMUZ — AFTER THE BLAST",
              font=font(BOLD, 15), fill=(255, 255, 255))


def mini_scene(draw, x0, y0, x1, y1, kind):
    """Small drawn scene strip at the top of a panel."""
    draw.rectangle([x0, y0, x1, y1], fill=(232, 226, 210))
    if kind == "kyiv":
        draw.rectangle([x0, y0, x1, y1], fill=(58, 66, 84))
        for bx, bw, bh in ((8, 60, 46), (78, 44, 62), (132, 66, 38), (208, 52, 54)):
            draw.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(28, 30, 38))
            for wy in range(y1 - bh + 8, y1 - 6, 14):
                draw.rectangle([x0 + bx + 8, wy, x0 + bx + 18, wy + 8], fill=(240, 200, 90))
        for dx, dy, r in ((150, 18, 16), (170, 8, 12)):
            draw.ellipse([x0 + dx - r, y0 + dy - r, x0 + dx + r, y0 + dy + r],
                         fill=(255, 140, 40))
    elif kind == "nepal":
        draw.rectangle([x0, y0, x1, y1], fill=(70, 110, 150))
        draw.polygon([(x0, y1), (x0 + 90, y0 + 12), (x0 + 180, y1)], fill=(40, 60, 90))
        draw.polygon([(x0 + 120, y1), (x0 + 210, y0 + 4), (x0 + 300, y1)],
                     fill=(52, 74, 104))
        draw.polygon([(x0 + 76, y0 + 26), (x0 + 90, y0 + 12), (x0 + 104, y0 + 26)],
                     fill=(255, 255, 255))
        draw.polygon([(x0 + 196, y0 + 18), (x0 + 210, y0 + 4), (x0 + 224, y0 + 18)],
                     fill=(255, 255, 255))
        for xx in range(x0 + 12, x1 - 8, 26):
            draw.line([xx, y0 + 44, xx - 8, y0 + 62], fill=(200, 225, 255), width=3)
    elif kind == "israel":
        draw.rectangle([x0, y0, x1, y1], fill=(240, 240, 235))
        for i in range(5):
            draw.rectangle([x0 + 20 + i * 52, y0 + 10, x0 + 46 + i * 52, y1 - 12],
                           fill=(30, 60, 120) if i % 2 == 0 else (240, 240, 235))
        draw.rectangle([x0 + 96, y0 + 24, x0 + 212, y1 - 8], fill=(178, 32, 44))
        draw.rectangle([x0 + 106, y0 + 16, x0 + 202, y0 + 28], fill=(120, 20, 28))
        draw.text((x0 + 154, y0 + 42), "VOTE", font=font(BOLD, 20),
                  fill=(255, 255, 255), anchor="mm")
    elif kind == "nvidia":
        draw.rectangle([x0, y0, x1, y1], fill=(24, 40, 30))
        for xx in range(x0 + 16, x1 - 16, 34):
            draw.line([xx, y0 + 6, xx, y0 + 16], fill=(120, 200, 90), width=3)
            draw.line([xx, y1 - 16, xx, y1 - 6], fill=(120, 200, 90), width=3)
        draw.rectangle([x0 + 104, y0 + 14, x0 + 204, y1 - 14], fill=(30, 140, 60))
        draw.rectangle([x0 + 118, y0 + 26, x0 + 190, y1 - 26], fill=(16, 90, 40))
        draw.text(((x0 + 154), (y0 + y1) // 2), "AI", font=font(BOLD, 26),
                  fill=(220, 255, 220), anchor="mm")
    elif kind == "usa":
        draw.rectangle([x0, y0, x1, y1], fill=(210, 220, 235))
        draw.pieslice([x0 + 108, y0 + 2, x0 + 196, y0 + 52], 180, 360, fill=(250, 250, 250))
        draw.rectangle([x0 + 100, y0 + 44, x0 + 204, y1 - 6], fill=(250, 250, 250))
        for cx in range(x0 + 112, x0 + 200, 22):
            draw.rectangle([cx, y0 + 50, cx + 8, y1 - 10], fill=(70, 90, 120))
        draw.rectangle([x0 + 148, y0 - 2, x0 + 156, y0 + 8], fill=(178, 32, 44))
    elif kind == "mauritania":
        draw.rectangle([x0, y0, x1, y1], fill=(30, 80, 120))
        for yy in range(y0 + 44, y1, 12):
            for xx in range(x0 + 6, x1 - 40, 64):
                draw.arc([xx, yy, xx + 40, yy + 10], 0, 180, fill=(180, 220, 245), width=3)
        draw.polygon([(x0 + 100, y0 + 34), (x0 + 200, y0 + 34), (x0 + 186, y0 + 56),
                      (x0 + 114, y0 + 56)], fill=(90, 50, 30))
        draw.polygon([(x0 + 148, y0 + 8), (x0 + 152, y0 + 8), (x0 + 150, y0 + 34)],
                     fill=(240, 240, 230))
        draw.ellipse([x0 + 226, y0 + 30, x0 + 258, y0 + 62], outline=(255, 90, 60),
                     width=6)


def panel(draw, x0, y0, w, h, kind, kicker, headline, deck):
    draw.rectangle([x0, y0, x0 + w, y0 + h], outline=RULE, width=2)
    mini_scene(draw, x0 + 2, y0 + 2, x0 + w - 2, y0 + 62, kind)
    y = y0 + 70
    draw.text((x0 + 12, y), kicker, font=font(BOLD, 15), fill=RED)
    y += 22
    y = text_block(draw, x0 + 12, y,
                   wrap(draw, headline, font(BOLD, 19), w - 24),
                   font(BOLD, 19), INK, leading=22)
    y += 4
    text_block(draw, x0 + 12, y,
               wrap(draw, deck, font(REG, 14), w - 24),
               font(REG, 14), GREY, leading=17)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.text((W // 2, 30), "THE WORLD IN ONE PAGE",
           font=font(SERIF_B, 62), fill=INK, anchor="ma")
    d.line([28, 104, 996, 104], fill=RULE, width=3)
    d.text((W // 2, 114), "THURSDAY, 3 DECEMBER 2026  ·  ONE IMAGE, SIX STORIES",
           font=font(BOLD, 20), fill=INK, anchor="ma")
    d.line([28, 148, 996, 148], fill=RULE, width=2)

    scene_hero(d)

    # hero headline block
    y = 450
    d.text((28, y), "STRAIT OF HORMUZ", font=font(BOLD, 18), fill=RED)
    y += 26
    y = text_block(d, 28, y,
                   wrap(d, "Tanker blows up on a mine leaving the strait",
                        font(BOLD, 34), 968), font(BOLD, 34), INK, leading=40)
    y += 6
    text_block(d, 28, y,
               wrap(d, "Iran's Revolutionary Guard navy says the vessel hit a mine on an "
                       "unauthorised route out of Hormuz — as the Gulf war's shadow falls "
                       "on the world's oil artery.",
                    font(REG, 17), 968), font(REG, 17), GREY, leading=21)

    # divider
    d.line([28, 570, 996, 570], fill=RULE, width=2)

    panels = [
        ("kyiv", "KYIV — UKRAINE",
         "Russian strikes kill 25; German embassy hit",
         "A mall in Kyiv is struck and Berlin summons Moscow's envoy."),
        ("nepal", "NEPAL — FLOODS",
         "Nearly 4,000 missing declared dead",
         "August's flood toll rises to 5,366 as certificates are issued."),
        ("israel", "ISRAEL — ELECTIONS",
         "Eisenkot back on track to unseat Netanyahu",
         "Allied lawmakers break ranks over a coalition relying on Arab parties."),
        ("nvidia", "WASHINGTON — CHIPS",
         "Nvidia's Huang faces the Senate on China",
         "Senators press the CEO on AI chips reaching China."),
        ("usa", "USA — CONGRESS",
         "Senate passes Epstein files bill unanimously",
         "The House passed it 419–4; the bill now goes to President Trump."),
        ("mauritania", "MAURITANIA — SEA",
         "Migrant boat sinks; 100+ feared dead",
         "The sinking off the West African coast is the day's deadliest at sea."),
    ]
    pw, ph, gap = 312, 192, 12
    x0, y0 = 28, 582
    for i, (kind, kicker, head, deck) in enumerate(panels):
        px = x0 + (i % 3) * (pw + gap)
        py = y0 + (i // 3) * (ph + gap)
        panel(d, px, py, pw, ph, kind, kicker, head, deck)

    # footer
    d.line([28, 986, 996, 986], fill=RULE, width=2)
    d.text((28, 994), "Sources: Reuters · AP · BBC · Al Jazeera · Just Security — 3 December 2026",
           font=font(REG, 14), fill=GREY)
    d.text((996, 994), "make.fun news-image-20261203",
           font=font(REG, 14), fill=GREY, anchor="ra")

    img.save(OUT, optimize=True)
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
